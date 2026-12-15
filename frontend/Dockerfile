# syntax=docker/dockerfile:1.29@sha256:572cebbc2b15e6f84c077742952674889cb63cd5e9b80abdffcbe587b6f19183

# =============================================================================
# Podex frontend — production image
# -----------------------------------------------------------------------------
# Multi-stage build:
#   Stage 1 (bun): install locked deps and produce the Astro Node standalone
#                  bundle (`dist/server/entry.mjs`).
#   Stage 2 (node): slim runtime that serves the built bundle as the built-in
#                   `node` user.
#
# `PUBLIC_API_URL` is baked in at build time (Astro/Vite `PUBLIC_*` vars are
# statically inlined into the client bundle during `astro build`). Compose /
# k8s override at build time via `--build-arg PUBLIC_API_URL=...`; the runtime
# fallback below is only for `docker run` sanity.
# =============================================================================

# -----------------------------------------------------------------------------
# Stage 1: builder — bun install + astro build
# -----------------------------------------------------------------------------
FROM oven/bun:1.4.5@sha256:3aa040e5445efa09d75bb428a64ba50db13e2b3ac9b6b0c7f145615f62b2ee18 AS builder

WORKDIR /app

# Install dependencies first for cache reuse. Renovate keeps bun.lock in sync
# with package.json; --frozen-lockfile fails the build if they diverge.
COPY package.json bun.lock ./
COPY patches ./patches
RUN --mount=type=cache,target=/root/.bun/install/cache,sharing=locked \
    bun install --frozen-lockfile

# Baked-in public API URL. Overridden per-environment at build time. The
# default targets a same-host backend so `docker run` still starts cleanly
# for smoke tests.
ARG PUBLIC_API_URL="http://localhost:8000/api/v2"
ENV PUBLIC_API_URL=${PUBLIC_API_URL} \
    ASTRO_TELEMETRY_DISABLED=1 \
    NODE_ENV=production

COPY . .

# `bun run build` == `astro check && astro build`, which emits the node
# standalone server bundle at dist/server/entry.mjs.
RUN bun run build

# -----------------------------------------------------------------------------
# Stage 2: runtime — slim Node LTS, non-root
# -----------------------------------------------------------------------------
FROM node:26.15.0-trixie-slim@sha256:d1bc497dd8ceb2b022365a924f667bca16d1cfe64079911ede70f426a8346818 AS runtime

WORKDIR /app

ENV HOST=0.0.0.0 \
    PORT=4321 \
    NODE_ENV=production

# Require trixie-security fixes for PCRE2 (CVE-2026-103111), OpenSSL
# (CVE-2026-84782), glibc (CVE-2026-136270) and zstd (CVE-2026-124851).
# Allow newer security revisions while enforcing these minimum version
# floors. The runtime CMD is `node ./dist/server/entry.mjs` and never
# calls npm/npx/corepack, so drop those bundles and their HIGH CVEs.
COPY scripts/upgrade-min-debs.sh /tmp/upgrade-min-debs.sh
RUN /tmp/upgrade-min-debs.sh \
        libc-bin=2.41-12+deb13u6 \
        libc6=2.41-12+deb13u6 \
        libzstd1=1.5.7+dfsg-1+deb13u1 \
        libpcre2-8-0=10.46-1~deb13u3 \
        libssl3t64=3.5.7-1~deb13u3 \
    && rm -f /tmp/upgrade-min-debs.sh \
    && rm -rf \
        /usr/local/lib/node_modules/npm \
        /usr/local/lib/node_modules/corepack \
        /usr/local/bin/npm \
        /usr/local/bin/npx \
        /usr/local/bin/corepack

# `node:*-slim` ships the `node` user/group with UID/GID 1000:1000.
# Copy the built bundle and node_modules the adapter needs at runtime.
COPY --from=builder --chown=node:node /app/dist ./dist
COPY --from=builder --chown=node:node /app/node_modules ./node_modules
COPY --from=builder --chown=node:node /app/package.json ./package.json

USER 1000:1000

EXPOSE 4321

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD ["node", "-e", "fetch('http://127.0.0.1:' + process.env.PORT + '/health', {signal: AbortSignal.timeout(2000)}).then(r => {if (r.status !== 200) process.exit(1)}).catch(() => process.exit(1))"]

CMD ["node", "./dist/server/entry.mjs"]
