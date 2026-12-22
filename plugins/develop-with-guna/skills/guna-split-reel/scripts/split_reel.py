#!/usr/bin/env python3
"""Build a 40/60 split-screen talking-head reel (screens on top, face below) as a HyperFrames project.

    python3 split_reel.py reel.json <out_dir>

reel.json paths are relative to the json file. Output: <out_dir>/index.html + <out_dir>/assets/...
Then: cd <out_dir> && npx hyperframes check && npx hyperframes render --output raw.mp4
See ../SKILL.md and ../reel.example.json for the format.
"""
import json, os, re, shutil, subprocess, sys
def em(t): return re.sub(r"\*(.+?)\*", r"<em>\1</em>", t)

W, TOP_H = 1080, 768               # locked 40/60 split: top 768, face 1152
BOT_H = 1920 - TOP_H
SEAM = TOP_H

cfg_path, OUT = sys.argv[1], sys.argv[2]
BASE = os.path.dirname(os.path.abspath(cfg_path))
C = json.load(open(cfg_path))
DUR = float(C["duration"])
ACC = C.get("accent", "#00E5FF")
KEY = C.get("keyword_color", "#F5FF4A")
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
for d in ("img", "video", "sfx"):
    os.makedirs(os.path.join(OUT, "assets", d), exist_ok=True)

def src(p): return p if os.path.isabs(p) else os.path.join(BASE, p)
SKILL_ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
def asset(cfg_key, default_name, out_name):
    """project file named in reel.json if given, else the copy bundled with the skill"""
    p = C.get(cfg_key)
    p = src(p) if p else os.path.join(SKILL_ASSETS, default_name)
    shutil.copy(p, os.path.join(OUT, "assets", out_name))
asset("avatar", "avatar.jpg", "avatar.jpg")                 # Guna's profile photo for the Follow / comment cards
asset("serif", "InstrumentSerif-Italic.ttf", "serif.ttf")   # the red italic accent word
asset("gsap", "gsap.min.js", "gsap.min.js")                 # local copy: the CDN is blocked in cloud sessions
def size(p):
    o = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                        "-of", "csv=p=0", src(p)], capture_output=True, text=True).stdout.split(",")
    return int(o[0]), int(o[1])
_n = [0]
def put(p, kind="img"):
    _n[0] += 1
    name = f"a{_n[0]:02d}_{os.path.basename(p).replace(' ', '_')}"
    shutil.copy(src(p), os.path.join(OUT, "assets", kind, name))
    return f"assets/{kind}/{name}"
def blur_bg(p):
    _n[0] += 1
    name = f"bg{_n[0]:02d}.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src(p), "-vf",
                    f"scale={W}:-2,crop={W}:{TOP_H},boxblur=40:3,eq=brightness=-0.12:saturation=1.2",
                    os.path.join(OUT, "assets", "img", name)], check=True)
    return f"assets/img/{name}"
def crumb(t):  # "A › B › *C"  -> separators dimmed, *word highlighted
    parts = [x.strip() for x in t.split("›")]
    return ' <span>›</span> '.join(f'<b>{x[1:]}</b>' if x.startswith("*") else x for x in parts)

H, JS, AUD, OV = [], [], [], []
A = JS.append
CUR = ('<svg width="58" height="58" viewBox="0 0 24 24"><path d="M3 2 L3 19 L7.6 14.8 L10.6 21.4 L13.4 20.2 '
       'L10.5 13.7 L16.8 13.7 Z" fill="#fff" stroke="#000" stroke-width="1.4" stroke-linejoin="round"/></svg>')

def cursor(p, to, t_in, t_click):
    """Cursor glides to `to` (display px) and clicks at t_click: press + ripple. Never zoom screenshots."""
    frm = (min(W - 120, to[0] + 380), min(TOP_H - 80, to[1] + 160)) if to[0] < 600 else (to[0] - 420, min(TOP_H - 80, to[1] + 180))
    arrive = max(t_in + 0.35, t_click - 0.2)
    H.append(f'<div id="{p}rp" class="ripple"></div><div id="{p}cu" class="cur">{CUR}</div>')
    A(f'tl.set("#{p}rp",{{x:{to[0]-40:.0f},y:{to[1]-40:.0f},scale:0.2,opacity:0}},{t_in});')
    A(f'tl.fromTo("#{p}cu",{{x:{frm[0]:.0f},y:{frm[1]:.0f},opacity:0}},{{opacity:1,duration:0.15}},{t_in});')
    A(f'tl.to("#{p}cu",{{x:{to[0]:.0f},y:{to[1]:.0f},duration:{arrive-t_in:.2f},ease:"power2.inOut"}},{t_in});')
    A(f'tl.to("#{p}cu",{{scale:0.82,duration:0.08,yoyo:true,repeat:1,ease:"power1.inOut"}},{t_click});')
    A(f'tl.fromTo("#{p}rp",{{scale:0.2,opacity:0.9}},{{scale:1.6,opacity:0,duration:0.45,ease:"power2.out",immediateRender:false}},{t_click});')

