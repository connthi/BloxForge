#!/usr/bin/env bash
# Cheap tripwires. Warns about the rules that matter most.
# Exits 2 when it finds something: Claude Code only shows a PostToolUse hook's
# stderr to Claude on exit 2. On exit 0 the warning is silently dropped.
set -uo pipefail
found=0
warn() { echo "WARNING: $1" >&2; found=1; }

if grep -rEq "(^|[^.:_a-zA-Z0-9])(wait|spawn|delay)\(" src --include='*.luau' 2>/dev/null; then
  warn "deprecated wait/spawn/delay found: use task.* instead"
fi

while IFS= read -r f; do
  head -1 "$f" | grep -q '^--!strict' || warn "$f is missing --!strict"
done < <(find src -name '*.luau' 2>/dev/null)

if grep -rn "DataStoreService" src --include='*.luau' 2>/dev/null | grep -qv "Services/DataService"; then
  warn "raw DataStoreService outside the data layer"
fi

[ "$found" -eq 0 ] || exit 2
exit 0
