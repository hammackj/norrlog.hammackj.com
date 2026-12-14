#!/bin/bash
# Deploy norrlog.hammackj.com: rsync the static files to the droplet.
#
# Configuration: copy deploy/deploy.env.example to deploy/deploy.env.
#
# Usage:
#   deploy/deploy.sh            Deploy
#   deploy/deploy.sh --dry-run  Show what would change

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

[ -f deploy/deploy.env ] && source deploy/deploy.env
: "${DEPLOY_HOST:?set DEPLOY_HOST in deploy/deploy.env}"
: "${DEPLOY_DIR:=/srv/norrlog.hammackj.com}"

dry=""
[ "${1:-}" = "--dry-run" ] && dry="--dry-run"

# Only what the site serves: never deploy/, .git or anything else here.
stage="$(mktemp -d)"
trap 'rm -rf "$stage"' EXIT
cp index.html robots.txt "$stage/"
cp -r images "$stage/"

ssh "$DEPLOY_HOST" "mkdir -p '$DEPLOY_DIR'"
rsync -avz --delete --chmod=D755,F644 $dry "$stage/" "$DEPLOY_HOST:$DEPLOY_DIR/"
rsync -avz $dry deploy/Caddyfile.snippet "$DEPLOY_HOST:$DEPLOY_DIR.Caddyfile.snippet"

echo "==> Deployed to $DEPLOY_HOST:$DEPLOY_DIR"