for i, s in enumerate(C["scenes"]):
    p, t0, t1 = f"s{i}", float(s["start"]), float(s["end"])
    d = round(t1 - t0, 3)
    T = s["type"]
    if T == "video":       # footage in a white rounded card on the off-white page (locked style); "full": true fills the top half
        v = put(s["src"], "video")
        label = s.get("label") or s.get("tag")
        if s.get("full"):
            vx, vy, vw, vh, rad = 0, 0, W, TOP_H, 0
        else:
            vw, vh = 960, 540; vx, vy, rad = 60, (128 if label else 100), 24
            H.append(f'<div id="{p}pg" class="clip scene page" data-start="{t0}" data-duration="{d}" data-track-index="1">'
                     f'<div class="vcard" style="left:{vx-8}px;top:{vy-8}px;width:{vw+16}px;height:{vh+16}px"></div></div>')
        H.append(f'<video id="{p}" class="clip" src="{v}" data-start="{t0}" data-duration="{d}" data-media-start="{s.get("media_start",0)}" '
                 f'data-track-index="2" muted playsinline style="position:absolute;left:{vx}px;top:{vy}px;width:{vw}px;height:{vh}px;object-fit:cover;border-radius:{rad}px;z-index:2"></video>')
        if label:
            H.append(f'<div id="{p}tg" class="clip mlabel" data-start="{t0}" data-duration="{d}" data-track-index="3"><span id="{p}tgs">{label}</span></div>')
            A(f'tl.fromTo("#{p}tgs",{{y:-16,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"power3.out"}},{t0+0.08});')
        if s.get("credit"):
            H.append(f'<div id="{p}cr" class="clip credit" data-start="{t0}" data-duration="{d}" data-track-index="3" style="top:{vy+vh+22}px">{s["credit"]}</div>')
    elif T == "card":      # a 9:16 story card on its own blurred background
        img = put(s["img"]); bg = blur_bg(s["img"])
        H.append(f'<div id="{p}" class="clip scene" data-start="{t0}" data-duration="{d}" data-track-index="1"><img class="bg" src="{bg}" alt=""><img id="{p}c" class="card" src="{img}" alt=""></div>')
        if d < 0.5:   # quick flick
            A(f'tl.fromTo("#{p}c",{{x:140,rotation:4}},{{x:0,rotation:0,duration:0.16,ease:"power3.out"}},{t0});')
        else:
            A(f'tl.fromTo("#{p}c",{{scale:0.86,y:40,opacity:0}},{{scale:1,y:0,opacity:1,duration:0.38,ease:"back.out(1.6)"}},{t0});')
            A(f'tl.fromTo("#{p}c",{{rotation:0}},{{rotation:-1.2,duration:{d-0.4:.2f},ease:"sine.inOut",immediateRender:false}},{t0+0.4});')
    elif T in ("screen", "site"):   # a screenshot + cursor clicking the option being explained
        iw, ih = size(s["img"]); img = put(s["img"])
        if T == "screen":
            k = min(1000 / iw, 470 / ih); left, top = (W - iw * k) / 2, 250
            H.append(f'<div id="{p}" class="clip scene dark" data-start="{t0}" data-duration="{d}" data-track-index="1">')
            H.append(f'<div id="{p}t" class="crumb">{crumb(s.get("crumb",""))}</div>')
            A(f'tl.fromTo("#{p}t",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{t0+0.05});')
        else:
            k = min(960 / iw, 540 / ih); left, top = (W - iw * k) / 2, 228
            H.append(f'<div id="{p}" class="clip scene site" data-start="{t0}" data-duration="{d}" data-track-index="1">')
            H.append(f'<div class="url"><i></i><i></i><i></i><span>{s.get("url","")}</span></div>')
        H.append(f'<img id="{p}i" class="shot" style="left:{left:.0f}px;top:{top}px;width:{iw*k:.0f}px;height:{ih*k:.0f}px" src="{img}" alt="">')
        A(f'tl.fromTo("#{p}i",{{y:50,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},{t0});')
        if s.get("click"):
            to = (left + s["click"][0] * k, top + s["click"][1] * k)
            cursor(p, to, t0 + 0.25, float(s.get("click_at", t0 + 1.0)))
            if s.get("chip"):   # e.g. the file landing after "Choose file"
                cx, cy = to[0] - 170, max(top + 10, to[1] - 110)
                H.append(f'<div id="{p}z" class="chip" style="left:{cx:.0f}px;top:{cy:.0f}px">{s["chip"]}</div>')
                A(f'tl.fromTo("#{p}z",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2)"}},{float(s.get("click_at"))+0.2});')
        H.append('</div>')
    elif T == "recording":  # a real screen recording of the step, trimmed to the words, optional cursor clicks on top
        iw, ih = size(s["src"]); v = put(s["src"], "video")
        has_crumb = bool(s.get("crumb"))
        box_top = 240 if has_crumb else 40
        k = min(1040 / iw, (TOP_H - box_top - 30) / ih)
        left, top = (W - iw * k) / 2, box_top
        H.append(f'<div id="{p}" class="clip scene dark" data-start="{t0}" data-duration="{d}" data-track-index="1">')
        if has_crumb:
            H.append(f'<div id="{p}t" class="crumb">{crumb(s["crumb"])}</div>')
            A(f'tl.fromTo("#{p}t",{{y:-30,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},{t0+0.05});')
        H.append(f'<div id="{p}f" class="recframe" style="left:{left:.0f}px;top:{top}px;width:{iw*k:.0f}px;height:{ih*k:.0f}px"></div>')
        A(f'tl.fromTo("#{p}f",{{y:50,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},{t0});')
        H.append('</div>')
        # the <video> is timed itself (a clip) and sits above the scene frame; never time both it and a wrapper
        H.append(f'<video id="{p}v" class="clip rec" src="{v}" data-start="{t0}" data-duration="{d}" data-media-start="{s.get("media_start",0)}" '
                 f'data-track-index="2" muted playsinline style="left:{left:.0f}px;top:{top}px;width:{iw*k:.0f}px;height:{ih*k:.0f}px"></video>')
        clicks = s.get("clicks", [])
        if clicks:
            H.append(f'<div id="{p}cw" class="clip curlayer" data-start="{t0}" data-duration="{d}" data-track-index="3">')
            prev_t = t0 + 0.2
            for ci, ck in enumerate(clicks):
                to = (left + ck["xy"][0] * k, top + ck["xy"][1] * k)
                cursor(f"{p}c{ci}", to, prev_t, float(ck["at"]))
                if ci + 1 < len(clicks):   # hide this cursor when the next one takes over
                    A(f'tl.to("#{p}c{ci}cu",{{opacity:0,duration:0.05}},{float(ck["at"])+0.3:.2f});')
                prev_t = float(ck["at"]) + 0.3
            H.append('</div>')
    elif T == "row":       # result cards, 3 at a time, popping in one after another
        H.append(f'<div id="{p}" class="clip scene dark" data-start="{t0}" data-duration="{d}" data-track-index="1">')
        waves = s["waves"]
        for wi, (wt, imgs) in enumerate(waves):
            for ci, im in enumerate(imgs[:3]):
                rid = f"{p}w{wi}{ci}"
                H.append(f'<img id="{rid}" class="rcard" style="left:{15+ci*360}px" src="{put(im)}" alt="">')
                A(f'tl.fromTo("#{rid}",{{y:90,scale:0.85,opacity:0}},{{y:0,scale:1,opacity:1,duration:0.35,ease:"back.out(1.7)"}},{wt+ci*0.15:.2f});')
                if wi + 1 < len(waves):
                    A(f'tl.to("#{rid}",{{y:-60,opacity:0,duration:0.18,ease:"power2.in"}},{waves[wi+1][0]-0.17+ci*0.03:.2f});')
        H.append('</div>')
    elif T == "cta":       # comment box typing the keyword + DM promise
        word = s["word"]; ta = float(s.get("type_at", t0 + 1.2))
        H.append(f'''<div id="{p}" class="clip scene cta" data-start="{t0}" data-duration="{d}" data-track-index="1">
<div id="{p}h" class="ctah">{em(s.get("title","Want the link?"))}</div>
<div id="{p}b" class="cbar"><img class="av" src="assets/avatar.jpg" alt=""><div class="cin"><span id="{p}ty"></span><i class="caret"></i></div><div id="{p}s" class="send">Post</div></div>
<div id="{p}d" class="dm">{s.get("dm","I'll DM you the link 📩")}</div></div>''')
        A(f'tl.fromTo("#{p}h",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},{t0+0.05});')
        A(f'tl.fromTo("#{p}b",{{y:80,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:"back.out(1.5)"}},{t0+0.3});')
        for kk in range(len(word) + 1):
            A(f'tl.set("#{p}ty",{{textContent:{json.dumps(word[:kk])}}},{ta+kk*0.07:.2f});')
        A(f'tl.fromTo("#{p}s",{{scale:1}},{{scale:1.25,duration:0.12,yoyo:true,repeat:1,ease:"power2.out"}},{ta+len(word)*0.07+0.1:.2f});')
        A(f'tl.fromTo("#{p}d",{{scale:0.5,opacity:0}},{{scale:1,opacity:1,duration:0.4,ease:"back.out(2)"}},{float(s.get("dm_at", t1-1.0))});')
    elif T == "overlay":   # full-screen cutaway (its audio is already in the face track)
        v = put(s["src"], "video")
        OV.append(f'<video id="{p}" class="clip" src="{v}" data-start="{t0}" data-duration="{d}" data-media-start="{s.get("media_start",0)}" '
                  f'data-track-index="9" muted playsinline style="position:absolute;left:0;top:0;width:{W}px;height:1920px;object-fit:cover;z-index:40"></video>')
        if s.get("label"):
            OV.append(f'<div id="{p}l" class="clip ovl" data-start="{t0}" data-duration="{d}" data-track-index="10"><span id="{p}ls">{em(s["label"])}</span></div>')
            A(f'tl.fromTo("#{p}ls",{{scale:0.4,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.2)"}},{t0+0.15});')
    elif T == "follow":    # profile card: "Follow" pulses on the word, then flips to "Following ✓"
        fa = float(s.get("follow_at", t0 + 0.6)); done = fa + 0.45
        H.append(f'''<div id="{p}" class="clip scene cta" data-start="{t0}" data-duration="{d}" data-track-index="1">
<div id="{p}h" class="ctah">{em(s.get("title","Part 2"))}</div>
<div id="{p}b" class="pcard"><img class="av big" src="assets/avatar.jpg" alt="">
<div class="pmeta"><div class="pname">{s.get("handle","develop.with.guna")}</div><div class="psub">{s.get("sub","")}</div></div>
<div id="{p}f" class="fbtn">Follow</div><div id="{p}g" class="fbtn done">Following ✓</div></div></div>''')
        A(f'tl.fromTo("#{p}h",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},{t0+0.05});')
        A(f'tl.fromTo("#{p}b",{{y:90,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:"back.out(1.5)"}},{t0+0.2});')
        A(f'tl.set("#{p}g",{{opacity:0}},{t0});')
        A(f'tl.fromTo("#{p}f",{{scale:1}},{{scale:1.18,duration:0.14,yoyo:true,repeat:1,ease:"power2.out"}},{fa});')
        cursor(p, (895, 440), fa - 0.6, done)
        A(f'tl.to("#{p}f",{{opacity:0,duration:0.08}},{done+0.05:.2f});')
        A(f'tl.fromTo("#{p}g",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.35,ease:"back.out(2.2)"}},{done+0.05:.2f});')
    else:
        sys.exit(f"unknown scene type {T}")

