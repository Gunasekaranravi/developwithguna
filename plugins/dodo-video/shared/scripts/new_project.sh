#!/usr/bin/env bash
# Start a new video project from the house template.
# Usage: new_project.sh <out_dir> <format> [voice.mp3] [sfx_dir]
#   format: explainer  1280x1000 white dot grid, content in the middle 1080x800   (Dodo explainers)
#           square     1080x1080 white dot grid                                    (feed posts)
#           landscape  1920x1080 mist grid with soft accent glows                   (founder / X videos)
#           vertical   1080x1920 white                                               (reels)
#           dark       1920x1080 near-black                                          (outro cards)
#   voice.mp3: copied to assets/audio/voice.mp3 and sets the length (+1.4 s end hold)
#   sfx_dir:   your sound-effect library, copied to assets/sfx/
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"; kit="$(dirname "$here")"
out="${1:?out dir}"; fmt="${2:?format}"; voice="${3:-}"; sfx="${4:-}"
comp="$out/composition"; mkdir -p "$comp/scripts" "$comp/assets/fonts" "$comp/assets/img" "$comp/assets/audio" "$comp/assets/sfx" "$out/research"
cp "$kit"/fonts/*.woff2 "$comp/assets/fonts/"
cp "$kit"/img/* "$comp/assets/img/" 2>/dev/null || true
[ -n "$sfx" ] && cp "$sfx"/* "$comp/assets/sfx/" 2>/dev/null || true
dur=8
if [ -n "$voice" ]; then cp "$voice" "$comp/assets/audio/voice.mp3"; cp "$voice" "$out/research/voice.mp3"
  dur=$(python3 -c "import subprocess;d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','$voice'],capture_output=True,text=True).stdout);print(round(d+1.4,1))"); fi
python3 - "$kit" "$comp" "$fmt" "$dur" <<'P'
import sys, json, os
kit, comp, fmt, dur = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
dots = '#bg { position: absolute; inset: 0; background-color: #FFFFFF; background-image: radial-gradient(circle, #D5D9DF 1.3px, transparent 1.8px); background-size: 20px 20px; background-position: 10px 10px; }'
mist = ('#bg { position: absolute; inset: 0; background-color: var(--mist); background-image: radial-gradient(circle at 12% 8%, rgba(198,254,30,0.22), transparent 34%), '
        'radial-gradient(circle at 90% 92%, rgba(18,100,255,0.12), transparent 38%), linear-gradient(rgba(13,13,13,0.045) 1px, transparent 1px), '
        'linear-gradient(90deg, rgba(13,13,13,0.045) 1px, transparent 1px); background-size: 100% 100%, 100% 100%, 48px 48px, 48px 48px; }')
F = {
  "explainer": (1280, 1000, dots, "left: 100px; top: 100px; width: 1080px; height: 800px;", "dodo-logo-dark.svg"),
  "square":    (1080, 1080, dots, "left: 60px; top: 60px; width: 960px; height: 960px;", "dodo-logo-dark.svg"),
  "landscape": (1920, 1080, mist, "inset: 0;", "dodo-logo-dark.svg"),
  "vertical":  (1080, 1920, '#bg { position: absolute; inset: 0; background: #FFFFFF; }', "inset: 0;", "dodo-logo-dark.svg"),
  "dark":      (1920, 1080, '#bg { position: absolute; inset: 0; background: #0D0D0D; } html, body { background: #0D0D0D; }', "inset: 0;", "dodo-logo-light.svg"),
}
if fmt not in F: sys.exit(f"format must be one of {list(F)}")
w, h, bg, stage, logo = F[fmt]
t = open(os.path.join(kit, "templates/template.html")).read()
for a, b in {"{{W}}": str(w), "{{H}}": str(h), "{{BG_CSS}}": bg, "{{STAGE_CSS}}": stage, "{{LOGO}}": logo}.items(): t = t.replace(a, b)
open(os.path.join(comp, "scripts/template.html"), "w").write(t)
b = open(os.path.join(kit, "templates/build.py")).read().replace("{{CFG}}", json.dumps({"dur": dur, "w": w, "h": h, "format": fmt}))
open(os.path.join(comp, "scripts/build.py"), "w").write(b)
print(f"new {fmt} project {w}x{h}, {dur}s -> {comp}")
P
cd "$comp" && npx hyperframes init . --non-interactive --skip-skills >/dev/null 2>&1 || true
[ -f "$comp/index.html" ] && mv "$comp/index.html" "$comp/.init-index.html.bak" 2>/dev/null || true
python3 "$comp/scripts/build.py"
