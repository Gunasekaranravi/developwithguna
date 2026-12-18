#!/usr/bin/env python3
"""Top-half graphics for the TAT-8 teaser (1080x768, 30 fps). Real facts only:
TAT-8 landed at Tuckerton NJ (USA), Widemouth Bay (UK) and Penmarc'h (France);
live 14 Dec 1988, retired 2002; being recovered by MV Maasvliet (Subsea Environmental Services).
    python3 make_graphics.py   -> inputs/map.mp4, inputs/years.mp4, inputs/tease.mp4
"""
import os, subprocess, numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.basemap import Basemap
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 768, 30
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "inputs")
FD = "/usr/share/fonts/opentype/inter/"
def F(w, s): return ImageFont.truetype(FD + f"Inter-{w}.otf", s)
CY, YL, NAVY = (0, 229, 255), (245, 255, 74), (7, 16, 36)

def write(name, frames):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", os.path.join(OUT, name)], stdin=subprocess.PIPE)
    for f in frames: p.stdin.write(f.convert("RGB").tobytes())
    p.stdin.close(); p.wait()

def ease(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3

def ctext(d, y, txt, font, fill, x=W // 2):
    b = d.textbbox((0, 0), txt, font=font); d.text((x - (b[2] - b[0]) / 2 - b[0], y), txt, font=font, fill=fill)

# ---------- 1. map: the cable draws across the Atlantic (0 - 3.68 s) ----------
fig = plt.figure(figsize=(W / 100, H / 100), dpi=100)
ax = fig.add_axes([0, 0, 1, 1])
m = Basemap(projection="merc", llcrnrlon=-84, llcrnrlat=24, urcrnrlon=14, urcrnrlat=63.5, resolution="l", ax=ax, fix_aspect=False)
m.drawmapboundary(fill_color="#071024", linewidth=0)
m.fillcontinents(color="#1b2a44", lake_color="#071024")
m.drawcoastlines(color="#2f4a72", linewidth=0.8)
for la in range(30, 70, 10): m.drawparallels([la], color="#0f2140", linewidth=0.6, dashes=[2, 4])
for lo in range(-80, 20, 20): m.drawmeridians([lo], color="#0f2140", linewidth=0.6, dashes=[2, 4])
fig.canvas.draw()
base = Image.frombuffer("RGBA", fig.canvas.get_width_height(), fig.canvas.buffer_rgba()).convert("RGB").resize((W, H))
plt.close(fig)
def xy(lon, lat):
    x, y = m(lon, lat); return x / m.urcrnrx * W, H - y / m.urcrnry * H
US, UK, FR = (-74.34, 39.60), (-4.55, 50.79), (-4.37, 47.80)
BU = (-12.5, 47.5)    # approximate position of the undersea branching unit off Europe
trunk = [xy(*p) for p in zip(np.linspace(US[0], BU[0], 120), np.linspace(US[1], BU[1], 120) + 3.2 * np.sin(np.linspace(0, np.pi, 120)))]
legU = [xy(*p) for p in zip(np.linspace(BU[0], UK[0], 30), np.linspace(BU[1], UK[1], 30))]
legF = [xy(*p) for p in zip(np.linspace(BU[0], FR[0], 30), np.linspace(BU[1], FR[1], 30))]
def poly(d, pts, frac, glow):
    n = max(2, int(len(pts) * frac))
    if frac <= 0: return None
    seg = pts[:n]
    d.line(seg, fill=(*CY, 90) if glow else CY, width=16 if glow else 6, joint="curve")
    return seg[-1]
frames = []
for i in range(int(3.68 * FPS) + 1):
    t = i / FPS
    im = base.copy().convert("RGBA")
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(glow)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a = ease((t - 0.55) / 1.25)              # trunk draws from "Atlantic"
    b = ease((t - 1.75) / 0.35)              # branches to UK and France
    for pts, fr in ((trunk, a), (legU, b), (legF, b)):
        poly(g, pts, fr, True); tip = poly(d, pts, fr, False)
    im = Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(8)))
    im = Image.alpha_composite(im, lay); d = ImageDraw.Draw(im)
    for (lon, lat), name, show, dx in ((US, "USA", 0.3, -1), (UK, "UK", 2.0, 1), (FR, "FRANCE", 2.0, 1)):
        if t >= show:
            k = ease((t - show) / 0.25); x, y = xy(lon, lat); r = 11 * k
            d.ellipse([x - r, y - r, x + r, y + r], fill=YL, outline=(0, 0, 0), width=2)
            f = F("ExtraBold", 30); bb = d.textbbox((0, 0), name, font=f)
            tx = x - (bb[2] - bb[0]) - 22 if dx < 0 else x + 20
            d.text((tx, y - 18), name, font=f, fill=(255, 255, 255, int(255 * k)), stroke_width=3, stroke_fill=(0, 0, 0))
    if t >= 2.05:   # on "CABLE": the label lands mid-ocean
        k = ease((t - 2.05) / 0.3); x, y = trunk[70]
        f = F("Black", 64); txt = "TAT-8"; bb = d.textbbox((0, 0), txt, font=f)
        bw, bh = bb[2] - bb[0] + 56, bb[3] - bb[1] + 40
        box = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
        bd.rounded_rectangle([0, 0, bw - 1, bh - 1], radius=24, fill=CY)
        bd.text((28 - bb[0], 20 - bb[1]), txt, font=f, fill=NAVY)
        s = 0.5 + 0.5 * k; box = box.resize((max(1, int(bw * s)), max(1, int(bh * s))))
        im.alpha_composite(box, (int(x - box.width / 2), int(y - 150 - box.height / 2)))
        f2 = F("Bold", 28); ctext(d, int(y - 150 + bh * s / 2 + 14), "first fibre-optic cable across an ocean", f2, (220, 235, 255))
    frames.append(im)
