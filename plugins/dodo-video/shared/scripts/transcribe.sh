#!/usr/bin/env bash
# Word-level transcript of a voiceover, printed as word@start so scenes can be timed to words.
# Writes transcript.json next to the audio (HyperFrames' Parakeet engine, runs locally).
# Usage: transcribe.sh <audio.mp3> [boost_db=0]
#   Use a boost (e.g. 12) for quiet Tanglish takes; Parakeet hears English keywords best.
set -euo pipefail
audio="$(cd "$(dirname "${1:?audio}")" && pwd)/$(basename "$1")"; boost="${2:-0}"
dir="$(dirname "$audio")"; cd "$dir"
src="$audio"
if [ "$boost" != "0" ]; then ffmpeg -v error -y -i "$audio" -af "volume=${boost}dB" -ar 16000 -ac 1 .boost.wav; src=.boost.wav; fi
echo "duration: $(ffprobe -v error -show_entries format=duration -of csv=p=0 "$audio")s"
npx hyperframes transcribe "$src" --engine parakeet --json > .transcribe.log 2>&1
python3 - <<'P'
import json
d = json.load(open("transcript.json")); w = d if isinstance(d, list) else d.get("words", [])
print(" ".join(f"{x['text']}@{x['start']:.2f}" for x in w))
P
