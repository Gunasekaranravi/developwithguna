"""guna_style: the locked @develop.with.guna top-half look, for drawing animated 1080x768 cards with PIL.
Off-white page, Inter Black headlines with ONE red (#FF0000) Instrument Serif italic word, JetBrains Mono
spaced labels with navy number badges, white rounded cards with soft shadows.

    import sys; sys.path.insert(0, "<skill>/scripts"); from guna_style import *
    def scene(im, d, t): intro(im, d, t, "Scalability", [("Can it ", "sans"), ("scale", "serif"), ("?", "sans")], num="01")
    write("g1.mp4", 3.0, scene)          # -> OUT/g1.mp4 (set OUT first)
    broll("b1.mp4", "inputs/clip.mp4", 8.4, 3.4, label="Building a game with AI", credit="Clip: xQc")
"""
import os, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 768, 30
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.abspath("inputs")          # where write()/broll() put files; reassign guna_style.OUT to change
TMP = os.path.abspath("comp")
BG, INK, NAVY, MAR, MUTE, LINE, CARD = (248, 248, 248), (14, 14, 18), (19, 35, 74), (255, 0, 0), (138, 143, 152), (228, 228, 230), (255, 255, 255)

def SANS(w, s): return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", s)
def SERIF(s): return ImageFont.truetype(os.path.join(HERE, "..", "assets", "InstrumentSerif-Italic.ttf"), s)
def MONO(s, w="Medium"): return ImageFont.truetype(f"/usr/share/fonts/truetype/jetbrains-mono/JetBrainsMono-{w}.ttf", s)

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def back(x):
    x = min(max(x, 0), 1); c = 1.6; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def A(c, a): return (*c[:3], int(255 * max(0, min(1, a))))

def write(name, dur, draw, base=None):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", os.path.join(_out(), name)], stdin=subprocess.PIPE)
    base = base or Image.new("RGB", (W, H), BG)
    for i in range(int(dur * FPS) + 1):
        im = base.copy().convert("RGBA"); draw(im, ImageDraw.Draw(im), i / FPS)
        p.stdin.write(im.convert("RGB").tobytes())
    p.stdin.close(); p.wait()

def track(d, x, y, s, font, fill, sp):
    """draw with letter-spacing sp (px, may be negative); returns end x"""
    for ch in s:
        d.text((x, y), ch, font=font, fill=fill, anchor="ls"); x += font.getlength(ch) + sp
    return x
def tw(s, font, sp): return sum(font.getlength(c) + sp for c in s) - sp

def headline(d, x, y, parts, size, a=1.0, center=False):
    """parts: list of (text, 'sans'|'serif'); baseline at y. Inter Black tight + serif italic maroon."""
    fs, fr = SANS("Black", size), SERIF(int(size * 1.12))
    widths = [tw(t, fs, -size * 0.045) if k == "sans" else fr.getlength(t) for t, k in parts]
    if center: x = (W - sum(widths)) / 2
    for (t, k), wdt in zip(parts, widths):
        if k == "sans": track(d, x, y, t, fs, A(INK, a), -size * 0.045)
        else: d.text((x, y), t, font=fr, fill=A(MAR, a), anchor="ls")
        x += wdt

def label(im, d, x, y, text, num=None, a=1.0, col=NAVY):
    f = MONO(24)
    if num:
        bw = 58; d.rounded_rectangle([x, y - 18, x + bw, y + 18], radius=18, fill=A(NAVY, a))
        d.text((x + bw / 2, y), num, font=MONO(22, "Bold"), fill=A(CARD, a), anchor="mm"); x += bw + 16
    track(d, x, y + 9, text.upper(), f, A(col, a), 3)

def card(im, box, r=26, a=1.0, fill=CARD, border=LINE, shadow=True):
    x0, y0, x1, y1 = [int(v) for v in box]
    if shadow and a > 0:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)
        sd.rounded_rectangle([x0, y0 + 14, x1, y1 + 14], radius=r, fill=(20, 20, 40, int(38 * a)))
        im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x1, y1], radius=r, fill=A(fill, a), outline=A(border, a), width=2)
    return d

def pillc(d, cx, cy, w, h, text, font, fill, fg, k=1.0):
    if k <= 0: return
    w2, h2 = w * k, h * k
    d.rounded_rectangle([cx - w2 / 2, cy - h2 / 2, cx + w2 / 2, cy + h2 / 2], radius=h2 / 2, fill=fill)
    d.text((cx, cy), text, font=font.font_variant(size=max(8, int(font.size * k))), fill=fg, anchor="mm")

def check(d, cx, cy, s, col):
    d.line([(cx - s * 0.45, cy), (cx - s * 0.12, cy + s * 0.33), (cx + s * 0.5, cy - s * 0.35)], fill=col, width=max(3, int(s * 0.2)), joint="curve")

L = 70  # left margin, like the reference



def _out():
    import guna_style; os.makedirs(guna_style.OUT, exist_ok=True); return guna_style.OUT

def intro(im, d, t, lab, parts, num=None, y=200, size=78):
    """mono label (+ number badge) and a headline sliding up in the first 0.35 s"""
    k = ease(t / 0.35)
    label(im, d, L, 80, lab, num, a=k)
    headline(d, L, y + 24 * (1 - k), parts, size, a=k)

def broll(name, clip, start, dur, label_text=None, credit=None, label=None):
    """a clip inside a white rounded card on the off-white page (muted), 1080x768"""
    label_text = label_text or label
    import guna_style; os.makedirs(guna_style.TMP, exist_ok=True)
    page = Image.new("RGBA", (W, H), (*BG, 255))
    cw, ch, cx0, cy0 = 960, 540, 60, 128 if label_text else 100
    card(page, (cx0 - 8, cy0 - 8, cx0 + cw + 8, cy0 + ch + 8), r=30)
    if label_text: globals()["label"](page, ImageDraw.Draw(page), cx0, 70, label_text)
    if credit:
        c = credit.upper(); track(ImageDraw.Draw(page), W - 60 - tw(c, MONO(20), 2), cy0 + ch + 48, c, MONO(20), MUTE, 2)
    pg, mk = os.path.join(guna_style.TMP, "_page.png"), os.path.join(guna_style.TMP, "_mask.png")
    page.convert("RGB").save(pg)
    mask = Image.new("L", (cw, ch), 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, cw - 1, ch - 1], radius=24, fill=255); mask.save(mk)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", pg, "-ss", str(start), "-t", str(dur), "-i", clip, "-loop", "1", "-i", mk,
                    "-filter_complex", f"[1:v]fps=30,scale={cw}:{ch}:force_original_aspect_ratio=increase,crop={cw}:{ch},format=rgba[v];[2:v]format=gray[m];[v][m]alphamerge[vm];[0:v][vm]overlay={cx0}:{cy0}:shortest=1,format=yuv420p",
                    "-t", str(dur), "-an", "-c:v", "libx264", "-crf", "16", os.path.join(_out(), name)], check=True)
