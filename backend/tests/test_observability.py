"""Tests for Sentry initialization and PII scrubbing."""

import logging
from collections.abc import Callable
from unittest.mock import patch

import httpx
import pytest
import sentry_sdk
from assertpy import assert_that
from sentry_sdk.integrations.logging import LoggingIntegration
from sentry_sdk.types import Event
from sqlalchemy.orm import Session
from starlette.exceptions import HTTPException

from podex import __version__
from podex.config import ObservabilitySettings, RateLimitSettings, Settings
from podex.logging_config import configure_logging
from podex.main import create_app
from podex.observability import (
    before_breadcrumb,
    before_send,
    init_sentry,
    scrub_event,
)
from podex.scheduler_runner import main as scheduler_main
from tests.conftest import SentryEnvelopeRecorder
from tests.workos_support import handled_rejection, invalid_code_rejection

_TEST_DSN = "https://public@sentry.invalid/1"


def test_init_sentry_noops_without_dsn() -> None:
    """The SDK stays fully disabled when no DSN is configured."""
    settings = Settings(observability=ObservabilitySettings(sentry_dsn=""))
    with patch("podex.observability.sentry_sdk.init") as mock_init:
        result = init_sentry(settings)
    assert_that(result).is_false()
    mock_init.assert_not_called()


def test_init_sentry_initializes_with_dsn() -> None:
    """A configured DSN initializes the SDK with environment and release."""
    settings = Settings(
        observability=ObservabilitySettings(
            sentry_dsn="https://key@sentry.example/1",
            sentry_environment="staging",
        ),
    )
    with patch("podex.observability.sentry_sdk.init") as mock_init:
        result = init_sentry(settings)
    assert_that(result).is_true()
    mock_init.assert_called_once()
    options = dict(mock_init.call_args.kwargs)
    (integration,) = options.pop("integrations")
    assert_that(integration).is_instance_of(LoggingIntegration)
    # How the integration routes log records is checked by behaviour in
    # ``test_log_records_route_by_level_without_pii`` below.
    # Nothing the SDK collects on its own identifies a user or carries a
    # credential: no user info, cookies, request bodies, query strings or
    # stack-frame variables.
    collected = options.pop("data_collection")
    assert_that(collected["user_info"]).is_false()
    assert_that(collected["http_bodies"]).is_empty()
    assert_that(collected["stack_frame_variables"]).is_false()
    assert_that(collected["cookies"]).is_equal_to({"mode": "off"})
    assert_that(collected["url_query_params"]).is_equal_to({"mode": "off"})
    assert_that(options).is_equal_to(
        {
            "dsn": "https://key@sentry.example/1",
            "environment": "staging",
            "release": f"podex@{__version__}",
            "before_send": before_send,
            "before_breadcrumb": before_breadcrumb,
            "max_request_body_size": "never",
        },
    )


def test_scrub_event_filters_denylisted_keys_at_any_depth() -> None:
    """Credential-like keys are filtered in every part of an event, any case."""
    # Variables, not literals: the values are test data, not credentials.
    value = "fixture-value"
    filtered = "[Filtered]"
    event: Event = {
        "request": {
            "headers": {"Authorization": value, "User-Agent": "agent/1"},
            "cookies": {"podex_session": value, "Cookie": value},
            "data": {"items": [{"client_secret": value, "name": "ok"}]},
        },
        "extra": {"nested": {"Token": value, "keep": "value"}},
        "user": {"id": "u-1", "ip_address": "203.0.113.9", "session": value},
        "breadcrumbs": {
            "values": [
                {
                    "type": "http",
                    "data": {"url": "https://example.test/", "http.query": value},
                },
            ],
        },
        "exception": {
            "values": [
                {"stacktrace": {"frames": [{"vars": {"password": value, "n": 1}}]}},
            ],
        },
    }

    scrubbed = scrub_event(event, {})

    assert_that(scrubbed["extra"]).is_equal_to(
        {"nested": {"Token": filtered, "keep": "value"}},
    )
    assert_that(scrubbed["user"]).is_equal_to({"id": "u-1", "session": filtered})
    assert_that(scrubbed["request"]).is_equal_to(
        {"headers": {"User-Agent": "agent/1"}},
    )
    crumb = scrubbed["breadcrumbs"]["values"][0]
    assert_that(crumb["data"]).is_equal_to(
        {"url": "https://example.test/", "http.query": filtered},
    )
    frame = scrubbed["exception"]["values"][0]["stacktrace"]["frames"][0]
    assert_that(frame["vars"]).is_equal_to({"password": filtered, "n": 1})


def test_init_sentry_defaults_keep_sdk_disabled() -> None:
    """Default settings carry an empty DSN so Sentry never activates."""
    settings = Settings()
    assert_that(settings.observability.sentry_dsn).is_empty()
    assert_that(settings.observability.sentry_environment).is_equal_to("production")


def test_scrub_event_redacts_emails_in_message() -> None:
    """Email addresses in the event message are redacted."""
    event: Event = {
        "message": "login failed for alice.smith+test@example.co.uk today",
    }
    scrubbed = scrub_event(event, {})
    assert_that(scrubbed["message"]).is_equal_to(
        "login failed for [redacted-email] today",
    )


