# syntax=docker/dockerfile:1.29@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183

# =============================================================================
# Podex backend — production image
# -----------------------------------------------------------------------------
# Multi-stage uv-based build. Stage 1 assembles the frozen virtualenv from
# uv.lock (no dev group, no editable install of first-party sources); stage 2
# copies just the resolved venv + application source onto a slim runtime.
#
# Base images are tag+digest pinned so Renovate can update both together
# (matches org convention). Build context is `backend/` (see docker-ci.yml).
# Migrations are NOT run at build time. At start time the scripts/start.sh
# entrypoint runs `alembic upgrade head` only when AUTO_MIGRATE=1 (or "true")
# is set by the deployment environment; by default operators still run
# migrations out-of-band before rolling the new image.
# =============================================================================

# -----------------------------------------------------------------------------
# Stage 1: builder — resolve dependencies with uv into /app/.venv
# -----------------------------------------------------------------------------
FROM python:3.15-slim-trixie@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d AS builder

# Copy the uv static binaries in from the official uv image (no apt install).
# hadolint ignore=DL3022
COPY --from=ghcr.io/astral-sh/uv:0.13.14@sha256:c27ad011934a5ce853963fef628d402706dac38f6621bf9ccdae416e8fb225e8 /uv /uvx /usr/local/bin/

ENV UV_COMPILE_BYTECODE=1 \
    UV_LINK_MODE=copy \
    UV_PROJECT_ENVIRONMENT=/app/.venv \
    UV_PYTHON_DOWNLOADS=never \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Install project dependencies first (cache-friendly): the layer only busts
# when pyproject.toml / uv.lock change. `--no-install-project` skips the
# first-party package so app source changes don't invalidate this layer.
COPY pyproject.toml uv.lock ./
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-install-project

# Copy the application source and install the project itself (non-editable so
# the runtime does not need the source tree to import `podex`; we still copy
# `src/podex` and `alembic/` below so operators can invoke alembic via
# `docker exec` if they want to).
COPY src ./src
COPY alembic.ini ./
COPY alembic ./alembic
RUN --mount=type=cache,target=/root/.cache/uv \
    uv sync --frozen --no-dev --no-editable

# -----------------------------------------------------------------------------
# Stage 2: runtime — slim Python + non-root user, no build tooling
# -----------------------------------------------------------------------------
FROM python:3.15-slim-trixie@sha256:b70a7fb3e60ceaf202ec9643be7d05cfddd334840ec58c54cda64242d743e41d AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PATH="/app/.venv/bin:${PATH}" \
    PODEX_DATABASE__URL="sqlite:///./podex.db"

# Non-root system user for the app. `--no-log-init` avoids a 32 GiB sparse
# lastlog file on some base images (well-documented useradd quirk).
# /app is chowned so the sqlite fallback (`sqlite:///./podex.db`) and any
# other cwd-relative writes work when the container runs as `podex`.
RUN groupadd --system --gid 1001 podex \
    && useradd --system --uid 1001 --gid podex --home-dir /app --no-log-init --shell /usr/sbin/nologin podex \
    && install -d -o podex -g podex /app

# Drop the base image's system pip: the app runs from the uv-built venv and
# never installs packages at runtime, and the bundled pip trips the tag-publish
# Trivy gate whenever it lags a fixable CVE (#220).
RUN python -m pip uninstall --yes pip

# slim-trixie snapshot ships libpcre2-8-0 10.46-1~deb13u2; CVE-2026-103111
# is fixed in 10.46-1~deb13u3 from trixie-security. Upgrade without an
# exact version pin so the next security revision still builds, then
# assert the known-fixed floor.
COPY scripts/upgrade-min-debs.sh /tmp/upgrade-min-debs.sh
RUN /tmp/upgrade-min-debs.sh libpcre2-8-0=10.46-1~deb13u3 \
    && rm -f /tmp/upgrade-min-debs.sh

WORKDIR /app

# Copy the resolved venv and runtime code from the builder. Ownership is set
# at copy time so we don't need a follow-up recursive chown layer.
COPY --from=builder --chown=podex:podex /app/.venv /app/.venv
COPY --from=builder --chown=podex:podex /app/alembic.ini /app/alembic.ini
COPY --from=builder --chown=podex:podex /app/alembic /app/alembic
COPY --from=builder --chown=podex:podex /app/src /app/src

# Entrypoint comes from the build context (not the builder stage) — it is not
# part of the installed package. The executable bit is tracked by git.
COPY --chown=podex:podex scripts/start.sh /app/scripts/start.sh
COPY --chown=podex:podex scripts/healthcheck.py /app/scripts/healthcheck.py

USER 1001:1001

EXPOSE 8000

# /health is exact-path rate-limit exempt and deliberately independent of DB.
# This assumes port 8000 from the default CMD. A deployment that changes the
# listening port must also override the healthcheck to probe that port.
# The scheduler has no HTTP listener, so the probe decides the container's role
# first: PODEX_PROCESS_ROLE=api|scheduler when set, otherwise PID 1's argument
# vector alone, with a closed rule that never interprets shell. After at most
# four launchers (this entrypoint, tini/docker-init/dumb-init with their
# documented options, `env NAME=value ...`), only these forms are the scheduler:
#   python [-u|-B|-O|-OO ...] -m podex.scheduler_runner [args]
#   sh|bash|dash|ash -c '[exec] python [-u|-B|-O|-OO ...] -m podex.scheduler_runner'
# with no shell metacharacter in the script. PID 1 grants this only when its
# /proc/1/cgroup is identical to the probe's /proc/self/cgroup (Docker runs the
# healthcheck in the container's cgroup); if ownership cannot be established,
# the probe performs the HTTP check. Everything else, including compound
# scripts, script files and uv run, gets the HTTP check; such scheduler
# deployments must set PODEX_PROCESS_ROLE=scheduler. In a shared PID namespace
# (--pid=container:..., --pid=host, pods) set PODEX_PROCESS_ROLE=api or
# =scheduler explicitly. The value ignores case and surrounding whitespace;
# empty means unset. Other processes are never read. The scheduler role does
# not prove its progress.
HEALTHCHECK --interval=30s --timeout=5s --start-period=300s --start-interval=5s --retries=3 \
    CMD ["python", "/app/scripts/healthcheck.py"]

# start.sh optionally runs migrations (AUTO_MIGRATE=1) then exec's CMD.
# Default CMD serves the API via uvicorn from the resolved venv (PATH-first);
# the scheduler deployable overrides CMD with `python -m podex.scheduler_runner`
# and shares the same entrypoint contract. Uvicorn's access log is off because
# it prints full query strings (OAuth callback codes and state); the app's
# `podex.access` logger records method, path, status and duration instead.
ENTRYPOINT ["/app/scripts/start.sh"]
CMD ["uvicorn", "podex.main:app", "--host", "0.0.0.0", "--port", "8000", "--no-access-log"]
