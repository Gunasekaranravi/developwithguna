#!/usr/bin/env bash
# Build index.html (scripts/build.py) and run `hyperframes check`, printing only errors.
# Usage: check.sh <composition_dir>
set -euo pipefail
cd "${1:?composition dir}"
python3 scripts/build.py
npx hyperframes check --json 2>/dev/null > .check.json || true
python3 - <<'P'
import json
d = json.load(open(".check.json"))
print("check ok =", d.get("ok"))
for k in ["lint", "runtime", "layout", "motion", "contrast", "craft", "audio"]:
    for f in (d.get(k) or {}).get("findings", []):
        if f.get("severity") == "error":
            print(f"  {k}: {f.get('code')} {f.get('selector')} @ {f.get('time')}s - {(f.get('message') or '')[:200]}")
P