def test_scrub_event_redacts_emails_in_extra() -> None:
    """String extra values are scrubbed; non-strings pass through unchanged."""
    event: Event = {
        "extra": {
            "recipient": "bob@example.com",
            "attempts": 3,
            "note": "cc dana@example.org and eve@example.net",
        },
    }
    scrubbed = scrub_event(event, {})
    assert_that(scrubbed["extra"]).is_equal_to(
        {
            "recipient": "[redacted-email]",
            "attempts": 3,
            "note": "cc [redacted-email] and [redacted-email]",
        },
    )


def test_scrub_event_drops_user_email() -> None:
    """The user email is dropped and remaining user strings are scrubbed."""
    event: Event = {
        "user": {
            "email": "carol@example.com",
            "id": "u-1",
            "username": "carol@example.com",
        },
    }
    scrubbed = scrub_event(event, {})
    assert_that(scrubbed["user"]).is_equal_to(
        {"id": "u-1", "username": "[redacted-email]"},
    )


def test_scrub_event_leaves_clean_events_untouched() -> None:
    """Events without messages, extras, or users pass through unchanged."""
    event: Event = {"level": "error"}
    scrubbed = scrub_event(event, {})
    assert_that(scrubbed).is_equal_to({"level": "error"})


def test_create_app_initializes_sentry() -> None:
    """The API app factory initializes Sentry with the resolved settings."""
    settings = Settings(rate_limit=RateLimitSettings(enabled=False))
    with patch("podex.main.init_sentry") as mock_init:
        create_app(settings)
    mock_init.assert_called_once_with(settings)


def test_scheduler_main_initializes_sentry() -> None:
    """The scheduler process initializes Sentry independently."""
    with (
        patch("podex.scheduler_runner.init_sentry") as mock_init,
        patch("podex.scheduler_runner.SchedulerRunner") as mock_runner,
    ):
        scheduler_main()
    mock_init.assert_called_once()
    mock_runner.return_value.run_forever.assert_called_once_with()


def test_scrub_event_drops_query_strings_on_every_route() -> None:
    """Request query strings never leave the process, whatever the route."""
    event: Event = {
        "request": {
            "url": "http://testserver/api/v2/podcasts?token=query-secret#frag",
            "query_string": "token=query-secret&code=query-code",
            "method": "GET",
        },
    }
    scrubbed = scrub_event(event, {})
    assert_that(scrubbed["request"]).is_equal_to(
        {"url": "http://testserver/api/v2/podcasts", "method": "GET"},
    )


def test_outbound_request_breadcrumbs_keep_provider_keys_out(
    sentry_transport: SentryEnvelopeRecorder,
) -> None:
    """Provider API keys sent in a query never reach a reported event."""
    provider_key = "omdb-query-key-4821"
    init_sentry(Settings(observability=ObservabilitySettings(sentry_dsn=_TEST_DSN)))
    configure_logging()
    with httpx.Client(
        transport=httpx.MockTransport(lambda _request: httpx.Response(503)),
    ) as http:
        http.get(
            "https://www.omdbapi.com/",
            params={"apikey": provider_key, "i": "tt0111161"},
        )
    try:
        raise RuntimeError("enrichment provider failed")
    except RuntimeError as error:
        sentry_sdk.capture_exception(error)

    events = sentry_transport.events()
    assert_that(events).is_length(1)
    crumbs = events[0]["breadcrumbs"]["values"]
    http_crumbs = [crumb for crumb in crumbs if crumb.get("type") == "http"]
    assert_that(http_crumbs).is_length(1)
    assert_that(http_crumbs[0]["data"]["url"]).is_equal_to("https://www.omdbapi.com/")
    assert_that(sentry_transport.serialized()).does_not_contain(provider_key)


def test_log_records_route_by_level_without_pii(
    sentry_transport: SentryEnvelopeRecorder,
    caplog: pytest.LogCaptureFixture,
) -> None:
    """ERROR records are events, INFO and WARNING breadcrumbs, none a Sentry Log.

    Also holds the redaction policy: no client identity or stack-frame
    variable reaches the wire.
    """
    init_sentry(Settings(observability=ObservabilitySettings(sentry_dsn=_TEST_DSN)))
    configure_logging()
    caplog.set_level(logging.DEBUG)
    logger = logging.getLogger("podex.tests.observability.routing")
    logger.setLevel(logging.DEBUG)
    # Built at run time: the source context sent with a frame would otherwise
    # echo the literal.
    local_secret = "-".join(("frame", "local", "secret", "7731"))

    def fail() -> None:
        secret_in_frame = local_secret
        try:
            raise RuntimeError("routing failure")
        except RuntimeError:
            logger.exception("routing failed")
            assert_that(secret_in_frame).is_equal_to(local_secret)

    logger.debug("debug-record")
    logger.info("info-record")
    logger.warning("warning-record")
    fail()

    events = sentry_transport.events()
    # Only the ERROR record is an event.
    assert_that(events).is_length(1)
    event = events[0]
    assert_that(event["level"]).is_equal_to("error")
    assert_that(event["logentry"]["formatted"]).is_equal_to("routing failed")
    # Records below ERROR are breadcrumbs, down to INFO and no lower.
    messages = [
        crumb["message"]
        for crumb in event["breadcrumbs"]["values"]
        if crumb.get("category") == logger.name
    ]
    assert_that(messages).contains("info-record", "warning-record")
    assert_that(messages).does_not_contain("debug-record")
    # No record is sent as a Sentry Log, and nothing identifying leaves.
    item_types = {
        item.type for envelope in sentry_transport.envelopes for item in envelope.items
    }
    assert_that(item_types).does_not_contain("log")
    wire = sentry_transport.serialized()
    assert_that(wire).does_not_contain(local_secret)
    for frame in event["exception"]["values"][0]["stacktrace"]["frames"]:
        assert_that(frame).does_not_contain_key("vars")
    assert_that(event.get("user", {})).does_not_contain_key("ip_address", "email")


