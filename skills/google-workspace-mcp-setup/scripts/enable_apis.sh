#!/usr/bin/env bash
# Enable Google Workspace standard + MCP APIs for Cursor Workspace MCP.
# Usage: enable_apis.sh [PROJECT_ID]
set -euo pipefail

PROJECT_ID="${1:-${CLOUDSDK_CORE_PROJECT:-$(gcloud config get-value project 2>/dev/null || true)}}"

if [[ -z "${PROJECT_ID}" || "${PROJECT_ID}" == "(unset)" ]]; then
  echo "Usage: $0 PROJECT_ID"
  echo "Or: gcloud config set project PROJECT_ID"
  exit 1
fi

if ! command -v gcloud >/dev/null 2>&1; then
  echo "gcloud not found. Install: brew install --cask google-cloud-sdk"
  exit 1
fi

echo "Project: ${PROJECT_ID}"
echo "Enabling standard Workspace APIs..."

gcloud services enable \
  gmail.googleapis.com \
  drive.googleapis.com \
  docs.googleapis.com \
  sheets.googleapis.com \
  slides.googleapis.com \
  calendar-json.googleapis.com \
  chat.googleapis.com \
  people.googleapis.com \
  --project="${PROJECT_ID}"

echo "Enabling Workspace MCP APIs..."

gcloud services enable \
  gmailmcp.googleapis.com \
  drivemcp.googleapis.com \
  calendarmcp.googleapis.com \
  docsmcp.googleapis.com \
  sheetsmcp.googleapis.com \
  slidesmcp.googleapis.com \
  chatmcp.googleapis.com \
  workspacemcp.googleapis.com \
  --project="${PROJECT_ID}"

echo ""
echo "Enabled (filtered):"
gcloud services list --enabled --project="${PROJECT_ID}" \
  --format='value(config.name)' \
  | grep -E 'gmail|drive|calendar|docs|sheets|people|chat|mcp|workspace' \
  | sort || true

echo ""
echo "Done. Next: Console OAuth client + write_oauth_env.sh (see skill google-workspace-mcp-setup)."
