#!/usr/bin/env bash
# Merge Google OAuth client credentials into my-pa/.env (gitignored).
# Usage:
#   write_oauth_env.sh --client-id ID --client-secret SECRET
#   write_oauth_env.sh --from-json /path/to/client_secret_*.json
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# Data home is my-pa (not the plugin). Override with MY_PA_HOME.
REPO_ROOT="${MY_PA_HOME:-/Users/ori/my-pa}"
ENV_FILE="${REPO_ROOT}/.env"

CLIENT_ID=""
CLIENT_SECRET=""
FROM_JSON=""

usage() {
  echo "Usage:"
  echo "  $0 --client-id ID --client-secret SECRET"
  echo "  $0 --from-json /path/to/client_secret_*.json"
  exit 1
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --client-id) CLIENT_ID="${2:-}"; shift 2 ;;
    --client-secret) CLIENT_SECRET="${2:-}"; shift 2 ;;
    --from-json) FROM_JSON="${2:-}"; shift 2 ;;
    -h|--help) usage ;;
    *) echo "Unknown arg: $1"; usage ;;
  esac
done

if [[ -n "${FROM_JSON}" ]]; then
  if [[ ! -f "${FROM_JSON}" ]]; then
    echo "File not found: ${FROM_JSON}"
    exit 1
  fi
  if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 required to parse JSON"
    exit 1
  fi
  CLIENT_ID="$(python3 -c '
import json, sys
data = json.load(open(sys.argv[1]))
block = data.get("installed") or data.get("web") or data
print(block.get("client_id") or "")
' "${FROM_JSON}")"
  CLIENT_SECRET="$(python3 -c '
import json, sys
data = json.load(open(sys.argv[1]))
block = data.get("installed") or data.get("web") or data
print(block.get("client_secret") or "")
' "${FROM_JSON}")"
fi

if [[ -z "${CLIENT_ID}" || -z "${CLIENT_SECRET}" ]]; then
  echo "Need --client-id and --client-secret, or --from-json with both fields."
  usage
fi

touch "${ENV_FILE}"
chmod 600 "${ENV_FILE}" 2>/dev/null || true

python3 - "${ENV_FILE}" "${CLIENT_ID}" "${CLIENT_SECRET}" <<'PY'
import sys
from pathlib import Path

path = Path(sys.argv[1])
cid, csec = sys.argv[2], sys.argv[3]
text = path.read_text() if path.exists() else ""
lines = text.splitlines()
keys = {
    "GOOGLE_OAUTH_CLIENT_ID": cid,
    "GOOGLE_OAUTH_CLIENT_SECRET": csec,
}
seen = set()
out = []
for line in lines:
    if not line.strip() or line.lstrip().startswith("#") or "=" not in line:
        out.append(line)
        continue
    k, _, _ = line.partition("=")
    if k in keys:
        out.append(f"{k}={keys[k]}")
        seen.add(k)
    else:
        out.append(line)
for k, v in keys.items():
    if k not in seen:
        out.append(f"{k}={v}")
path.write_text("\n".join(out) + "\n")
print(f"Updated {path} (GOOGLE_OAUTH_CLIENT_ID / SECRET)")
PY

echo "Do not commit .env. Reload Cursor, then Connect MCP servers in Tools & MCP."