# captions on the seam: [[start, "text with *keyword"], ...]; each holds until the next (max 1.2 s) unless "ends" overrides
CAPS = C.get("captions", [])
ENDS = {float(k): v for k, v in C.get("caption_ends", {}).items()}
CH = []
for i, (t, txt) in enumerate(CAPS):
    nxt = CAPS[i + 1][0] if i + 1 < len(CAPS) else DUR
    e = ENDS.get(float(t), min(nxt, t + 1.2))
    html = f'<b>{txt[1:]}</b>' if txt.startswith("*") else " ".join(f'<b>{w[1:]}</b>' if w.startswith("*") else w for w in txt.split(" "))
    CH.append(f'<div id="cp{i}" class="clip cap" data-start="{t}" data-duration="{e-t:.2f}" data-track-index="5"><span id="cp{i}s">{html}</span></div>')
    A(f'tl.fromTo("#cp{i}s",{{scale:0.7,opacity:0}},{{scale:1,opacity:1,duration:0.14,ease:"back.out(2.4)"}},{t});')

# SFX: only files the user sorted into Assets/SFX/animation/<type>/ ; onset = seconds of silence before the hit
for j, f in enumerate(C.get("sfx", [])):
    a = put(f["file"], "sfx")
    AUD.append(f'<audio id="fx{j}" class="clip" src="{a}" data-start="{max(0, f["at"]-f.get("onset",0)):.3f}" data-duration="{f.get("dur",1)}" data-track-index="8" data-volume="{f.get("vol",0.45)}"></audio>')

