#!/usr/bin/env python3
"""Find where a re-recorded (patched) voiceover differs from the old one.

Prints, in seconds:
  - how long the two files match from the start (the shared head),
  - where the old audio resumes inside the new file and the time shift,
  - loud regions in the new file that exist only there (new takes, e.g. at the end).

Usage: audio_diff.py OLD.mp3 NEW.mp3
Needs only ffmpeg and the Python standard library (no numpy).
"""
import array, math, subprocess, sys, tempfile, os

SR = 2000  # low rate is plenty for alignment and keeps pure-Python fast

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    return array.array("h", raw)

def corr(x, y):
    n = min(len(x), len(y))
    if n < 50: return 0.0
    mx = sum(x[:n]) / n; my = sum(y[:n]) / n
    sxy = sxx = syy = 0.0
    for p, q in zip(x[:n], y[:n]):
        p -= mx; q -= my; sxy += p * q; sxx += p * p; syy += q * q
    return sxy / (math.sqrt(sxx * syy) + 1e-9)

def rms(x):
    return (sum(v * v for v in x) / max(1, len(x))) ** 0.5

def main(old_p, new_p):
    a, b = load(old_p), load(new_p)
    la, lb = len(a) / SR, len(b) / SR
    print(f"old {la:.2f}s   new {lb:.2f}s")
    levels = sorted(rms(b[i:i + SR // 2]) for i in range(0, len(b) - SR // 2, SR // 2))
    speech = levels[len(levels) // 2] or 1.0           # median level of the new file
    quiet = 0.15 * speech
    # 1. shared head: 0.5 s windows; quiet windows count as matching; stop after 3 misses in a row
    win = SR // 2; t = 0; misses = 0; first_miss = None
    while t + win <= min(len(a), len(b)):
        x, y = a[t:t + win], b[t:t + win]
        ok = (rms(y) < quiet) or corr(x, y) > 0.8
        if ok: misses = 0; first_miss = None
        else:
            misses += 1; first_miss = first_miss if first_miss is not None else t
            if misses >= 3: break
        t += win
    head = (first_miss if first_miss is not None else t) / SR
    if head >= min(la, lb) - 0.5:
        print("the two files match all the way through the shorter one")
    else:
        print(f"same from 0 to ~{head:.1f}s")
    # 2. where does later old audio reappear in the new file?
    resume = None
    T = head + 0.5
    while T + 1 < la:
        i = int(T * SR); seg = a[i:i + SR]
        if rms(seg) > quiet:
            best = (0.0, None)
            for j in range(int(head * SR), min(len(b) - SR, int((head + 40) * SR)), 20):
                v = corr(seg, b[j:j + SR])
                if v > best[0]: best = (v, j / SR)
            if best[0] > 0.9 and abs(best[1] - T) > 0.05:
                resume = (T, best[1], best[1] - T); break
        T += 0.5
    if resume:
        T0, N0, d = resume
        print(f"old audio resumes: old {T0:.1f}s = new {N0:.1f}s  (shift {d:+.2f}s)")
        print(f"=> changed part in the new file: ~{head:.1f}s to ~{N0:.1f}s (refine with the transcript)")
        end_old = la + d
    else:
        end_old = la if head >= min(la, lb) - 0.5 else head
        if head < min(la, lb) - 0.5: print("old audio does not reappear: everything after the head is new")
    # 3. loud audio after the end of the old content = an extra take
    k = int(end_old * 4); loud = []
    while (k + 1) * SR / 4 <= len(b):
        if rms(b[int(k * SR / 4): int((k + 1) * SR / 4)]) > quiet: loud.append(k / 4)
        k += 1
    if loud and loud[-1] - loud[0] > 0.5:
        print(f"extra audio after the old content: {loud[0]:.2f}s to {loud[-1] + 0.25:.2f}s (likely a new take)")

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
