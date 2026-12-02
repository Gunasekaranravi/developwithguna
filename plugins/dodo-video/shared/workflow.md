# The workflow every video skill follows

The user reviews every stage. Skipping the plan, or building before approval, costs a full rebuild.

## 0. Tools to check once
- `node`/`npx` with HyperFrames: `npx hyperframes --version`. If `npx hyperframes` isn't found, install Node 20+ and run `npx hyperframes@latest --version`.
- `ffmpeg` / `ffprobe` on PATH.
- Python 3 (standard library only; no numpy).
- Optional: the HyperFrames Claude skills (`hyperframes`, `hyperframes-cli`) for the composition contract; Higgsfield CLI (`higgsfield`) for character shots; Claude in Chrome for dashboard captures.

## 1. Listen and transcribe
```bash
bash $KIT/scripts/transcribe.sh research/voice.mp3        # word@time list
bash $KIT/scripts/transcribe.sh research/voice.mp3 12     # quiet or Tanglish takes: boost 12 dB
```
- Read the whole transcript. Fix misheard words from context or the user's script ("Superbase" → Supabase, "USP C" → USB-C, "Framework" → Framer, "weightless" → waitlist, "are less" → RLS).
- If the user pasted a script, on-screen text follows the **script wording**. Timing follows the **audio**. Scripts change while recording.
- Pick the **English keywords** with clear timestamps (product names, numbers, verbs). Every scene starts on one of them.

## 2. Plan, then stop
Write `<out>/brag-plan.md` with:
- **Input:** audio length, misheard words corrected.
- **Format:** size, fps, length (voice length + ~1.4 s end hold).
- **Look:** the house-style tokens in one paragraph.
- **Real assets:** each logo, site or screenshot and where it comes from.
- **Storyboard table:** `# | Time (s) | Voice (quoted keywords) | On screen`. One row per scene, timed to real word timestamps.
- **Audio:** the voice is the main track; say whether there's music (default none) and that hits are start/end only.
- **Deliverables.**
- **Questions:** anything only the user can decide (dashboard source, music, paid generation).

Then ask for approval and **wait**. Ask open questions in the same message (e.g. AskUserQuestion), with a recommended default first.

## 3. Build
```bash
bash $KIT/scripts/new_project.sh <out> <explainer|square|landscape|vertical|dark> research/voice.mp3 <sfx_dir>
python3 $KIT/scripts/logos.py <out>/composition/assets/img supabase vercel ...
```
- Write scenes in `<out>/composition/scripts/template.html`. Write the SFX cue sheet in `scripts/build.py`. Never hand-edit `index.html`; it's generated.
- Each scene: `.scene.clip` with `data-start` / `data-duration`, overlapping the next by ~0.3 s, containing a `.cam` wrapper. Animate the wrapper and children, never the clip itself.
- Lay out the full static frame of each scene first, then add the timing.
- For repeated elements (grids of tiles, rows, cables), generate the HTML in `build.py` with a loop and inject it with a `{{PLACEHOLDER}}`.

## 4. Check and look
```bash
bash $KIT/scripts/check.sh <out>/composition                 # must print: check ok = True
bash $KIT/scripts/snap.sh <out>/composition "2.5 8 14 ..." /tmp/sheet.jpg 4 384 300   # then open the jpg
```
- Snapshot the settled middle of every scene and the final frame. Look for clipped or overflowing text, overlaps, empty halves of the frame, and anything visible before it should be.
- Fix, re-check, re-snap. `gotchas.md` lists the failures that came up most.

## 5. Render and deliver
```bash
bash $KIT/scripts/render.sh <out>/composition <poster_time> -15     # -14 for reels/social
```
This produces `brag.mp4` (voice + SFX, loudness-normalised), `brag-sfx-only.mp4` and `brag.jpg` (poster, baked into frame 0).

- **Poster:** pick a frame where the hook's big text is fully settled.
- **Also write:** `share-copy.txt` (an X/LinkedIn or Instagram caption using the video's real claims and numbers, plus sources if facts are cited).
- **Send:** the files to the user, then a short message:
  - what's in each file;
  - the scene list with times;
  - any assumption or compromise, one line each;
  - "give me the time or scene for changes".

## Change requests
- The user gives a numbered list with times ("in 25s …", "at 1:13 …"). Apply exactly those and nothing else.
- Back up the template first (`template.v1.html`). Re-check, snapshot only the changed times, re-render, re-send, and list each change by number.
- "Don't change anything until I approve": propose the idea in text and wait.

## Capturing a signed-in dashboard (Claude in Chrome)
- Use the user's own signed-in Chrome. **Look and scroll only.** Don't click Save, Set up, Proceed or anything that changes settings, and never type credentials.
- Prefer the Dodo docs page for a feature if the live screen would need a click that changes something.
- Crop out personal data (name, email, IP, phone) before it goes into a video.
- Paint out the cursor if it's in the shot.

## Paid generation (Higgsfield)
- `higgsfield account status` shows credits. Estimate with `higgsfield generate cost <model> ...`.
- State the cost in the plan, and get approval before spending.
