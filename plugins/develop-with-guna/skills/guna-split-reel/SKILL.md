---
name: guna-split-reel
description: Edit a raw talking-head video into a vertical 1080×1920 split-screen reel for @develop.with.guna, exactly like the AI Wrapped reel. The top 40% shows real screens timed to the words (screen recordings, screenshots with a cursor that moves to and clicks the exact option, story cards, the brand's own footage), the bottom 60% shows the speaker down to the shoulders, captions sit on the seam, and it ends with a comment-keyword CTA. Before editing, it analyses the whole video and verifies every input with the user. Use whenever Guna sends a face-cam video and says "edit this video", "edit like the Wrapped video", "split screen", "tutorial reel", "how-to reel" or "/guna-split-reel", including from the Claude mobile app or Claude Code on the web.
---

# develop.with.guna split-screen reel

Turn a raw face-cam video into a reel that looks like the **AI Wrapped reel** (Dec 2026). Its full config is `reel.example.json` in this folder.

The skill runs in three phases: **analyse → verify with the user → edit**. Never start editing before phase 2 is signed off.

## The look (locked: don't ask)
- **40/60 split.** Screens take the top 768 px; the face takes the bottom 1152 px, framed from just above the hair down to the shoulders. (A 50/50 split that showed only the head was rejected.)
- **Captions on the seam.** A cyan seam line (#00E5FF) with captions centred on it, 1–3 words per beat, white with a black outline, and the keywords in yellow (#F5FF4A).
- **Screens follow the words.** Each scene and each click lands on the word that names it.
- **Screenshots are never zoomed.** A white cursor glides to the exact button or option and clicks it (press + cyan ripple).
- **Screen recordings** play muted, trimmed so the action lands on the word, with clicks overlaid if no tap shows.
- **Real sources only.** Use the real app screens, the real email, the real website and the brand's official footage. Never draw a fake stand-in UI.
- **"You'll get all of this":** the real result cards, three at a time, popping in one after another.
- **Ending:** "Want the link?", a comment box typing the keyword, "Post" pulses, then an "I'll DM you the link 📩" pill.
- **Audio:** the speaker's own voice, mastered to −14 LUFS. SFX come only from the user's sorted folders (see below). No music unless asked.

---

## Phase 1: Analyse the raw video (no questions yet)
Work in a project folder: `<slug>/inputs/` for what the user gives, `<slug>/comp/` for the build.

```bash
ffprobe -v error -show_entries format=duration:stream=codec_type,width,height,r_frame_rate -of compact inputs/raw.mp4
ffmpeg -i inputs/raw.mp4 -vf "fps=30/$(ffprobe -v error -show_entries format=duration -of csv=p=0 inputs/raw.mp4),scale=320:-1,drawtext=text='%{pts\:hms}':fontcolor=yellow:fontsize=16:box=1:boxcolor=black,tile=6x5" -frames:v 1 sheet.jpg
ffmpeg -i inputs/raw.mp4 -vn -ac 1 -ar 16000 voice.wav && npx hyperframes transcribe voice.wav --engine parakeet --json
ffmpeg -i inputs/raw.mp4 -af silencedetect=noise=-35dB:d=0.4 -f null - 2>&1 | grep silence_
```

From these, work out:
1. **Technical:** duration, resolution and orientation (must be 9:16, or say how it will be cropped), fps, whether there's audio, and dead air at the start or end.
2. **Framing:** where the head and shoulders sit. Pick a `face_offset` so the 1152 px window runs from above the hair to the shoulders, and check it on a still.
3. **Words:** the clean transcript with word times.
   - In a Tanglish read, the English keywords carry the timing; work out the meaning from context.
   - List the mis-heard words (for example, "charge button" → ChatGPT, "rap" → WRAPPED, "Spotify app" → Spotify Wrapped).
4. **Beats:** split the talk into beats: hook, what it is, the steps (each "go to / click / open / export / upload"), the result, and the CTA. For each beat note its start time and keyword.
5. **What each beat needs on top:** for each beat decide the best source:
   - a **recording** when motion explains it;
   - a **screen** (screenshot + click) when one click does;
   - a **site** for a website;
   - a **card** for result or story cards;
   - a **video** for official brand footage;
   - a **row** for "you'll get all this";
   - the **cta** for the ending.
6. **CTA:** the comment keyword the speaker says (it's often mis-heard) and the promise ("I'll send it to you").
7. **Privacy risks:** emails, names, tokens and download links that would show in the screens.

## Phase 2: Brief and verify (one round, before any editing)
Write `brief.md` and show it to the user as one table plus a short checklist:

| # | Time | What you say (clean) | Top half | Source | Status |
|---|---|---|---|---|---|
| 1 | 0.0–2.0 | "There's a Spotify Wrapped for ChatGPT" | Spotify's Wrapped animation + "Spotify Wrapped" tag | brand footage (media kit) | need your OK to download |
| 2 | 10.2–12.5 | "Click ChatGPT → Data controls" | Settings page, cursor clicks **Data controls** | screenshot or recording | **need from you** |

Then ask, in a single message (use AskUserQuestion for the choices, free text for files):
1. **Transcript:** are these clean lines and corrected words right?
2. **Each "need" row:** send the screen recording or screenshot, and say which button gets clicked. On desktop, offer to capture it yourself in their signed-in Chrome (look and scroll only, never press Export, Save, Delete or similar). For an email, use the Gmail connector to find it.
3. **Brand footage:** name the source. Prefer the brand's newsroom media kit over YouTube, and state the kit's usage terms, the filename and the size. Download only on a yes, and add a "Footage: <brand>" credit.
4. **Result cards:** which images to show for "you'll get all this" (6 is a good number: two rows of 3).
5. **CTA keyword and DM line**, spelled exactly.
6. **SFX:** is the sorted SFX folder available (desktop: `Movies/Assets/SFX/animation/`)? If not, the reel has no SFX.
7. **Trim** the dead air at the start or end? And the output name.

**Verify every input before building:**
- **Files:** each one opens (`ffprobe`). Screenshots are sharp enough (at least 800 px wide). Each recording is long enough for its beat.
- **Clicks:** crop the screenshot or recording frame around each click target and look at it, so you know the exact pixel the cursor should land on.
- **Privacy:** crop out the user's email address, names and links before anything goes in the video.
- **Gaps:** if anything is still missing, list it and wait. Only build when every row says "ready" and the user says go.

## Phase 3: Edit
1. **`reel.json`:** write it in the project folder (format below). Scene starts, clicks and captions go on the word times from phase 1.
2. **Build:** `python3 <this skill>/scripts/split_reel.py reel.json comp`
3. **Check:** `cd comp && npx hyperframes check --json` must have zero errors. Then run `npx hyperframes snapshot --at <t>` at every click, every card change and the CTA, tile the stills into one sheet and look at it:
   - Does the cursor tip sit on the right button?
   - Is nothing spilling outside the top 768 px?
   - Can every caption be read?
   - Are the shoulders visible?
4. **Render and master:**
   ```bash
   npx hyperframes render --output raw.mp4
   ffmpeg -y -i raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k ../<slug>.mp4
   ```
5. **Deliver:** send `<slug>.mp4` with a short list of what's on screen at each beat. For changes, edit `reel.json`, re-run steps 2–4 and save the result as `<slug>-v2.mp4`, `-v3`, and so on. Never overwrite the raw video or an earlier version.

## reel.json
```jsonc
{
  "face": "inputs/raw.mp4", "duration": 25.0, "face_offset": -190, "face_media_start": 0,
  "accent": "#00E5FF", "keyword_color": "#F5FF4A", "avatar_letter": "G",
  "scenes": [
    {"type": "video", "src": "inputs/brand.mp4", "start": 0, "end": 2, "tag": "Spotify Wrapped", "tag_bg": "#1ED760", "credit": "Footage: Spotify"},
    {"type": "card", "img": "inputs/cards/c01.png", "start": 2, "end": 4.3},             // 9:16 card on a blurred copy of itself; under 0.5 s = quick flick
    {"type": "recording", "src": "inputs/export.mp4", "start": 12.5, "end": 14.3, "media_start": 3.2,
       "crumb": "Data controls › *Export data", "clicks": [{"xy": [1234, 346], "at": 13.05}]},   // muted; xy in the recording's own pixels; any number of clicks
    {"type": "screen", "img": "inputs/settings.jpg", "start": 10.2, "end": 12.5,
       "crumb": "ChatGPT › Settings › *Data controls", "click": [85, 588], "click_at": 11.84},    // click = pixel in the ORIGINAL screenshot
    {"type": "site", "img": "inputs/site.png", "url": "example.com", "start": 16.1, "end": 18.6,
       "click": [1314, 343], "click_at": 17.1, "chip": "export.zip ✓"},
    {"type": "row", "start": 18.6, "end": 21.3, "waves": [[18.64, ["a.png", "b.png", "c.png"]], [19.95, ["d.png", "e.png", "f.png"]]]},
    {"type": "cta", "start": 21.3, "end": 25, "title": "Want the link?", "word": "WRAPPED", "type_at": 22.9, "dm": "I'll DM you the link 📩", "dm_at": 23.95}
  ],
  "captions": [[0.0, "There's a"], [0.38, "*Wrapped"]],   // *word = keyword colour; a leading * colours the whole beat
  "caption_ends": {"8.8": 9.6},                            // hold a beat longer before a pause
  "sfx": [{"file": "inputs/sfx/pop.mp3", "at": 4.3, "onset": 0.13, "vol": 0.45}]
}
```
- **Scenes** must cover the whole duration with no gaps; the top half is dark wherever nothing plays.
- **Captions:** 1–3 words per beat, starting on the first word's time. Each holds until the next (at most 1.2 s); use `caption_ends` to hold one longer.
- **SFX:** use only files from the user's sorted folders (`Movies/Assets/SFX/animation/<NN type>/`):
  - "01 Pop in" goes on card changes and the DM pill;
  - "03 Slide from left" goes on scene changes;
  - a drop or cork goes where a file lands;
  - "15 Click" goes on cursor clicks.

  If a folder is empty, leave those beats silent and say so. `onset` is the silence before the hit (`ffmpeg -af silencedetect=noise=-40dB:d=0.02`).

## On mobile (Claude app / Claude Code on the web)
The cloud session can't reach the user's Mac, Chrome or SFX folder:
- **Inputs:** the raw video, recordings and screenshots come in through a private working repo (not this skills repo), under `<slug>/inputs/`, or as chat attachments. GitHub's upload limit is 25 MB, so ask for a smaller export if needed.
- **Screens:** phone screen recordings and screenshots work. Find the click pixels on them yourself.
- **SFX:** none unless they upload the few sounds they want.
- **Tools:** check for `ffmpeg`, Python 3 and Node 20+; on Debian/Ubuntu install with `sudo apt-get install -y ffmpeg`. `npx hyperframes` fetches itself.
- **Delivery:** commit `<slug>.mp4` to `outputs/` on a branch of the working repo (`git add -f` if MP4s are ignored) and give them the link.
