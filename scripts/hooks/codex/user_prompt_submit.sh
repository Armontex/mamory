#!/usr/bin/env bash
set -euo pipefail

RUNTIME_ROOT="${XDG_RUNTIME_DIR:-/tmp/runtime-$(id -u)}"
API_URL_FILE="${RUNTIME_ROOT}/mamory/api-url"

if [[ ! -s "${API_URL_FILE}" ]]; then
  echo "MAMORY API URL is not published: ${API_URL_FILE}" >&2
  exit 1
fi

HOOK_URL="$(<"${API_URL_FILE}")/api/hooks/codex/user-prompt-submit"

exec curl \
  --fail-with-body \
  --silent \
  --show-error \
  --connect-timeout 1 \
  --max-time 3 \
  --request POST \
  --header "Content-Type: application/json" \
  --data-binary @- \
  "${HOOK_URL}"
