# Web (nginx) image: serves the static front-end and reverse-proxies the API.
# Build context is the repository root so the front-end can be copied in.
# Use the stable-alpine tag: it is rebuilt on the latest patched Alpine (far
# fewer CVEs than the stale version-pinned *-alpine tags) and tracks nginx
# stable. Rebuild on deploy to pick up base patches.
FROM nginx:stable-alpine

# Replace the default site with our /periscope config.
COPY deploy/nginx.conf /etc/nginx/conf.d/default.conf

# Static front-end assets.
COPY front-end/ /usr/share/nginx/html/