face = put(C["face"], "video")
CSS = f'''*{{margin:0;padding:0;box-sizing:border-box}}
#root{{width:{W}px;height:1920px;overflow:hidden;background:#07070c;font-family:Inter,sans-serif;position:relative}}
#top{{position:absolute;left:0;top:0;width:{W}px;height:{TOP_H}px;overflow:hidden;background:#0b0b14}}
#bot{{position:absolute;left:0;top:{TOP_H}px;width:{W}px;height:{BOT_H}px;overflow:hidden}}
#face{{position:absolute;left:0;top:{C.get("face_offset",-190)}px;width:{W}px;height:1920px;object-fit:cover}}
.scene{{position:absolute;left:0;top:0;width:{W}px;height:{TOP_H}px;overflow:hidden}}
.scene .bg{{position:absolute;left:0;top:0;width:{W}px;height:{TOP_H}px;object-fit:cover}}
.card{{position:absolute;left:343px;top:34px;width:394px;height:700px;border-radius:26px;border:5px solid #fff;box-shadow:0 18px 40px rgba(20,20,40,.25)}}
.dark,.site,.page{{background:#F8F8F8}}
.vcard{{position:absolute;border-radius:30px;background:#fff;border:2px solid #E4E4E6;box-shadow:0 18px 40px rgba(20,20,40,.14)}}
.mlabel{{position:absolute;left:60px;top:52px;z-index:3}}.mlabel span{{display:inline-block;font-family:"JetBrains Mono",monospace;font-size:24px;font-weight:500;letter-spacing:3px;text-transform:uppercase;color:#13234A}}
.crumb{{position:absolute;left:0;width:{W}px;top:170px;text-align:center;color:#0E0E12;font-size:42px;font-weight:900;letter-spacing:-1px}}
.crumb span{{color:#8A8F98;margin:0 10px;font-weight:600}}.crumb b{{font-family:"ISerif";font-style:italic;font-weight:400;color:#FF0000;font-size:1.2em;letter-spacing:0}}
.shot{{position:absolute;border-radius:18px;border:6px solid #fff;box-shadow:0 18px 40px rgba(20,20,40,.16)}}
.url{{position:absolute;left:40px;top:150px;width:1000px;height:64px;border-radius:32px;background:#fff;border:2px solid #E4E4E6;display:flex;align-items:center;gap:10px;padding:0 26px;font-family:"JetBrains Mono",monospace;font-size:28px;font-weight:500;color:#0E0E12}}
.url i{{width:16px;height:16px;border-radius:50%;background:#d9d6cf;display:block}}.url span{{margin-left:14px}}
.cur{{position:absolute;left:0;top:0;width:58px;height:58px;z-index:6}}
.recframe{{position:absolute;border-radius:18px;background:#fff;outline:6px solid #fff;box-shadow:0 18px 40px rgba(20,20,40,.16)}}
.rec{{position:absolute;border-radius:18px;object-fit:contain;z-index:2}}
.curlayer{{position:absolute;left:0;top:0;width:{W}px;height:{TOP_H}px;z-index:7}}
.ripple{{position:absolute;left:0;top:0;width:80px;height:80px;border-radius:50%;border:5px solid {ACC};z-index:5;opacity:0}}
.chip{{position:absolute;width:340px;height:70px;border-radius:20px;background:#13234A;color:#fff;display:flex;align-items:center;justify-content:center;font-size:26px;font-weight:800;white-space:nowrap;z-index:4}}
.rcard{{position:absolute;top:95px;width:330px;height:587px;border-radius:22px;border:5px solid #fff;box-shadow:0 18px 40px rgba(20,20,40,.18)}}


.credit{{position:absolute;right:60px;font-family:"JetBrains Mono",monospace;color:#8A8F98;font-size:20px;letter-spacing:2px;text-transform:uppercase;z-index:3}}
.cap{{position:absolute;left:0;top:{SEAM-55}px;width:{W}px;height:110px;display:flex;align-items:center;justify-content:center;z-index:20}}
.cap span{{display:inline-block;color:#fff;font-size:64px;font-weight:900;letter-spacing:-1px;text-shadow:0 0 6px #000,0 4px 0 #000,3px 3px 0 #000,-3px 3px 0 #000,3px -3px 0 #000,-3px -3px 0 #000,0 10px 30px rgba(0,0,0,.6)}}
.cap b{{color:{KEY};font-weight:900}}
@font-face{{font-family:"ISerif";src:url(assets/serif.ttf)}}
.cta{{background:#F8F8F8}}
.ctah{{position:absolute;left:70px;top:150px;width:940px;text-align:left;color:#0E0E12;font-size:78px;font-weight:900;letter-spacing:-3.5px;line-height:1}}
.ctah em{{font-family:"ISerif";font-style:italic;font-weight:400;color:#FF0000;letter-spacing:0;font-size:1.12em}}
.cbar{{position:absolute;left:70px;top:330px;width:940px;height:120px;border-radius:28px;background:#fff;border:2px solid #E4E4E6;box-shadow:0 18px 40px rgba(20,20,40,.12);display:flex;align-items:center;gap:22px;padding:0 26px}}
.av{{width:76px;height:76px;border-radius:50%;object-fit:cover;flex:none;background:#13234A;color:#fff;font-weight:900;font-size:38px;display:flex;align-items:center;justify-content:center}}
.cin{{flex:1;font-size:46px;font-weight:800;color:#0E0E12;display:flex;align-items:center;letter-spacing:-1px}}
.caret{{display:inline-block;width:4px;height:48px;background:#FF0000;margin-left:6px}}
.send{{color:#FF0000;font-size:36px;font-weight:900;padding-right:10px}}
.dm{{position:absolute;left:70px;top:500px;width:420px;height:90px;border-radius:24px;background:#13234A;color:#fff;font-size:38px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.pcard{{position:absolute;left:70px;top:340px;width:940px;height:200px;border-radius:28px;background:#fff;border:2px solid #E4E4E6;box-shadow:0 18px 40px rgba(20,20,40,.12);display:flex;align-items:center;gap:26px;padding:0 30px}}
.av.big{{width:120px;height:120px;font-size:58px;flex:none}}
.pmeta{{flex:1}}.pname{{font-size:40px;font-weight:900;color:#0E0E12;white-space:nowrap;letter-spacing:-1px}}.psub{{font-size:28px;font-weight:600;color:#8A8F98;margin-top:6px}}
.fbtn{{position:absolute;right:40px;top:60px;width:230px;height:80px;border-radius:20px;background:#13234A;color:#fff;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center}}
.fbtn.done{{background:#EEEEF0;color:#0E0E12}}
.cur svg path{{fill:#0E0E12;stroke:#fff}}
.ripple{{border-color:#FF0000!important}}
.ovl{{position:absolute;left:70px;top:300px;width:940px;z-index:41}}
.ovl span{{display:block;background:#fff;border-radius:32px;padding:34px 40px;box-shadow:0 24px 60px rgba(0,0,0,.35);color:#0E0E12;font-size:62px;font-weight:900;letter-spacing:-2.5px;line-height:1.08;text-align:left}}
.ovl em{{font-family:"ISerif";font-style:italic;font-weight:400;color:#FF0000;letter-spacing:0;font-size:1.15em}}
#seam{{position:absolute;left:0;top:{SEAM-3}px;width:{W}px;height:6px;background:{ACC};z-index:10}}'''

html = f'''<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>{CSS}</style>
<script src="assets/gsap.min.js"></script></head>
<body>
<div id="root" data-composition-id="main" data-width="{W}" data-height="1920" data-start="0" data-duration="{DUR}">
<div id="bot"><video id="face" class="clip" src="{face}" data-start="0" data-duration="{DUR}" data-media-start="{C.get("face_media_start",0)}" data-has-audio="true" data-track-index="0" playsinline></video></div>
<div id="top">
{chr(10).join(H)}
</div>
<div id="seam"></div>
{chr(10).join(CH)}
{chr(10).join(OV)}
{chr(10).join(AUD)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
{chr(10).join(JS)}
tl.set({{}},{{}},{DUR});
window.__timelines["main"] = tl;
</script>
</body></html>'''
open(os.path.join(OUT, "index.html"), "w").write(html)
print(f"ok {len(C['scenes'])} scenes, {len(CAPS)} captions, {len(AUD)} sfx -> {OUT}/index.html")
