# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog][kac], and this project adheres to
[Semantic Versioning][semver].

[kac]: https://keepachangelog.com/en/1.1.0/
[semver]: https://semver.org/spec/v2.0.0.html

## [Unreleased]

### Added

### Changed

### Deprecated

### Removed

### Fixed

### Security

## [0.41.52] - 2026-12-25

### Changed

- **adr**: mark ADRs 0005 and 0006 accepted (#939) (883ac1f)
- **deps**: update dependency minimatch to 11.0.19 (patch) (#991) (1ccfaef)
- **deps**: update oven/bun docker tag to 1.5.0 (minor) (#981) (66410f4)
- **deps**: update lgtm-hq/lgtm-ci action to v0.129.0 (minor) (#979) (452757e)
- **deps**: update lintro to 0.193.0 (minor) (#995) (c508b31)
- **deps**: update python:3.15-slim-trixie docker digest to 0f67aa5 (#992) (358b286)
- **deps**: update dependency glob to 15.0.9 (patch) (#990) (90c368e)
- **deps**: update lintro to 0.192.0 (minor) (#989) (8522976)
- **deps**: update dependency minimatch to 11.0.18 (patch) (#987) (f2981c7)
- **deps**: update lintro to 0.191.0 (minor) (#988) (e547cc5)
- **deps**: update dependency glob to 15.0.8 (patch) (#986) (9356c6d)
- **deps-dev**: update dependency pylint to 4.2.1 (patch) (#985) (a9032f2)
- **deps**: update python:3.15-slim-trixie docker digest to 614f360 (#984) (4d3b423)
- **deps**: update step-security/harden-runner action to v2.24.1 (patch) (#980)
  (3db0eb6)
- **deps**: update node.js to a74d637 (#982) (69f0601)
- **deps**: update python:3.15-slim-trixie docker digest to 5983850 (#983) (82f446b)
- **deps**: catch up on all Renovate updates (#977) (4f15bb3)
- **deps**: update node.js to 26.15.1 (patch) (#975) (4a8f545)
- **deps**: catch up on all Renovate updates (#974) (e8de5d7)
- use the shared TypeScript hold and run site jobs on Node 26 (#973) (08464d5)
- **deps**: lock file maintenance (#972) (9a39b55)
- **deps**: update lgtm-hq/lgtm-ci action to v0.125.0 (minor) (#754) (433087a)
- **deps**: update lintro to 0.190.0 (minor) (#960) (c500cc1)
- **deps**: update dependency astral-sh/uv to 0.13.17 (patch) (#968) (8016084)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.17 (patch) (#971) (804483a)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.16 (patch) (#970) (22c683b)
- **deps**: catch up on all Renovate updates (#969) (8dc8744)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.15 (patch) (#967) (b321c66)
- **deps**: update python:3.15-slim-trixie docker digest to b70a7fb (#966) (4f81d34)
- **deps**: catch up on all Renovate updates (#965) (33d37d9)
- **deps**: update dependency astral-sh/uv to 0.13.14 (patch) (#947) (f3a4cd5)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.14 (patch) (#964) (69db7c8)
- **deps**: catch up on all Renovate updates (#963) (2e540ee)
- **deps**: catch up on all Renovate updates (#959) (42f0056)
- **deps**: update python:3.15-slim-trixie docker digest to 41ffdbb (#958) (ebee53d)
- **deps**: catch up on all Renovate updates (#957) (70aa837)
- **deps**: lock file maintenance (#954) (6c21a7a)
- **deps**: update dependency source-map-js to 1.2.4 (patch) (#953) (7acf409)
- **deps**: update dependency source-map-js to 1.2.3 (patch) (#952) (83f1ba6)
- **deps**: update lintro to 0.183.0 (minor) (#951) (0bb1e86)
- **deps**: update oven/bun docker tag to 1.4.5 (patch) (#950) (83a81eb)
- **deps**: update dependency minimatch to 11.0.9 (patch) (#949) (0ce52f8)
- **deps**: update ghcr.io/lgtm-hq/py-lintro docker tag to 0.181.8 (patch) (#948)
  (ab6b1d8)
- **tests**: fail a hung backend test quickly and show where it is stuck (#934)
  (f636926)
- **deps**: update lintro to 0.181.7 (patch) (#943) (f7fb2da)

### Fixed

- **deps**: override css-select to 7 to clear domutils advisories (#994) (04ea8cc)

## [0.41.51] - 2026-11-17

### Fixed

- **derivatives**: refuse a summary provider whose model name cannot be stored (#918)
  (e614099)

## [0.41.50] - 2026-11-17

### Changed

- **adr**: mark ADRs 0010 to 0016, 0018 and 0019 accepted (#921) (5719545)
- **deps**: update ghcr.io/lgtm-hq/py-lintro docker tag to 0.181.6 (patch) (#926)
  (eb454b8)

### Fixed

- **derivatives**: list an episode's media without DISTINCT over a JSON column (#925)
  (b3349b1)

## [0.41.49] - 2026-11-17

### Fixed

- **takedowns**: refuse episode moves and deletes that would lift a takedown suppression
  (#900) (018ee36)

## [0.41.48] - 2026-11-17

### Changed

- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.9 (patch) (#913) (f61ab13)
- **deps**: update dependency astral-sh/uv to 0.13.9 (patch) (#912) (bc46460)

### Fixed

- **derivatives**: refuse an embedding provider whose model name cannot be stored (#908)
  (6a1411b)

## [0.41.47] - 2026-11-17

### Changed

- **deps**: update lintro to 0.181.5 (patch) (#911) (7b46744)

### Fixed

- **discovery**: keep numbered series episodes apart when grouping one run's records
  (#903) (8e0b889)

## [0.41.46] - 2026-11-17

### Changed

- **deps**: update lintro to 0.181.4 (patch) (#906) (0a44846)

### Fixed

- **derivatives**: record a failed embedding without a stale vector and catch every
  provider error (#899) (ffa9286)

## [0.41.45] - 2026-11-17

### Fixed

- **discovery**: stop listing discovery at known episodes after a complete walk (#887)
  (d8d3a1c)

## [0.41.44] - 2026-11-17

### Fixed

- **derivatives**: mark chunks failed when the database would reject their embedding
  vector (#893) (87daaf3)

## [0.41.43] - 2026-11-17

### Changed

- **deps**: update lintro to 0.181.3 (patch) (#892) (038fc71)

### Fixed

- **ops**: record podcast slugs longer than 120 characters in the audit log (#890)
  (563bf06)

## [0.41.42] - 2026-11-17

### Fixed

- **derivatives**: bind the embedding column so semantic chunks insert on PostgreSQL
  (#878) (4800518)

## [0.41.41] - 2026-11-17

### Fixed

- **takedowns**: keep suppression in force across rebuilds (#867) (33305f2)

## [0.41.40] - 2026-11-17

### Changed

- **deps**: update lintro to 0.181.2 (minor) (#882) (402c21c)

### Fixed

- **ops**: answer 409 or 422 instead of 500 when a podcast update conflicts or is too
  long (#880) (a0b41e6)

## [0.41.39] - 2026-11-16

### Fixed

- **extraction**: stop transcript cleanup from silently dropping the end of long
  transcripts (#873) (2e6fcb7)

## [0.41.38] - 2026-11-16

### Fixed

- **ops**: answer 422 for an unknown discovery source when creating a podcast (#871)
  (8145345)

## [0.41.37] - 2026-11-16

### Changed

- **deps**: update lintro to 0.180.37 (patch) (#869) (654f6ec)
- **backend**: raise coverage on modules that are about to run in production (#863)
  (bae7e41)
- **ci**: evaluate expressions and branch filters in the concurrency contract test as
  GitHub does (#859) (178ca48)

### Fixed

- **billing**: consume paid API quota atomically (#861) (29c00d2)

## [0.41.36] - 2026-11-16

### Changed

- **api**: split api/v2/auth.py into auth and account routers (#857) (6f0a8b8)

### Fixed

- **logging**: make header-name, method, host and scheme checks exact and bound printed
  integers (#860) (cd9c339)

## [0.41.35] - 2026-11-16

### Changed

- **deps**: update lintro to 0.180.36 (patch) (#856) (6a7e3c6)

### Fixed

- **logging**: bound integer header values, single-source the limit and match ASCII
  digits only (#853) (b877d0d)

## [0.41.34] - 2026-11-16

### Changed

- **logging**: fail when a size bound in the third-party log filter is removed (#851)
  (3a00f1e)
- **deps**: update lintro to 0.180.35 (patch) (#850) (787a5d8)

### Fixed

- **security**: keep configured values out of first-use setting failures (#848)
  (2699d6b)

## [0.41.33] - 2026-11-16

### Changed

- **logging**: make the log-boundary timing tests robust on busy runners (#840)
  (f382bb4)

### Fixed

- **ci**: preserve validation for every main commit (#844) (925f8e2)

## [0.41.32] - 2026-11-16

### Fixed

- **security**: sanitise start-up errors raised while settings and the database engine
  load (#841) (dbdeb7a)

## [0.41.31] - 2026-11-16

### Fixed

- **security**: keep credentials and provider text out of third-party SDK logs (#837)
  (82d0788)

## [0.41.30] - 2026-11-16

### Fixed

- **scheduler**: log start, ticks and stop at the default level in the standalone runner
  (#833) (aa74a36)

## [0.41.29] - 2026-11-16

### Changed

- **deps**: lock file maintenance (#831) (a5fbec0)

### Fixed

- **ingest**: store allowlisted error descriptors instead of raw failure text (#818)
  (1352976)

## [0.41.28] - 2026-11-15

### Changed

- correct AGENTS.md, CONTRIBUTING.md and README to match main (#814) (01c4299)
- **deps**: update dependency glob to 14.0.6 (patch) (#829) (857ee3d)
- **deps-dev**: update dependency pylint to 4.1.4 (patch) (#828) (4a374f6)
- **deps**: update dependency glob to 14.0.5 (patch) (#826) (6567564)
- **deps**: update lintro to 0.180.34 (patch) (#827) (6c603c7)

### Fixed

- **docker**: decide the health probe's role explicitly and smoke a scheduler container
  (#820) (694c0a1)

## [0.41.27] - 2026-11-14

### Changed

- **release**: version 0.41.26 (#817) (0d35ec3)

### Fixed

- **ci**: stop passing the per-platform smoke script on the split path (#823) (478f6b9)

## [0.41.26] - 2026-11-14

### Changed

- **ci**: report scheduled maintenance failures (#815) (f67ef7c)
- **backend**: run PostgreSQL application tests in CI (#796) (5ef8892)
- **docker**: add healthchecks and image smoke tests (#795) (e36fe68)
- **auth**: compare failed-exchange responses independently of the clock (#813)
  (178a6d2)

### Fixed

- **security**: mask secret settings and redact free-text credentials (#797) (4da6a43)

## [0.41.25] - 2026-11-14

### Changed

- **deps**: update lintro to 0.180.33 (patch) (#809) (6bd822f)

### Fixed

- **security**: keep OAuth credentials out of logs and error reports (#778) (99dfd7f)

## [0.41.24] - 2026-11-14

### Fixed

- **retention**: stop gating purge on episode-wide candidate confidence (#792) (ec65167)
- **auth**: constrain sign-in redirects to this site (#791) (826f5a9)

## [0.41.23] - 2026-11-14

### Changed

- **ci**: extend CodeQL to JS and Actions (#781) (19c1d1b)
- **deps**: update lintro to 0.180.32 (patch) (#785) (fe1be68)

### Fixed

- **retention**: hash verified encrypted transcript input before purge (#783) (162445b)
- **frontend**: escape script JSON (#787) (b69a769)
- **backend**: bound anthropic support and test the real client (#782) (91cae2c)

## [0.41.22] - 2026-11-14

### Changed

- **ci**: remove obsolete lgtm-ci workarounds (#777) (3bbd2ed)
- **deps**: update lintro to 0.180.31 (patch) (#772) (2a913ee)
- **release**: version 0.41.21 (#775) (4bc405a)

### Fixed

- **security**: bound webhook and callback edges (#776) (a54cf72)

## [0.41.21] - 2026-11-14

### Changed

- **deps**: update dependency minimatch to 11.0.8 (patch) (#774) (5892b1d)
- **ci**: pin Lintro image by tag@digest and guard lgtm-ci pins (#759) (228e8d3)

### Fixed

- **retention**: advance sweeps beyond the first transcript batch (#768) (4a3d23c)

## [0.41.20] - 2026-11-14

### Fixed

- **scheduler**: stop discovery for paused podcasts (#766) (cd40b2a)

## [0.41.19] - 2026-11-14

### Fixed

- **extraction**: keep skipped_over_limit when the summary is rebuilt (#765) (0f8051b)

## [0.41.18] - 2026-11-14

### Fixed

- **ci**: complete image build allowlists (#755) (90f6cd4)

## [0.41.17] - 2026-11-14

### Changed

- **deps-dev**: update dependency lintro to 0.180.30 (patch) (#756) (25cabcd)

### Fixed

- **security**: handle non-ASCII auth inputs (#757) (a4942cd)

## [0.41.16] - 2026-11-14

### Changed

- **deps**: update dependency lgtm-hq/lgtm-ci to v0.98.3 (minor) (#657) (03c27e9)

### Fixed

- **media**: preserve references when merging canonical media (#745) (2a67bf6)
- **ingest**: bound outbound RSS requests (#748) (e8239f3)
- **security**: share constant-time ops verification (#744) (8c7fe72)

## [0.41.15] - 2026-11-14

### Fixed

- **db**: freeze vector type compilation in migration 0010 (#746) (e15f422)

## [0.41.14] - 2026-11-14

### Changed

- **deps**: update dependency minimatch to 11.0.7 (patch) (#743) (0c836f5)

### Fixed

- **scheduler**: preserve due scheduled work (#739) (a53c6e6)

## [0.41.13] - 2026-11-14

### Changed

- **deps**: update pgvector/pgvector:pg16 docker digest to 484e838 (#674) (899aee0)
- **deps-dev**: update dependency lintro to 0.180.18 (patch) (#676) (27f4287)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.8 (patch) (#673) (f1683b1)
- **deps-dev**: update dependency lintro to 0.180.14 (patch) (#672) (174b5b5)
- **deps-dev**: update dependency lintro to 0.180.8 (patch) (#671) (607d364)
- **deps-dev**: update dependency lintro to 0.180.4 (patch) (#669) (0e89778)
- **deps-dev**: update dependency lintro to 0.180.1 (minor) (#668) (9d4b219)
- **deps**: update node.js to 26.13.1 (patch) (#667) (75e27c7)
- **deps-dev**: update dependency lintro to 0.179.1 (patch) (#666) (13d81d4)
- **deps-dev**: update dependency lintro to 0.179.0 (minor) (#665) (b471f8b)
- **deps**: update dependency glob to 14.0.4 (patch) (#663) (c876e4e)
- **deps-dev**: update dependency lintro to 0.178.2 (patch) (#664) (e75fb49)
- **deps**: lock file maintenance (#662) (89bfe6c)
- **deps**: update dependency minimatch to 11.0.5 (patch) (#661) (358c9cf)
- **deps**: update python:3.15-slim-trixie docker digest to 65a65fc (#660) (9d79af5)
- **deps**: update step-security/harden-runner action to v2.22.4 (patch) (#659)
  (faeb932)
- **deps-dev**: update dependency lintro to 0.178.1 (minor) (#656) (262d8bb)
- **deps**: update python:3.15-slim-trixie docker digest to e97b88e (#655) (7c05981)
- **deps**: update node.js to 5adad64 (#653) (e33b417)
- **deps**: update python:3.15-slim-trixie docker digest to f0aecb3 (#654) (692c696)
- **deps-dev**: update dependency lintro to 0.177.24 (patch) (#651) (ff2ff5e)
- **deps-dev**: update dependency lintro to 0.177.22 (patch) (#650) (8b6e68d)
- **deps**: lock file maintenance (#621) (c108554)
- **deps-dev**: update dependency lintro to 0.177.19 (patch) (#649) (e2421fb)
- **deps**: update oven/bun docker tag to 1.4.4 (patch) (#616) (5cc63e4)
- **deps**: update github-actions (#615) (1c4eca9)
- **deps-dev**: update dependency lintro to 0.177.18 (patch) (#648) (62b1d8f)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.84.1 (minor) (#629) (f1500e9)
- **deps-dev**: update dependency lintro to 0.177.15 (patch) (#647) (cbf2c99)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.7 (patch) (#646) (00fdf82)
- **deps**: update python:3.15-slim-trixie docker digest to 8c13a3f (#611) (bbc2095)
- **deps-dev**: update dependency lintro to 0.177.12 (patch) (#645) (cff22d5)
- add all-checks gate workflow (#609) (5ec3a36)
- **deps**: update dependency @types/node to 26.6.6 (patch) (#644) (943021c)
- **deps-dev**: update dependency lintro to 0.177.11 (patch) (#643) (5f3b3d7)
- **deps-dev**: update dependency lintro to 0.173.3 (patch) (#639) (19e5a2c)
- **ci**: make podex runner-switch ready (#640) (bc41ae2)
- restore block egress policy and pin lgtm-ci v0.79.2 (#638) (63f2177)
- **deps**: update node.js to 26.13.0 (minor) (#633) (96c719e)

### Fixed

- **ingest**: write a valid run status during discovery (#737) (702fd32)
- **deps**: clear the dependency security audit findings (#738) (b0135ec)

## [0.41.12] - 2026-10-29

### Changed

- adopt lgtm-ci v0.79.0 and map CODEX_AUTH_JSON for subscription reviews (#632)
  (e653aa3)
- **deps**: update node.js to 9481667 (#631) (f1acfd7)
- **deps**: update node.js to 26.12.1 (major) (#630) (dbf2256)
- **deps**: update lgtm-hq/lgtm-ci to v0.78.1 (#628) (3693e24)

### Fixed

- **quality**: clear the backend lint baseline (#634) (f2736ab)

## [0.41.11] - 2026-10-27

### Fixed

- **ci**: cover remaining reusable calls with audit egress (#626) (8a1bfef)

## [0.41.10] - 2026-10-27

### Changed

- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.6 (patch) (#623) (498e192)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.5 (patch) (#612) (6163598)
- **deps**: update astral-sh/setup-uv action to v10.3.1 (patch) (#610) (b3140f7)
- **deps**: update node.js to 24.22.1 (patch) (#608) (18d3f35)
- **deps**: update dependency ubuntu to 26.04 (major) (#569) (59f5afa)

### Fixed

- **ci**: temporarily switch harden-runner egress to audit (#625) (c52f3bf)
- **security**: patch fast-uri and happy-dom together (#619) (0e21b79)
- **ci**: allow Python matrix artifact results service (#613) (2400535)

## [0.41.9] - 2026-10-21

### Changed

- **deps**: update dependency lgtm-hq/lgtm-ci to v0.78.0 (minor) (#605) (d004a34)
- **deps**: update node.js to a615538 (#602) (ba9dead)
- **deps**: update python:3.15-slim-trixie docker digest to f5b92f2 (#603) (e324487)
- **deps**: update python:3.15-slim-trixie docker digest to f11aa5d (#601) (2c724f3)
- **deps-dev**: update dependency lintro to 0.173.1 (minor) (#598) (12d69c9)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.4 (patch) (#597) (86cb79c)

### Fixed

- **ci**: run actionlint over the whole repo; allow ubuntu-26.04 labels (#606) (b668b3b)

## [0.41.8] - 2026-10-20

### Changed

- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.3 (patch) (#595) (0e893c3)
- **deps**: update step-security/harden-runner action to v2.22.2 (patch) (#596)
  (b1dbe09)
- **deps**: lock file maintenance (#594) (3deb668)
- **deps**: update dependency happy-dom to 21.0.3 (patch) (#593) (aa44cd5)
- **deps**: update test-tools to 5.0.5 (patch) (#592) (73f0f06)
- **deps**: update python:3.15-slim-trixie docker digest to 2da6760 (#591) (45a669e)
- **deps**: update python:3.15-slim-trixie docker digest to d802f03 (#590) (7282b9f)
- **deps**: update test-tools to 5.0.4 (patch) (#589) (ebd9f34)
- **deps**: update dependency happy-dom to 21.0.1 (major) (#588) (e07a8a5)
- **deps**: update node.js to 24.22.0 (minor) (#587) (33fe0f8)
- **deps**: update python:3.15-slim-trixie docker digest to f48fda6 (#586) (0f93e3f)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.1 (patch) (#585) (f65b202)
- **deps**: update python docker tag to 3.15 (minor) (#583) (edeb556)
- **deps**: update dependency fast-uri to 4.2.2 (patch) (#584) (e346563)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.13.0 (minor) (#582) (bb8cf63)
- **deps**: update docker/dockerfile docker tag to 1.28 (minor) (#581) (5755d48)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.77.7 (patch) (#579) (ea34ed9)
- **deps**: update oven/bun docker tag to 1.4.3 (patch) (#580) (72f5ff2)
- **deps**: update dependency happy-dom to 20.14.6 (patch) (#578) (9c0b30b)
- **deps**: update dependency @types/node to 26.6.5 (patch) (#577) (c6f2ae3)
- **deps**: update all major dependencies (major) (#524) (9b406ed)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.77.5 (minor) (#570) (76a7c70)
- **deps**: update python:3.14-slim-trixie docker digest to a2b82f3 (#576) (c20f159)
- **deps**: update github-actions (#533) (7260ac7)
- **deps**: update node.js to 173f125 (#575) (c3ca50a)
- **deps**: update dependency fast-uri to 4.2.1 (minor) (#531) (b14d3e4)

### Fixed

- **deps**: bump certifi to 2026.10.19 (GHSA-6q48-6c7w-9gw2) (#599) (1de5a0f)

## [0.41.7] - 2026-10-12

### Changed

- **deps**: update dependency lgtm-hq/lgtm-ci to v0.75.2 (patch) (#568) (f710f01)

### Fixed

- **deps**: override source-map-js to 1.2.2 for GHSA-68fv-2mgg-jv7q (#573) (5ca543f)

## [0.41.6] - 2026-10-04

### Changed

- **deps-dev**: update dependency lintro to 0.171.3 (patch) (#567) (18a2903)
- **deps**: update python:3.14-slim-trixie docker digest to c3e521d (#566) (5b96c0e)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.23 (patch) (#563) (c175c99)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.75.1 (minor) (#540) (e4daf45)
- **deps-dev**: update dependency lintro to 0.171.2 (patch) (#559) (9036f8a)

### Fixed

- **ci**: grant checks:read so auto-rerun can start (#564) (b193870)

## [0.41.5] - 2026-10-03

### Fixed

- **ci**: add a combined required test gate (#552) (92f59e9)

## [0.41.4] - 2026-10-03

### Changed

- **deps**: update test-tools to 5.0.3 (patch) (#554) (ffed3fd)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.22 (patch) (#549) (0133026)
- **deps**: update python:3.14-slim-bookworm docker digest to c8137f4 (#548) (0badd83)
- **deps**: update docker/dockerfile:1.27 docker digest to 4edf897 (#547) (03096fc)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.21 (patch) (#546) (14d3f75)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.20 (patch) (#545) (90704d8)
- **deps**: update dependency @types/node to 26.6.3 (patch) (#544) (907d322)
- **deps**: update test-tools to 5.0.2 (patch) (#543) (99a3b2a)
- **deps**: lock file maintenance (#541) (26e8b9d)
- **deps-dev**: update dependency lintro to 0.171.1 (minor) (#539) (0373528)
- **deps-dev**: update dependency lintro to 0.170.0 (minor) (#538) (a6aea06)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.19 (patch) (#537) (7366557)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.18 (patch) (#535) (ba0c82d)
- **deps**: update dependency @types/node to 26.6.2 (patch) (#534) (57387dd)
- **deps-dev**: update dependency lintro to 0.168.3 (patch) (#532) (7be612e)
- **deps-dev**: update dependency lintro to 0.168.1 (patch) (#530) (212fd17)
- **deps-dev**: update dependency lintro to 0.168.0 (minor) (#529) (af4aaf9)
- **deps**: lock file maintenance (#528) (bb5359f)
- **deps-dev**: update dependency lintro to 0.167.0 (minor) (#527) (c4428b5)
- **deps-dev**: update dependency lintro to 0.166.0 (minor) (#526) (604c617)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.74.6 (patch) (#525) (30d4904)
- **deps**: update dependency @types/node to 26.6.1 (minor) (#523) (ab76f1c)
- **deps**: update test-tools to 5.0.1 (patch) (#522) (f2637f1)
- **deps**: update dependency fast-uri to 4.1.5 (patch) (#520) (9428e37)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.17 (patch) (#521) (bed8fe1)
- **deps**: update python:3.14-slim-bookworm docker digest to 82bc3c5 (#519) (4813518)
- **deps**: update node.js to 0e0ff40 (#518) (ccd0e8c)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.74.5 (patch) (#516) (1dc5c4f)
- **deps-dev**: update dependency lintro to 0.165.0 (minor) (#517) (7db7345)
- **deps-dev**: update dependency lintro to 0.163.0 (minor) (#515) (9f8283b)
- **deps**: update dependency @types/node to 26.5.1 (minor) (#496) (c2f8e69)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.15 (patch) (#514) (8f941c0)
- **deps**: update dependency happy-dom to 20.14.5 (patch) (#513) (bb00f3b)
- **deps**: update node.js to 24.21.0 (minor) (#490) (a04ef90)
- **deps**: update astral-sh/setup-uv action to v10.1.0 (minor) (#495) (038516f)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.74.4 (minor) (#497) (2608210)
- **deps**: update react monorepo to 19.3.0 (minor) (#512) (2637cf6)
- **deps-dev**: update dependency lintro to 0.160.1 (minor) (#511) (7c59752)
- **deps-dev**: update dependency lintro to 0.159.6 (patch) (#510) (1671779)
- **deps-dev**: update dependency lintro to 0.159.4 (patch) (#509) (4183f4c)
- **deps-dev**: update dependency lintro to 0.159.3 (patch) (#508) (6b53c56)
- **deps-dev**: update dependency lintro to 0.159.2 (minor) (#506) (c2b9e3f)
- **deps**: update dependency happy-dom to 20.14.3 (patch) (#505) (0612832)
- **deps**: update dependency happy-dom to 20.14.2 (patch) (#504) (e43b470)
- **deps-dev**: update dependency lintro to 0.156.4 (patch) (#503) (7e39253)
- **deps-dev**: update dependency lintro to 0.156.3 (patch) (#502) (b8019ae)
- **deps-dev**: update dependency lintro to 0.156.2 (patch) (#501) (ac0e133)
- **deps-dev**: update dependency lintro to 0.156.1 (patch) (#500) (83d7438)
- **deps-dev**: update dependency lintro to 0.156.0 (minor) (#499) (74a48c3)
- **deps-dev**: update dependency lintro to 0.154.1 (minor) (#498) (9399d7f)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.13 (patch) (#493) (1ce0a4e)
- **deps-dev**: update dependency lintro to 0.153.6 (patch) (#494) (c71af04)
- **deps-dev**: update dependency lintro to 0.153.4 (patch) (#492) (53df127)
- **deps-dev**: update dependency lintro to 0.153.1 (minor) (#491) (4a823ce)
- **deps-dev**: update dependency lintro to 0.152.7 (minor) (#489) (ba4e2ab)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.12 (patch) (#488) (25e4f26)
- **deps-dev**: update dependency lintro to 0.151.1 (minor) (#486) (168bc7f)
- **deps-dev**: update dependency lintro to 0.149.0 (minor) (#485) (5ee85af)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.11 (patch) (#484) (e0650bc)
- **deps-dev**: update dependency lintro to 0.148.1 (patch) (#483) (7ece633)
- **deps-dev**: update dependency lintro to 0.148.0 (minor) (#482) (2a46207)
- **deps**: lgtm-ci v0.69.8 pin (#481) (5a2963e)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.69.7 (patch) (#480) (f31b6df)
- **deps**: update dependency happy-dom to 20.14.0 (minor) (#476) (29eafaa)
- **deps-dev**: update dependency lintro to 0.147.7 (patch) (#479) (d3f8a4f)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.69.6 (patch) (#475) (424229f)
- **deps**: update all major dependencies to 5.0.0 (major) (#472) (335193f)
- **deps-dev**: update dependency lintro to 0.147.4 (patch) (#478) (808098f)
- **deps**: lock file maintenance (#477) (d1a6015)

### Fixed

- **deps**: resolve open security advisories (#553) (08259af)

## [0.41.3] - 2026-09-06

### Changed

- **deps**: update dependency lgtm-hq/lgtm-ci to v0.69.5 (patch) (#470) (328a732)
- **deps**: update dependency @types/react-dom to 19.2.7 (patch) (#469) (712a6b2)
- **deps**: update dependency @types/react-dom to 19.2.6 (patch) (#468) (86ca82b)
- **deps-dev**: update dependency lintro to 0.147.3 (patch) (#467) (150f179)
- **release**: version 0.41.1 (#463) (b61b55e)
- **deps**: update astral-sh/setup-uv action to v10.0.1 (major) (#459) (7c2eebb)

### Fixed

- **ci**: inline the SBOM release-asset upload (#471) (96731e7)

## [0.41.2] - 2026-09-05

### Changed

- **deps**: update dependency happy-dom to 20.13.2 (minor) (#457) (087e02b)

### Fixed

- **ci**: restore unconditional required-check callers (#464) (501ae70)

## [0.41.1] - 2026-09-05

### Changed

- **deps-dev**: update dependency lintro to 0.147.1 (patch) (#458) (ddd4307)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.69.4 (patch) (#438) (0f19b88)
- **ci**: close caller-side lgtm-ci bootstrap gaps (#455) (9413e46)
- **deps-dev**: update dependency lintro to 0.147.0 (minor) (#456) (f07da72)
- **deps**: update oven/bun docker tag to 1.4.2 (patch) (#443) (8b75cec)
- **deps**: update step-security/harden-runner action to v2.21.1 (patch) (#444)
  (994ee93)
- **deps**: update dependency fast-uri to 4.1.4 (patch) (#437) (04f727b)
- **deps**: update dependency @types/node to 26.4.1 (minor) (#415) (6e08463)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.69.2 (minor) (#416) (fca9e30)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.10 (patch) (#436) (e8b8e28)
- **deps**: update dependency js-yaml to 4.3.2 (patch) (#435) (1bb0cd4)
- **deps**: update docker/dockerfile docker tag to 1.27 (minor) (#417) (7ff0592)
- **deps**: update dependency @testing-library/react to 16.3.3 (patch) (#434) (3df0628)
- **deps**: update node.js to 24.20.0 (minor) (#418) (1c8bfbd)
- **deps**: update python:3.14-slim-bookworm docker digest to 9ab8d9c (#433) (1db1528)
- **deps**: update oven/bun docker tag to 1.4.1 (minor) (#432) (80d00a2)
- **deps-dev**: update dependency lintro to 0.135.1 (patch) (#431) (337e390)
- **deps-dev**: update dependency lintro to 0.135.0 (minor) (#430) (766de81)
- **deps-dev**: update dependency lintro to 0.132.0 (minor) (#429) (c76a1e8)
- **deps-dev**: update dependency lintro to 0.131.5 (minor) (#428) (fb0bc6a)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.7 (patch) (#427) (a4e9c08)
- **deps**: update test-tools to 4.1.11 (patch) (#426) (28be7c6)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.12.6 (patch) (#425) (48edc34)
- **deps**: update dependency happy-dom to 20.11.6 (patch) (#424) (ea93a58)
- **deps**: update dependency fast-uri to 4.1.3 (patch) (#423) (1385e97)
- **deps**: update dependency @types/react-dom to 19.2.5 (patch) (#422) (3669931)
- **deps**: update python:3.14-slim-bookworm docker digest to 416f0db (#421) (44600a3)
- **deps**: update github-actions (e0fff4e)

### Fixed

- **ci**: fire required checks on dependency-manifest PRs (#461) (171b4cf)

## [0.41.0] - 2026-08-26

### Added

- add org AI review via lgtm-ci reusable (a6b3576)

### Changed

- **deps**: update react monorepo (#414) (b5bc05b)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.11.33 (patch) (#408) (f8cb936)
- **deps**: update python:3.14-slim-bookworm docker digest to 23c5939 (#413) (a31bac0)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.63.1 (minor) (#404) (16cfa6f)
- **deps-dev**: update dependency lintro to 0.91.31 (patch) (#405) (0000867)
- **deps**: lock file maintenance (#407) (7e8bc84)
- **deps**: update dependency happy-dom to 20.11.1 (patch) (#406) (a90587c)
- **deps**: update dependency cryptography to 50.0.0 (major) [security] (#410) (5dd57d3)
- **deps-dev**: update dependency lintro to 0.91.19 (patch) (#403) (3f0f9ca)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.11.32 (patch) (#402) (79c2a19)
- **deps-dev**: update dependency lintro to 0.91.11 (patch) (#401) (fea9f6d)
- **deps-dev**: update dependency lintro to 0.91.8 (patch) (#400) (08d9996)
- **deps-dev**: update dependency lintro to 0.91.6 (patch) (#399) (dfdc041)
- **deps-dev**: update dependency lintro to 0.91.4 (patch) (#398) (46f85f1)
- **deps-dev**: update dependency lintro to 0.91.2 (patch) (#397) (5ea299c)
- **deps**: update all major dependencies (major) (#396) (40d8592)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.59.2 (patch) (#383) (3670cdd)
- **deps**: update all major dependencies (major) (#384) (6e1e714)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.11.31 (patch) (#395) (16e482b)
- **deps**: update dependency happy-dom to 20.11.0 (minor) (#393) (dc48d0b)
- **deps-dev**: update dependency lintro to 0.91.1 (minor) (#394) (9970db4)
- **deps-dev**: update dependency lintro to 0.90.0 (minor) (#392) (386b74d)
- **ops**: move staging deployment stack to podex-ops (#391) (891b339)

## [0.40.1] - 2026-07-21

### Changed

- **enrichment**: settings-driven provider registry (#387) (20c8672)
- **enrichment**: move Wikipedia signals and stop words into packaged TOML (#386)
  (5cdfc65)

### Fixed

- **enrichment**: implement documented OMDB/TMDB fallback behaviors (#388) (5d4dc4c)

## [0.40.0] - 2026-07-21

### Changed

- **config**: nest rate_limit through observability settings domains (#375) (22bc798)
- **adr**: establish ADR practice — directory, template, and convention (#363) (feec8fe)
- **deps-dev**: update dependency lintro to 0.88.1 (minor) (#377) (93d24da)
- **deps**: update ghcr.io/astral-sh/uv docker tag to 0.11.30 (patch) (#376) (2c0168e)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.59.1 (patch) (#373) (65384c1)
- **config**: nested settings foundation — DatabaseSettings + ADR 0001 (#374) (6e3b6fa)
- **deps**: update actions/checkout action to v7.0.1 (patch) (#372) (f94dcbe)
- **enrichment**: split media enricher tests into per-provider modules (#364) (5e9f98e)
- **deps-dev**: update dependency lintro to 0.87.1 (patch) (#345) (cde98a5)
- **enrichment**: strengthen weak assertions across enrichment suites (#344) (78d0825)
- **deps-dev**: update dependency lintro to 0.87.0 (minor) (#342) (280ab7d)

## [0.39.1] - 2026-07-20

### Fixed

- **enrichment**: resolve post-merge review findings in the enrichment service layer
  (#336) (a4b50e7)

## [0.39.0] - 2026-07-20

### Added

- **observability**: expose gated Prometheus /metrics endpoint (#331) (12f4fd0)
- **billing**: add Paddle checkout and signed webhook entitlement (#332) (45b238e)

### Changed

- **deps-dev**: update dependency lintro to 0.85.1 (minor) (#340) (088307e)
- **deps-dev**: update dependency lintro to 0.84.1 (patch) (#338) (f1430c1)

## [0.38.0] - 2026-07-20

### Added

- **ops**: prepare backend for Neon managed Postgres (#330) (1abb55a)

### Changed

- **deps-dev**: update dependency lintro to 0.84.0 (minor) (#335) (3d545c9)

## [0.37.2] - 2026-07-20

### Fixed

- **enrichment**: harden provider modules per post-merge review (#312-#316, #322) (#329)
  (5f4d7a0)

## [0.37.1] - 2026-07-20

### Changed

- **transcripts**: add env-gated R2 integration smoke for encrypted S3 store (#324)
  (4c74684)

### Fixed

- **extraction**: resolve post-merge review findings in extraction_review (#327)
  (0b7eb6e)

## [0.37.0] - 2026-07-20

### Added

- **auth**: add WorkOS AuthKit sign-in with self-host magic-link fallback (#325)
  (84e9b63)

## [0.36.0] - 2026-07-20

### Added

- **observability**: add Sentry error tracking for backend and frontend (#323) (08115fc)

## [0.35.0] - 2026-07-19

### Added

- **accounts**: add self-serve data export and account deletion (#293) (ae3391e)

## [0.34.1] - 2026-07-19

### Fixed

- **security**: harden the magic-link flow (#291) (c7954fb)

## [0.34.0] - 2026-07-19

### Added

- **ops**: add DMCA takedown intake, decision workflow, and coordinated suppression
  (#290) (7cf0338)
- **frontend**: add account pages for sign-in, saved, follows, alerts, and settings
  (#288) (3db6d31)

## [0.33.0] - 2026-07-19

### Added

- **frontend**: add ops console UI for dashboard, podcasts, pipelines, and retention
  (#284) (a29fc5d)

## [0.32.0] - 2026-07-19

### Added

- **ops**: add audit log, podcast management, and guarded ops API (#282) (ae870ba)

## [0.31.0] - 2026-07-18

### Added

- **api**: add account auth, personalization, and billing endpoints (#281) (982eed1)
- **accounts**: add alert rules, evaluation, and digest delivery (#279) (6152419)

## [0.30.0] - 2026-07-18

### Added

- **accounts**: add account identity, sessions, saves, follows, and preferences (#277)
  (5f17e7b)

## [0.29.0] - 2026-07-18

### Added

- **services**: add transcript retention, sampling, and encrypted artifact services
  (#276) (6d36e00)
- **models**: restore transcript retention columns and add digest, artifact, and policy
  models (#274) (a5f4289)

## [0.28.0] - 2026-07-18

### Added

- **derivatives**: add chunking, summaries, triples, and orchestration (#270) (875e945)

## [0.27.0] - 2026-07-18

### Added

- **models**: add derivative-layer models and migration (#268) (a1d4adb)

## [0.26.1] - 2026-07-18

### Fixed

- **security**: harden LLM extraction against transcript prompt injection (#266)
  (4a341af)

## [0.26.0] - 2026-07-18

### Added

- **media**: add canonical merge, split, and ops media commands (#264) (04fb105)

## [0.25.0] - 2026-07-18

### Added

- **media**: complete enrichment provider registry and pipeline (#262) (b7532bf)

## [0.24.0] - 2026-07-18

### Added

- **media**: add enrichment provider framework with OpenLibrary and Wikipedia (#261)
  (e9cad08)
- **media**: add alias normalization and canonical matching services (#259) (c69a02c)

## [0.23.0] - 2026-07-18

### Added

- **models**: add media alias and external-reference models (#257) (3aac66c)

## [0.22.0] - 2026-07-18

### Added

- **extraction**: persist extraction results as replay-safe review candidates (#255)
  (3839355)

## [0.21.0] - 2026-07-18

### Added

- **extraction**: add LLM extraction workflow behind the prompt injection seam (#253)
  (a7604cd)

## [0.20.0] - 2026-07-18

### Added

- **models**: add transcript, mention-candidate, and review-queue models (#251)
  (29e104b)

## [0.19.0] - 2026-07-18

### Added

- **scheduler**: add scheduling primitives and recurring episode discovery (#249)
  (6cbb8a1)

## [0.18.0] - 2026-07-18

### Added

- **ingest**: add discovery providers and cross-source dedup orchestrator (#247)
  (f61c574)

## [0.17.0] - 2026-07-18

### Added

- **models**: add discovery-tracking columns for cross-provider dedup (#245) (80589b3)

## [0.16.0] - 2026-07-18

### Added

- **models**: add IngestionRun audit model and migration (#243) (965614b)

### Changed

- **api**: adopt RFC 9457 Problem Details for the v2 error envelope (#242) (0776560)
- **api**: replace identifier prefix constants with an IdentifierKind StrEnum (#240)
  (06d3712)

## [0.15.1] - 2026-07-18

### Changed

- **lint**: enforce #29 prompt boundary with repo-local semgrep rule (#237) (90b9d81)
- **deps-dev**: update dependency lintro to 0.81.1 (patch) (#238) (65ba153)
- **deps-dev**: update dependency lintro to 0.81.0 (minor) (#231) (aa1da78)
- **deps**: update all major dependencies (major) (#219) (3ec3764)
- **deps**: update python docker tag to 3.14 (minor) (#218) (ce15832)

### Fixed

- **cache**: distinguish cached None from a miss in get_or_compute (#239) (7fdc6a2)

## [0.15.0] - 2026-07-18

### Added

- **frontend**: SEO baseline, sitemap, and public legal pages (#216) (f085945)

### Changed

- expand catalog acceptance coverage for current v2 API (#215) (ce638f9)

## [0.14.0] - 2026-07-18

### Added

- **api**: standardize v2 pagination, error envelope, and public IDs (#217) (5a8dc45)

### Changed

- **deps**: pin postgres docker tag to 57c72fd (#228) (bf4f4fa)
- **deps**: update node.js to 22.23.1 (minor) (#214) (06924ee)
- **deps**: update docker/dockerfile docker tag to 1.25 (minor) (#213) (90ebe57)
- **env**: add staging deployment compose and docs (#203) (37ef427)

## [0.13.0] - 2026-07-18

### Added

- **api**: extract query services and add cached stats (#204) (c440338)

## [0.12.3] - 2026-07-18

### Fixed

- **api**: back rate limiter with Redis shared store (#202) (5c1f06a)

## [0.12.2] - 2026-07-18

### Fixed

- **ci**: make docker scan gate advisory until suppressions can load (#224) (a542aa2)

## [0.12.1] - 2026-07-18

### Fixed

- **docker**: unblock tag-publish Trivy gate on unfixed base CVEs (#221) (98b50e6)

## [0.12.0] - 2026-07-18

### Added

- **docker**: build and publish backend and frontend images to GHCR (#208) (86acfd2)

### Changed

- **ci**: adopt remaining lgtm-ci security workflows (#206) (a8fcbb1)
- **ci**: finish lint config scaffolding for lgtm-ci adoption (#207) (638266f)
- **deps-dev**: update dependency lintro to 0.80.10 (patch) (#205) (fbdcf24)
- **deps-dev**: update dependency lintro to 0.80.9 (patch) (#197) (54ad33e)
- **deps**: pin dependency openapi-typescript to 7.13.0 (#195) (2666342)

### Fixed

- **ci**: grant contents: write to sbom caller job (#210) (c1ced59)

## [0.11.0] - 2026-07-17

### Added

- **frontend**: generate typed API client from OpenAPI schema (#184) (450c90b)

## [0.10.0] - 2026-07-17

### Added

- **api**: add per-IP rate limiting and request-context logging (#183) (970d3d5)

### Changed

- **security**: allowlist example env placeholders in secret scanning (#186) (57c2c1a)
- **deps-dev**: update dependency lintro to 0.80.8 (patch) (#191) (aa9d538)

## [0.9.0] - 2026-07-17

### Added

- **frontend**: add loading and empty state components (#185) (317c9c6)

### Changed

- **backend**: add Google docstrings to helper functions (#182) (2f8c1b6)
- add AGENTS.md with Cursor Cloud setup instructions (#178) (b6760d4)
- **api**: add cross-resource v2 API smoke coverage (#187) (960d14e)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.57.1 (minor) (#189) (6df75e3)
- **deps**: group TypeScript with Astro tooling in Renovate (#181) (943d6bb)
- **deps-dev**: update dependency lintro to 0.80.7 (patch) (#188) (effe1ff)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.55.0 (minor) (#176) (50cbd50)
- **deps-dev**: update dependency lintro to 0.80.6 (patch) (#180) (97c74d1)
- **deps-dev**: update dependency lintro to 0.80.5 (patch) (#179) (41544e7)
- **deps-dev**: update dependency lintro to 0.80.4 (patch) (#177) (5b44506)
- **deps-dev**: update dependency lintro to 0.80.3 (patch) (#175) (a8a4a44)
- **deps**: hold TypeScript 7 in Renovate (#174) (e5ceb31)
- **deps**: update dependency lgtm-hq/lgtm-ci to v0.54.0 (minor) (#150) (7e79ad8)
- **deps-dev**: update dependency lintro to 0.80.1 (minor) (#172) (a480b56)
- **deps-dev**: update dependency lintro to 0.79.4 (patch) (#171) (ad93634)
- **deps-dev**: update dependency lintro to 0.79.1 (minor) (#167) (dc64a5a)
- **deps**: lock file maintenance (#166) (e771f9b)
- **deps**: lock file maintenance (#165) (f72670a)
- **deps**: update dependency typescript to 7.0.2 (major) (#142) (3ee9191)
- **deps**: lock file maintenance (#164) (b9346be)
- **deps-dev**: update dependency lintro to 0.78.2 (patch) (#163) (233a23b)
- **deps-dev**: update dependency lintro to 0.78.1 (minor) (#162) (98e4a71)
- **deps**: pin dependencies (#154) (88ef9ab)
- **deps**: pin dependencies (#153) (9e8d8d6)
- **deps-dev**: update dependency lintro to 0.77.1 (minor) (#159) (5ec05fe)

## [0.8.0] - 2026-07-11

### Added

- **ci**: add merge_group trigger to PR title validation (#148) (ec64c41)

### Changed

- **ci**: adopt canonical emoji check names (#157) (e792512)
- **ci**: adopt lgtm-ci v0.52.3 (#152) (4c2cfd7)
- add frontend CI (astro check + vitest) (#145) (b64beab)
- **deps**: upgrade to Astro 7, React integration 6, Node adapter 11 (#143) (95574fd)
- **deps**: update digest (#141) (582039c)

### Fixed

- **ci**: pass complete egress allowlists to main-only workflows (#161) (b1a6bac)

## [0.7.0] - 2026-07-05

### Features

- **frontend**: scaffold Astro app with a podcasts home page (#138) (88f2d5e)

### Other Changes

- **ci**: add CodeQL code scanning (#137) (60b7b8b)

## [0.6.0] - 2026-07-05

### Features

- **db**: add Alembic migrations and a schema-drift guard (#135) (5a5a679)

## [0.5.0] - 2026-07-05

### Features

- **api**: add mentions linking media to episodes (#133) (8a7c4f9)

## [0.4.0] - 2026-07-05

### Features

- **api**: add media catalog model and read endpoints (#131) (8e02f82)

## [0.3.0] - 2026-07-05

### Features

- **api**: add episodes catalog model and read endpoints (#129) (6a94676)

## [0.2.0] - 2026-07-05

### Features

- **api**: add podcasts catalog model and read endpoints (#127) (21a5c94)

### Other Changes

- **ci**: add action-pinning validation and dependency review (#126) (936a283)
- **deps-dev**: update lintro to 0.64.5 (minor) (#120) (5b0ed52)

## [0.1.0] - 2026-07-05

### Features

- **backend**: add FastAPI application scaffold with health endpoint (#119) (9b81bbe)

### Bug Fixes

- **backend**: use assertpy in tests instead of a blanket bandit ignore (#121) (43117db)

### Other Changes

- **ci**: add release automation (version PR + auto-tag) (#122) (4adcfc3)
- **license**: relicense to AGPL-3.0 and adopt open-core NOTICE (#118) (771f624)
- **ci**: add scorecards and PR labeler (#117) (3ff3eb2)
- **ci**: add PR auto-assign, title validation, and contributor docs (#115) (db1e52f)
- add lintro quality workflow for required checks (#94) (ce3f5a4)
- add org-standard files (#92) (76f0acd)
- add CODEOWNERS for consistent review routing (#93) (abcaf36)
- standardize Renovate config with org-wide shared preset (#22) (d1cad43)
- Initial commit (caf12b7)

### Previously Unreleased

- CI: PR auto-assign and Conventional Commits PR-title validation workflows.

- `CONTRIBUTING.md` documenting the development, lint, and PR workflow.
