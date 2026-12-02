#!/usr/bin/env python3
"""SRT helpers that keep the user's exact file format (UTF-8 BOM + CRLF when the input has them).

  srt_tools.py show IN.srt
      Print every cue as  N  start --> end  text  (to compare against the transcript).

  srt_tools.py fix IN.srt OUT.srt FIXES.json
      FIXES.json: {"2": "Lovable projects", "36": {"time": "00:00:42,533 --> 00:00:43,366", "text": "with that key."}}
      Replaces text (and optionally timing) of the given cue numbers; everything else is untouched.
      Cue count stays the same unless you pass {"delete": true}. Renumbers at the end.

  srt_tools.py oneword PHRASES.txt OUT.srt
      Builds one-word-per-cue captions. Each PHRASES.txt line:  start end  word word@anchor word ...
      e.g.  6.24 9.6  hosting,@6.24 authentication,@6.64 deployment@7.36 and@8.08 a backend.@8.44
      Words with @t start exactly at t (use real transcript times); the rest are spread between
      anchors by length. A word can't be anchored at or before the phrase start unless it is first.
      Output is UTF-8 with BOM and CRLF, max 1.0 s per word.
"""
import json, re, sys

def read(path):
    raw = open(path, "rb").read()
    bom = raw.startswith(b"\xef\xbb\xbf")
    txt = raw.decode("utf-8-sig")
    crlf = "\r\n" in txt
    blocks = [b for b in re.split(r"\r?\n\r?\n", txt.strip()) if b.strip()]
    cues = []
    for b in blocks:
        ln = re.split(r"\r?\n", b)
        cues.append({"time": ln[1], "text": "\n".join(ln[2:])})
    return cues, bom, crlf

def write(path, cues, bom=True, crlf=True):
    nl = "\r\n" if crlf else "\n"
    body = nl.join(f"{i+1}{nl}{c['time']}{nl}{c['text'].replace(chr(10), nl)}{nl}" for i, c in enumerate(cues))
    open(path, "w", encoding="utf-8", newline="").write(("﻿" if bom else "") + body)

def ts(x):
    ms = round(x * 1000); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

def oneword(phr_path, out):
    cues = []
    for line in open(phr_path, encoding="utf-8"):
        line = line.strip()
        if not line or line.startswith("#"): continue
        a, b, *words = line.split()
        a, b = float(a), float(b)
        toks = [[w.rsplit("@", 1)[0], float(w.rsplit("@", 1)[1])] if re.search(r"@[\d.]+$", w) else [w, None] for w in words]
        if toks[0][1] is None: toks[0][1] = a
        idx = [i for i, t in enumerate(toks) if t[1] is not None] + [len(toks)]
        for k in range(len(idx) - 1):
            i, j = idx[k], idx[k + 1]
            t0 = toks[i][1]; t1 = toks[j][1] if j < len(toks) else b
            wts = [len(toks[m][0]) + 2 for m in range(i, j)]; tot = sum(wts); acc = 0
            for m in range(i, j):
                toks[m][1] = round(t0 + (t1 - t0) * acc / tot, 3); acc += wts[m - i]
        for n, (w, t) in enumerate(toks):
            nxt = toks[n + 1][1] if n + 1 < len(toks) else b
            cues.append((w, t, min(nxt, t + 1.0)))
    for i, (w, t, e) in enumerate(cues):
        if e <= t + 0.05: sys.exit(f"cue '{w}' at {t}s is too short: check the anchors around it")
        if i and t < cues[i - 1][2] - 1e-6: sys.exit(f"cue '{w}' at {t}s overlaps the previous one: anchors out of order")
    write(out, [{"time": f"{ts(t)} --> {ts(e)}", "text": w} for w, t, e in cues])
    print(f"{len(cues)} one-word cues -> {out}")

def main():
    if len(sys.argv) < 3: sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "show":
        cues, bom, crlf = read(sys.argv[2])
        print(f"{len(cues)} cues  bom={bom}  crlf={crlf}")
        for i, c in enumerate(cues): print(f"{i+1:>3}  {c['time']}  {c['text']!r}")
    elif cmd == "fix":
        cues, bom, crlf = read(sys.argv[2]); fixes = json.load(open(sys.argv[4], encoding="utf-8"))
        for k, v in fixes.items():
            c = cues[int(k) - 1]
            if isinstance(v, str): c["text"] = v
            else:
                if v.get("delete"): c["_del"] = True
                c["text"] = v.get("text", c["text"]); c["time"] = v.get("time", c["time"])
        cues = [c for c in cues if not c.get("_del")]
        write(sys.argv[3], cues, bom, crlf); print(f"{len(cues)} cues -> {sys.argv[3]}")
    elif cmd == "oneword":
        oneword(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)

if __name__ == "__main__":
    main()
