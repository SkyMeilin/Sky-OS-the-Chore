# Image for the SkyOS project checks (Python tests + project structure check).
# Combines Node.js 22 (matches .github/workflows/code-check.yml) with Python 3.12.
#
# IMPORTANT: keep both stages on Debian (glibc). Switching the base to Alpine
# breaks the build: the official node binary is linked against glibc/libstdc++
# and fails on musl with "Error relocating /usr/local/bin/node: symbol not found".
FROM node:22 AS node

# No extra package install here: python:3.12 (Debian) already ships bash and
# ca-certificates, and running apt-get would need network access during build.
FROM python:3.12

COPY --from=node /usr/local/bin/node /usr/local/bin/node
COPY --from=node /usr/local/lib/node_modules /usr/local/lib/node_modules
RUN ln -sf /usr/local/lib/node_modules/npm/bin/npm-cli.js /usr/local/bin/npm \
    && ln -sf /usr/local/lib/node_modules/npm/bin/npx-cli.js /usr/local/bin/npx \
    && node --version && npm --version && python3 --version

WORKDIR /skyos
COPY . .
RUN python3 -m pip install --no-cache-dir .

# Default: run the same checks as the CI workflow.
CMD ["bash", "-c", "python3 -m unittest discover -s tests && python3 -m unittest discover -s tools/python/tests && node tools/node/check-project.mjs"]
