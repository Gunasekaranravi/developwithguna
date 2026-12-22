#!/usr/bin/env python3
"""Reel cover (1080x1920) in the locked @develop.with.guna style.

    python3 make_cover.py --face face.png --clip clip.png --lines "HE BUILT|A GAME BY" --accent talking \
        --emoji 🎮 --chip "xQc × AI" --label "NO CODE. JUST TALKING." --pill "Live on stream" --out cover.png

--face  a frame of the speaker from the raw video (vertical; the page colour is sampled from its wall)
--clip  a frame for the tilted card (the most surprising moment of the b-roll); optional
Also writes <out>-grid.png: the middle 3:4 that Instagram shows on the profile grid. Check that the
headline, the clip and the face all sit inside it, and nudge --face-top / --card-top if not.
"""
import argparse, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("--face", required=True); ap.add_argument("--clip")
ap.add_argument("--lines", required=True, help='black ALL-CAPS lines, split with "|"')
ap.add_argument("--accent", required=True, help="last word, in red serif italic")
ap.add_argument("--emoji", default=""); ap.add_argument("--chip", default=""); ap.add_argument("--label", default="")
ap.add_argument("--pill", default=""); ap.add_argument("--out", required=True)
ap.add_argument("--face-top", type=int, default=745); ap.add_argument("--card-top", type=int, default=690)
ap.add_argument("--face-crop-top", type=int, default=150, help="rows cut off the top of the face frame (720 px wide scale)")
a = ap.parse_args()

W, H = 1080, 1920; INK = (14, 14, 18); RED = (255, 0, 0); NAVY = (19, 35, 74); L = 70
SANS = lambda s, w="Black": ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
SER = lambda s: ImageFont.truetype(os.path.join(HERE, "..", "assets", "InstrumentSerif-Italic.ttf"), s)
MONO = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-Medium.ttf", s)
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

face = Image.open(a.face).convert("RGB"); face = face.resize((720, int(face.height * 720 / face.width)))
wall = face.crop((10, 150, 90, 260)).resize((1, 1)).getpixel((0, 0))
face = face.crop((0, a.face_crop_top, 720, face.height)); fw = 900; fh = int(face.height * fw / 720); face = face.resize((fw, fh))
yy = np.clip(np.arange(fh) / 120, 0, 1)[:, None]
xx = np.minimum(np.clip(np.arange(fw) / 160, 0, 1), np.clip((fw - 1 - np.arange(fw)) / 160, 0, 1))[None, :]
im = Image.new("RGBA", (W, H), (*wall, 255))
im.paste(face, ((W - fw) // 2, a.face_top), Image.fromarray((255 * np.minimum(yy, xx)).astype("uint8")))
d = ImageDraw.Draw(im)

def track(x, y, s, f, fill, sp):
    for ch in s: d.text((x, y), ch, font=f, fill=fill, anchor="ls"); x += f.getlength(ch) + sp
    return x

if a.chip:
    cw = int(MONO(22).getlength(a.chip)) + 44
    d.rounded_rectangle([L, 250, L + cw, 292], radius=21, fill=NAVY)
    d.text((L + cw / 2, 271), a.chip, font=MONO(22), fill=(255, 255, 255), anchor="mm")
    lx = L + cw + 20
else: lx = L
if a.label: track(lx, 281, a.label.upper(), MONO(24), NAVY, 3)

lines = a.lines.split("|"); size = 118
while max(sum(SANS(size).getlength(c) - 5.5 for c in ln) for ln in lines) > W - 2 * L: size -= 4
y = 420
for ln in lines: track(L, y, ln, SANS(size), INK, -size * 0.047); y += int(size * 1.02)
sz = int(size * 1.6)
while SER(sz).getlength(a.accent) > W - 2 * L - 130: sz -= 6
y += int(sz * 0.18)
d.text((L - 4, y), a.accent, font=SER(sz), fill=RED, anchor="ls")
if a.emoji and os.path.exists(EMOJI):
    d.text((L + SER(sz).getlength(a.accent) + 10, y), a.emoji, font=ImageFont.truetype(EMOJI, 109), embedded_color=True, anchor="ls")

if a.clip:
    cw, chh = 540, 304
    clip = Image.open(a.clip).convert("RGB"); clip = clip.resize((cw, int(clip.height * cw / clip.width))).crop((0, 0, cw, chh))
    card = Image.new("RGBA", (cw + 20, chh + 20), (255, 255, 255, 255))
    m = Image.new("L", (cw, chh), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, cw - 1, chh - 1], radius=20, fill=255); card.paste(clip, (10, 10), m)
    cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle([0, 0, card.width - 1, card.height - 1], radius=28, fill=255); card.putalpha(cm)
    card = card.rotate(-4, expand=True, resample=Image.BICUBIC)
    cx, cy = (W - card.width) // 2, a.card_top
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.paste((20, 20, 40, 70), (cx, cy + 18), card.split()[3])
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(20))); im.alpha_composite(card, (cx, cy))
    d = ImageDraw.Draw(im)
    if a.pill:
        pw = int(SANS(32, "ExtraBold").getlength(a.pill)) + 64; px, py = cx - 20, cy + card.height - 120
        d.rounded_rectangle([px, py, px + pw, py + 70], radius=35, fill=RED)
        d.text((px + pw / 2, py + 35), a.pill, font=SANS(32, "ExtraBold"), fill=(255, 255, 255), anchor="mm")

out = im.convert("RGB"); out.save(a.out)
out.crop((0, 240, W, 240 + 1440)).resize((540, 720)).save(os.path.splitext(a.out)[0] + "-grid.png")
print("ok", a.out)
