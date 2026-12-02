#!/usr/bin/env python3
"""Build index.html from scripts/template.html.

- Fills the frame size, background, voice track and the SFX cue sheet.
- NOVOICE=1 python3 scripts/build.py  -> same video without the voice (for the SFX-only render).
Edit SFX below: (time_s, file_stem, volume, max_duration_s). Files live in assets/sfx/<stem>.<ext>.
Rule from the house style: hits / risers / booms only at the very start and the end card.
"""
import os, subprocess, glob
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CFG = {{CFG}}

VOICE_FILE = "assets/audio/voice.mp3"  # the user's voiceover, copied in by new_project.sh
DUR = CFG["dur"]                       # total length: voice length + ~1-1.5 s end card hold

SFX = [
    # (0.05, "hit", .35, 1.5),   # start only
    # (1.4, "pop", .3, .5),
    # (DUR - 1.2, "boom", .4, 1.2),  # end only
]

def sfx_path(stem):
    hits = sorted(glob.glob(os.path.join(ROOT, "assets/sfx", stem + ".*")))
    if not hits: raise SystemExit(f"missing SFX file assets/sfx/{stem}.*  (put your sound library in assets/sfx/)")
    return hits[0]

def dur(path):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)

tracks, audio = {}, []
for k, (t, stem, vol, mx) in enumerate(sorted(SFX)):
    p = sfx_path(stem); d = min(dur(p), mx, DUR - t - 0.01)
    tr = next(i for i in range(3, 60) if tracks.get(i, -1) <= t); tracks[tr] = t + d   # greedy track packing
    audio.append(f'<audio id="sx{k:03d}" class="clip" data-start="{t:.2f}" data-duration="{d:.3f}" data-track-index="{tr+10}" data-volume="{vol}" src="{os.path.relpath(p, ROOT)}"></audio>')

voice = ""
if not os.environ.get("NOVOICE") and os.path.exists(os.path.join(ROOT, VOICE_FILE)):
    vd = dur(os.path.join(ROOT, VOICE_FILE))
    voice = f'<audio id="voice" class="clip" data-start="0" data-duration="{min(vd, DUR):.3f}" data-track-index="2" data-volume="1" src="{VOICE_FILE}"></audio>'

tpl = open(os.path.join(HERE, "template.html")).read()
for a, b in {"{{AUDIO}}": "\n      ".join(audio), "{{VOICE}}": voice, "{{DUR}}": str(DUR)}.items():
    tpl = tpl.replace(a, b)
assert "{{" not in tpl, "unfilled {{placeholder}} left in template.html"
open(os.path.join(ROOT, "index.html"), "w").write(tpl)
print(f"wrote index.html  dur={DUR}s  sfx={len(SFX)}  voice={'yes' if voice else 'no'}")
