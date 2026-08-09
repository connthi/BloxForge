#!/usr/bin/env bash
# Captures the mechanical facts of the session so the written report can be
# checked against reality. Keep this fast — it delays process exit.
set -uo pipefail

STAMP=$(date +"%Y-%m-%d-%H%M")
OUT="docs/sessions/${STAMP}-auto.md"
mkdir -p docs/sessions

{
  echo "# Auto-capture — ${STAMP}"
  echo
  echo "## Files changed"
  git diff --stat HEAD 2>/dev/null || echo "(no git diff available)"
  echo
  echo "## Commits this session"
  git log --oneline --since="8 hours ago" 2>/dev/null
  echo
  echo "## Uncommitted work"
  git status --short 2>/dev/null
  echo
  echo "## Line count by area"
  find src -name "*.luau" 2>/dev/null | xargs wc -l 2>/dev/null | tail -20
} > "$OUT"

echo "Auto-capture written to $OUT"
