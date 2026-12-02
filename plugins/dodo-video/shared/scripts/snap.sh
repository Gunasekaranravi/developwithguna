#!/usr/bin/env bash
# Snapshot a HyperFrames project at several times and build a contact sheet to look at.
# Usage: snap.sh <composition_dir> "<t1 t2 ...>" <out.jpg> [cols] [tile_w] [tile_h]
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
comp="${1:?composition dir}"; times="${2:?times}"; out="${3:?out.jpg}"
snaps="$(mktemp -d)"
cd "$comp"
for t in $times; do npx hyperframes snapshot --at "$t" --output "$snaps/t$t" >/dev/null 2>&1 || echo "snapshot failed at $t"; done
bash "$here/sheet.sh" "$snaps" "$times" "$out" "${4:-4}" "${5:-480}" "${6:-270}"