def _hint(error: BaseException) -> dict[str, object]:
    """Build the SDK hint for an exception event."""
    return {"exc_info": (type(error), error, error.__traceback__)}


def _chained(
    error: BaseException,
    *,
    cause: BaseException | None = None,
    context: BaseException | None = None,
    hide_context: bool = False,
) -> BaseException:
    """Attach a cause/context to ``error`` as Python's ``raise`` statement would.

    Raising inside ``except`` sets ``__context__``; ``raise ... from x`` also
    sets ``__cause__``; ``raise ... from None`` sets ``__suppress_context__``.

    Args:
        error: The exception being raised.
        cause: The explicit cause (``raise error from cause``).
        context: The exception being handled when ``error`` was raised.
        hide_context: Whether ``error`` is raised ``from None``.

    Returns:
        BaseException: ``error`` with its chain attached.
    """
    error.__context__ = context if context is not None else cause
    error.__cause__ = cause
    error.__suppress_context__ = cause is not None or hide_context
    return error


class _SettableOptOut(Exception):
    """Sets the opt-out attribute an earlier rule honoured; it must not count."""

    reportable = False


_Builder = Callable[[Session], BaseException]


def _from_rejection(build: Callable[[BaseException], BaseException]) -> _Builder:
    """Return a builder that wraps a real invalid-code rejection."""
    return lambda _db: build(invalid_code_rejection())


@pytest.mark.parametrize(
    ("build", "dropped"),
    [
        pytest.param(lambda _db: invalid_code_rejection(), True, id="rejection"),
        pytest.param(handled_rejection, True, id="callback-handled-502"),
        pytest.param(
            _from_rejection(lambda r: _chained(OSError("log failed"), context=r)),
            False,
            id="error-while-handling",
        ),
        pytest.param(
            _from_rejection(
                lambda r: _chained(OSError("log"), context=r, hide_context=True),
            ),
            False,
            id="error-from-none-while-handling",
        ),
        pytest.param(
            _from_rejection(lambda r: _chained(RuntimeError("wrapped"), cause=r)),
            False,
            id="other-error-from-rejection",
        ),
        pytest.param(
            _from_rejection(lambda r: _chained(HTTPException(500), cause=r)),
            False,
            id="500-from-rejection",
        ),
        pytest.param(
            _from_rejection(lambda r: _chained(HTTPException(502), context=r)),
            False,
            id="502-with-rejection-only-as-context",
        ),
        pytest.param(
            lambda _db: _chained(HTTPException(502), cause=ValueError("down")),
            False,
            id="502-from-other-error",
        ),
        pytest.param(
            _from_rejection(lambda r: _chained(HTTPException(502), cause=r)),
            False,
            id="foreign-502-from-rejection",
        ),
        pytest.param(
            lambda _db: _SettableOptOut("not the rejection"),
            False,
            id="settable-opt-out-attribute",
        ),
    ],
)
def test_before_send_drops_only_the_dedicated_rejection_types(
    db_session: Session,
    build: _Builder,
    dropped: bool,
) -> None:
    """Only the exchange client's rejection and the callback's 502 are dropped."""
    error = build(db_session)

    sent = before_send({"level": "error"}, _hint(error))

    assert_that(sent is None).is_equal_to(dropped)


def test_before_send_keeps_and_minimises_other_events() -> None:
    """Other errors are sent, with request headers reduced to the allowlist."""
    wrapped = _chained(RuntimeError("wrapped"), cause=ValueError("provider down"))
    hint = _hint(wrapped)
    event: Event = {
        "request": {
            "url": "http://testserver/api/v2/ops/metrics",
            "headers": {
                "User-Agent": "agent/1",
                "X-Ops-Key": "ops-secret",
                "Paddle-Signature": "ts=1;h1=abc",
                "X-Request-ID": "req-1",
            },
            "data": {"body": "payload"},
            "cookies": {"podex_session": "cookie"},
        },
    }

    sent = before_send(event, hint)

    if sent is None:
        raise AssertionError("expected the event to be sent")
    assert_that(sent["request"]).is_equal_to(
        {
            "url": "http://testserver/api/v2/ops/metrics",
            "headers": {"User-Agent": "agent/1"},
        },
    )