write("map.mp4", frames)

# ---------- 2. "20 years" counter (3.68 - 7.18 s); the number lands on "20 varushama" (~4.4 s) ----------
bg = Image.new("RGB", (W, H), NAVY); d = ImageDraw.Draw(bg)
for y in range(H):   # deep-water gradient
    c = int(18 * (1 - y / H)); d.line([(0, y), (W, y)], fill=(4 + c // 3, 12 + c, 32 + c * 2))
seabed = [(x, 640 + 18 * np.sin(x / 90) + 8 * np.sin(x / 23)) for x in range(0, W + 10, 10)]
d.polygon(seabed + [(W, H), (0, H)], fill=(24, 30, 40))
cable = [(x, 662 + 10 * np.sin(x / 130 + 1)) for x in range(0, W + 10, 10)]
frames = []
for i in range(int(3.5 * FPS) + 1):
    t = i / FPS
    im = bg.copy(); d = ImageDraw.Draw(im)
    d.line(cable, fill=(70, 78, 88), width=14, joint="curve"); d.line(cable, fill=(110, 118, 128), width=4, joint="curve")
    n = int(np.interp(t, [0.55, 1.0], [0, 20]))
    if t >= 0.5:
        k = ease((t - 0.5) / 0.3)
        f = F("Black", int(250 * (0.8 + 0.2 * k))); ctext(d, 120, f"{n}", f, YL)
        ctext(d, 400, "YEARS", F("Black", 86), (255, 255, 255))
    if t >= 1.4:
        k = ease((t - 1.4) / 0.4)
        ctext(d, 520 + int(20 * (1 - k)), "on the Atlantic seabed  ·  retired in 2002", F("Bold", 34), (int(160 * k), int(200 * k), int(235 * k)))
    if t < 0.5:
        ctext(d, 300, "TAT-8", F("Black", 120), (255, 255, 255))
    frames.append(im)
write("years.mp4", frames)

# ---------- 3. teaser (7.18 - 10.0 s): what is it, really? ----------
frames = []
for i in range(int(2.82 * FPS) + 1):
    t = i / FPS
    im = Image.new("RGB", (W, H), (5, 8, 18)); d = ImageDraw.Draw(im)
    r = 260 + 30 * np.sin(t * 3)
    glow = Image.new("RGB", (W, H)); gd = ImageDraw.Draw(glow)
    gd.ellipse([W / 2 - r, H / 2 - r, W / 2 + r, H / 2 + r], fill=(0, 80, 110))
    im = Image.blend(im, glow.filter(ImageFilter.GaussianBlur(90)), 0.7); d = ImageDraw.Draw(im)
    k = ease(t / 0.35)
    ctext(d, 90, "Why pull it up now?", F("ExtraBold", 58), (255, 255, 255))
    f = F("Black", int(330 * (0.6 + 0.4 * k))); ctext(d, 190, "?", f, CY)
    if t >= 1.0:
        k2 = ease((t - 1.0) / 0.35)
        ctext(d, 600 + int(30 * (1 - k2)), "Find out in Part 2", F("ExtraBold", 50), (int(245 * k2), int(255 * k2), int(74 * k2)))
    frames.append(im)
write("tease.mp4", frames)
print("ok")
