#!/usr/bin/env python3
"""Worked example: the 8 animated cards of the xQc AI-game reel (Dec 2026), drawn with guna_style.
Copy this into a project folder, change the scenes, run it there: python3 xqc_cards_example.py -> inputs/g1..g8.mp4"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "scripts"))
from guna_style import *
# ---- G1: the myth ----
def g1(im, d, t):
    intro(im, d, t, "The myth", [("Stop learning ", "sans")], y=210, size=84)
    k = ease((t - 0.5) / 0.35)
    headline(d, L, 320 + 20 * (1 - k), [("coding", "serif"), ("?", "sans")], 96, a=k)
    s = ease((t - 1.6) / 0.25)
    if s > 0: d.line([(L - 8, 298), (L - 8 + 330 * s, 298)], fill=MAR, width=9)
    k2 = back((t - 1.9) / 0.4)
    if k2 > 0:
        dd = card(im, (L, 430, L + 520, 600), a=min(1, k2))
        headline(dd, L + 40, 545, [("Short answer: ", "sans"), ("no.", "serif")], 54, a=min(1, k2))
write("g1.mp4", 3.7, g1)

# ---- G2: the truth ----
def g2(im, d, t):
    intro(im, d, t, "The truth", [("AI didn't ", "sans"), ("replace", "serif")], y=210, size=84)
    k = ease((t - 0.3) / 0.35)
    headline(d, L, 310, [("coding.", "sans")], 84, a=k)
    s = ease((t - 1.2) / 0.3)
    if s > 0:
        x0 = L + tw("AI didn't ", SANS("Black", 84), -84 * 0.045); d.line([(x0 - 6, 185), (x0 - 6 + 300 * s, 185)], fill=MAR, width=9)
    k2 = back((t - 2.6) / 0.4)
    if k2 > 0:
        dd = card(im, (L, 400, W - L, 600), a=min(1, k2))
        label(im, dd, L + 40, 455, "It changed", a=min(1, k2), col=MUTE)
        headline(dd, L + 40, 560, [("how", "serif"), (" we code.", "sans")], 80, a=min(1, k2))
write("g2.mp4", 3.8, g2)

# ---- G3: AI writes it, you check it ----
def g3(im, d, t):
    intro(im, d, t, "AI writes the code", [("You ", "sans"), ("check", "serif"), (" it.", "sans")], y=200, size=80)
    k0 = ease((t - 0.4) / 0.4)
    dd = card(im, (L, 260, W - L, 640), a=k0)
    track(dd, L + 36, 308, "review.md", MONO(24), A(MUTE, k0), 0)
    dd.line([(L, 330), (W - L, 330)], fill=A(LINE, k0), width=2)
    for j, (s, at) in enumerate([("Correct?", 2.6), ("Efficient?", 3.4), ("Secure?", 4.2)]):
        kk = back((t - at) / 0.35); y = 395 + j * 80
        if kk <= 0: continue
        cx = L + 70
        dd.rounded_rectangle([cx - 24 * kk, y - 24 * kk, cx + 24 * kk, y + 24 * kk], radius=8, fill=NAVY)
        if kk > 0.6: check(dd, cx, y, 30, CARD)
        track(dd, L + 120, y + 18, s, SANS("Black", 50), A(INK, min(1, kk)), -2)
    k4 = back((t - 6.4) / 0.4)
    if k4 > 0:
        pillc(dd, W - L - 200, 560, 300, 70, "Your job ✓", SANS("ExtraBold", 34), MAR, CARD, k4)
write("g3.mp4", 7.8, g3)

# ---- G4: 3 concepts ----
def g4(im, d, t):
    intro(im, d, t, "What to learn", [("3 ", "sans"), ("concepts", "serif"), (".", "sans")], y=210, size=90)
    for j, s in enumerate(["Scalability", "System Design", "Security"]):
        kk = back((t - 0.5 - j * 0.35) / 0.4); y = 300 + j * 120
        if kk <= 0: continue
        dd = card(im, (L, y, W - L, y + 96), r=22, a=min(1, kk))
        dd.rounded_rectangle([L + 28, y + 30, L + 92, y + 66], radius=18, fill=NAVY)
        dd.text((L + 60, y + 48), f"0{j+1}", font=MONO(22, "Bold"), fill=CARD, anchor="mm")
        track(dd, L + 120, y + 64, s, SANS("Black", 48), A(INK, min(1, kk)), -2)
write("g4.mp4", 3.3, g4)

# ---- G5: scalability ----
def g5(im, d, t):
    intro(im, d, t, "Scalability", [("Can it ", "sans"), ("scale", "serif"), ("?", "sans")], num="01", y=200, size=80)
    if t < 1.2: return
    k = ease((t - 1.2) / 0.4)
    dd = card(im, (L, 260, W - L, 640), a=k)
    n = 10 if t < 3.5 else int(np.interp(t, [3.5, 4.1], [10, 10000]))
    track(dd, L + 40, 310, "active_users", MONO(24), A(MUTE, k), 0)
    track(dd, L + 40, 430, f"{n:,}", SANS("Black", 120), A(INK, k), -5)
    load = np.interp(t, [1.5, 2.0, 3.5, 4.2, 5.6, 6.1], [0, 0.15, 0.15, 1.0, 1.0, 0.55])
    crash = 4.2 <= t < 5.6
    x0 = 700; track(dd, x0, 310, "server_load", MONO(24), A(MUTE, k), 0)
    for r in range(5):
        yy = 560 - r * 46; on = load * 5 > r
        dd.rounded_rectangle([x0, yy - 34, x0 + 240, yy], radius=10, fill=(MAR if crash else NAVY) if on else (236, 236, 240))
    if crash: pillc(dd, L + 200, 560, 260, 70, "Crash?", SANS("ExtraBold", 36), MAR, CARD, back((t - 4.2) / 0.3))
    elif t >= 5.6: pillc(dd, L + 220, 560, 300, 70, "Handles it ✓", SANS("ExtraBold", 34), NAVY, CARD, back((t - 5.6) / 0.35))
write("g5.mp4", 7.2, g5)

# ---- G6: system design ----
def g6(im, d, t):
    intro(im, d, t, "System design", [("How it ", "sans"), ("connects", "serif"), (".", "sans")], num="02", y=200, size=80)
    boxes = [("App", 220, 1.4), ("API", 540, 2.0), ("Database", 860, 2.5)]; y = 440
    for j in range(2):
        a, b = boxes[j], boxes[j + 1]; s = ease((t - b[2]) / 0.35)
        if s > 0: d.line([(a[1] + 120, y), (a[1] + 120 + (b[1] - a[1] - 240) * s, y)], fill=NAVY, width=6)
    for s, cx, at in boxes:
        kk = back((t - at) / 0.35)
        if kk <= 0: continue
        w2, h2 = 240 * kk, 150 * kk
        dd = card(im, (cx - w2 / 2, y - h2 / 2, cx + w2 / 2, y + h2 / 2), r=24, a=min(1, kk))
        track(dd, cx - tw("/" + s.lower(), MONO(20), 0) / 2, y - 22, "/" + s.lower(), MONO(20), A(MUTE, min(1, kk)), 0)
        f = SANS("Black", 44 if len(s) > 4 else 54)
        track(dd, cx - tw(s, f, -2) / 2, y + 40, s, f, A(INK, min(1, kk)), -2)
    if t > 3.0:
        dd = ImageDraw.Draw(im)
        for k in range(3):
            ph = ((t - 3.0) * 0.8 + k / 3) % 1; x = (340 + ph * 80) if k % 2 == 0 else (660 + ph * 80)
            dd.ellipse([x - 10, y - 10, x + 10, y + 10], fill=MAR)
    if t > 4.0:
        k = ease((t - 4.0) / 0.4); label(im, d, L, 620, "how it all works together", a=k, col=MUTE)
write("g6.mp4", 7.1, g6)

# ---- G7: security ----
def g7(im, d, t):
    intro(im, d, t, "Security", [("Keep it ", "sans"), ("secure", "serif"), (".", "sans")], num="03", y=200, size=80)
    locked = t >= 4.8
    for j, (s, at) in enumerate([("Login", 1.2), ("Password", 2.2), ("Payment details", 3.1)]):
        kk = back((t - at) / 0.35); y = 270 + j * 112
        if kk <= 0: continue
        dd = card(im, (L, y, W - L, y + 92), r=22, a=min(1, kk))
        track(dd, L + 36, y + 60, s, SANS("Black", 44), A(INK, min(1, kk)), -2)
        lx, col = W - L - 70, (NAVY if locked else MAR)
        dd.rounded_rectangle([lx - 24, y + 42, lx + 24, y + 74], radius=7, fill=col)
        sh = 0 if locked else -12
        dd.arc([lx - 17, y + 18 + sh, lx + 17, y + 54 + sh], 180, 360, fill=col, width=7)
    if locked: pillc(ImageDraw.Draw(im), W - L - 150, 680, 260, 64, "Secure ✓", SANS("ExtraBold", 32), NAVY, CARD, back((t - 4.8) / 0.35))
write("g7.mp4", 5.9, g7)

# ---- G8: average vs skilled ----
def g8(im, d, t):
    k = ease(t / 0.35); label(im, d, L, 80, "The difference", a=k)
    k1 = back((t - 1.3) / 0.4); k2 = back((t - 2.4) / 0.4)
    if k1 > 0:
        dd = card(im, (L, 140, 520, 640), a=min(1, k1), fill=(242, 242, 244))
        track(dd, L + 36, 200, "AVERAGE", MONO(24), A(MUTE, min(1, k1)), 3)
        headline(dd, L + 36, 290, [("Just ", "sans")], 56, a=min(1, k1)); headline(dd, L + 36, 360, [("prompts.", "serif")], 66, a=min(1, k1))
    if k2 > 0:
        dd = card(im, (560, 140, W - L, 640), a=min(1, k2))
        track(dd, 596, 200, "SKILLED", MONO(24), A(NAVY, min(1, k2)), 3)
        headline(dd, 596, 290, [("Knows ", "sans")], 56, a=min(1, k2)); headline(dd, 596, 360, [("why.", "serif")], 66, a=min(1, k2))
        for j, s in enumerate(["Scalability", "System design", "Security"]):
            kk = ease((t - 2.6 - j * 0.15) / 0.25); y = 440 + j * 58
            if kk <= 0: continue
            dd.rounded_rectangle([596, y - 18, 632, y + 18], radius=7, fill=NAVY); check(dd, 614, y, 22, CARD)
            track(dd, 650, y + 12, s, SANS("Bold", 32), A(INK, kk), -1)
write("g8.mp4", 3.7, g8)

