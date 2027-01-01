#!/usr/bin/env bash
# Build the site and publish it to both hosts.
# Needs NETLIFY_TOKEN and GITHUB_TOKEN in the environment. Never commit tokens.
# Usage: NETLIFY_TOKEN=... GITHUB_TOKEN=... ./build/publish.sh "page: topic"
set -euo pipefail
MSG="${1:-publish}"
DIR="$(cd "$(dirname "$0")/.." && pwd)"   # repo root
WORK="$(mktemp -d)"
cd "$DIR/build"

python3 build.py                                    # -> build/site  (Netlify copy)
ACI_OUT="$WORK/site-gh" \
ACI_BASE="https://mrhym4386-code.github.io/adcostindex/" python3 build.py

echo "== netlify"
(cd site && zip -qr "$WORK/site.zip" .)
NETLIFY_OK=1
NL_OUT=$(curl -sS -X POST \
  -H "Authorization: Bearer $NETLIFY_TOKEN" \
  -H "Content-Type: application/zip" \
  --data-binary @"$WORK/site.zip" \
  "https://api.netlify.com/api/v1/sites/b3ee3d7b-4c3f-4d03-9bda-24016fb3e4a7/deploys")
printf '%s' "$NL_OUT" | python3 -c "
import json,sys
try:
    d=json.load(sys.stdin)
except Exception:
    print('netlify deploy FAILED: unreadable response'); sys.exit(1)
if d.get('error'):
    print('netlify deploy FAILED:', d['error']); sys.exit(1)
print('deploy', d.get('id'), d.get('state'))
" || NETLIFY_OK=0

echo "== github pages"
cd "$DIR"
find . -maxdepth 1 -type f ! -name '.gitignore' -delete
cp -a "$WORK/site-gh/." .
touch .nojekyll
git add -A
git commit -qm "$MSG" || echo "nothing to commit"
git push origin main

echo "== verify"
sleep 20
for u in https://adcostindex.netlify.app/ https://mrhym4386-code.github.io/adcostindex/; do
  echo "$(curl -s -o /dev/null -w '%{http_code}' "$u") $u"
done

if [ "$NETLIFY_OK" != "1" ]; then
  echo "WARNING: the Netlify deploy did not happen. The GitHub mirror was published; the primary host is stale." >&2
  exit 1
fi
