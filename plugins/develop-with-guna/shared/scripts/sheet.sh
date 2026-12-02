#!/usr/bin/env bash
# Tile snapshot frames into one contact sheet.
# Usage: sheet.sh <snap_dir> "<t1 t2 ...>" <out.jpg> [cols=4] [tile_w=480] [tile_h=270]
# <snap_dir>/t<time>/frame-00-*.png is what `hyperframes snapshot --output <snap_dir>/t<time>` writes.
set -euo pipefail
dir="${1:?snap dir}"; times="${2:?times}"; out="${3:?out}"; cols="${4:-4}"; tw="${5:-480}"; th="${6:-270}"
a=(); f=""; L=""; lay=""; i=0
for t in $times; do
  a+=(-i "$(ls "$dir/t$t"/frame-00-*.png | head -1)")
  f="$f[$i:v]scale=${tw}:${th}[v$i];"; L="$L[v$i]"
  lay="$lay$(( (i % cols) * tw ))_$(( (i / cols) * th ))|"; i=$((i+1))
done
if [ "$i" -eq 1 ]; then ffmpeg -v error -y "${a[@]}" -vf "scale=${tw}:${th}" "$out"
else ffmpeg -v error -y "${a[@]}" -filter_complex "${f}${L}xstack=inputs=$i:layout=${lay%|}:fill=white" "$out"; fi
echo "sheet -> $out"
