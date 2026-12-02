#!/usr/bin/env bash
# Replace frame 0 of a video with a poster image so every player shows it as the thumbnail.
# Duration, frame count and audio stay the same.
# Usage: bake_poster.sh <video.mp4> <poster.jpg> [output.mp4]   (no output = in place)
set -euo pipefail
video="${1:?video}"; poster="${2:?poster}"; out="${3:-$video}"
IFS=',' read -r W H < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$video")
tmp="$(dirname "$out")/.bake-$$.mp4"
has_audio=$(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$video" | head -1)
audio_args=(-an); [ -n "$has_audio" ] && audio_args=(-map 0:a -c:a copy)
ffmpeg -v error -y -i "$video" -loop 1 -i "$poster" \
  -filter_complex "[1:v]scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1,format=yuv420p[p];[0:v][p]overlay=0:0:enable='eq(n,0)':shortest=1,format=yuv420p[v]" \
  -map "[v]" "${audio_args[@]}" -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -movflags +faststart "$tmp"
mv "$tmp" "$out"
echo "poster baked into frame 0 -> $out ($(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")s)"
