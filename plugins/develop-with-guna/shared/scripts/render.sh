#!/usr/bin/env bash
# Render the deliverables for a composition built with scripts/build.py:
#   <out>/brag.mp4            voice + SFX, loudness-normalised
#   <out>/brag-sfx-only.mp4   same picture, SFX only (NOVOICE=1 build)
#   <out>/brag.jpg            poster frame, baked into frame 0 of both videos
# Usage: render.sh <composition_dir> <poster_time_s> [lufs=-15] [name=brag]
#   lufs: -15 for explainers/landscape, -14 for reels and social.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
comp="$(cd "${1:?composition dir}" && pwd)"; pt="${2:?poster time}"; lufs="${3:--15}"; name="${4:-brag}"
out="$(dirname "$comp")"
cd "$comp"
python3 scripts/build.py && npx hyperframes render --output "$out/.raw-v.mp4" > "$out/render.log" 2>&1
NOVOICE=1 python3 scripts/build.py && npx hyperframes render --output "$out/.raw-s.mp4" >> "$out/render.log" 2>&1
python3 scripts/build.py >/dev/null
cd "$out"
ffmpeg -v error -y -i .raw-v.mp4 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -af "loudnorm=I=${lufs}:TP=-1.5:LRA=11" -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$name.mp4"
ffmpeg -v error -y -i .raw-s.mp4 -c:v libx264 -crf 18 -preset medium -pix_fmt yuv420p -af "volume=3dB,alimiter=limit=0.89:level=false" -c:a aac -b:a 256k -ar 48000 -movflags +faststart "$name-sfx-only.mp4"
rm -f .raw-v.mp4 .raw-s.mp4
ffmpeg -v error -y -ss "$pt" -i "$name.mp4" -frames:v 1 -q:v 2 "$name.jpg"
bash "$here/bake_poster.sh" "$name.mp4" "$name.jpg"
bash "$here/bake_poster.sh" "$name-sfx-only.mp4" "$name.jpg"
for f in "$name.mp4" "$name-sfx-only.mp4"; do ffprobe -v error -show_entries format=duration:stream=width,height -of compact "$f" | tr '\n' ' '; echo; done
