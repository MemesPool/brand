#!/usr/bin/env bash
# Fail if any Markdown, JSON, YAML, CSS, Python or shell file contains an em dash.
set -euo pipefail
cd "$(dirname "$0")/.."
if grep -rIl --include='*.md' --include='*.json' --include='*.yml' --include='*.css' --include='*.py' --include='*.sh' $'\xe2\x80\x94' . --exclude-dir=.git --exclude-dir=node_modules; then
  echo "em dash found in the files above" >&2
  exit 1
fi
echo "no em dashes"
