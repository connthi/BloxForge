#!/usr/bin/env bash
# Cheap tripwires. Warns loudly about the rules that matter most.
set -uo pipefail

if grep -rEn "(^|[^.a-zA-Z])(wait|spawn|delay)\(" src --include=*.luau -q 2>/dev/null; then
  echo "WARNING: deprecated wait/spawn/delay found — use task.* instead" >&2
fi

for f in $(find src -name "*.luau" 2>/dev/null); do
  head -1 "$f" | grep -q '^--!strict' || echo "WARNING: $f missing --!strict" >&2
done

if grep -rn "DataStoreService" src --include=*.luau 2>/dev/null | grep -v "Services/DataService" -q; then
  echo "WARNING: raw DataStoreService outside the data layer" >&2
fi

exit 0
