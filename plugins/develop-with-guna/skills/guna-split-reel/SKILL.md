---
name: guna-split-reel
description: Edit a raw talking-head video into a vertical 1080×1920 split-screen reel for @develop.with.guna. The top 40% shows real screens timed to the words (screen recordings of the steps, story cards, the product's own footage, settings screenshots and websites, with a cursor that moves to and clicks the exact option), the bottom 60% shows the speaker down to the shoulders, and one-beat captions sit on the seam, ending with a comment-keyword CTA. Use whenever Guna sends a face-cam video and says "edit this video", "split screen", "show the screens on top", "tutorial reel", "how-to reel", or "like the AI Wrapped reel", including from the Claude mobile app or Claude Code on the web.
---

# develop.with.guna split-screen reel

Reference reel: **AI Wrapped** (25 s, Dec 2026). Its full config is in `reel.example.json`.

Everything this skill needs is in this folder: `scripts/split_reel.py` and `reel.example.json`.

## Locked layout (don't ask again)
- **40/60 split.** Screens take the top 768 px; the face takes the bottom 1152 px, framed from above the hair down to the shoulders (`face_offset` ≈ −190, adjusted per shot). A 50/50 split showing only the head was rejected.
- **Captions on the seam.** A cyan 6 px seam with captions centred on it, 1–3 words per beat, keywords in yellow. Fix mis-heard words: "charge button" → ChatGPT, "rap" → WRAPPED, "Spotify app" → Spotify Wrapped.
- **Screenshots are never zoomed.** Each one holds still while a cursor glides to the exact option being explained and clicks it (press + ripple), landing on the spoken word.
- **Real sources only.** Use the user's real email, the real settings page, the real website and the brand's official footage. Never draw a made-up stand-in UI.
- **"You'll get all of this":** the real result cards, three at a time, popping in one after another.
- **Ending:** a comment box types the keyword, "Post" pulses, then a DM-promise pill.

## Flow
1. **Look and transcribe:**
   ```bash
   ffmpeg -i raw.mp4 -vf "fps=30/$(ffprobe -v error -show_entries format=duration -of csv=p=0 raw.mp4),scale=320:-1,tile=6x5" -frames:v 1 sheet.jpg
   ffmpeg -i raw.mp4 -vn -ac 1 -ar 16000 voice.wav && npx hyperframes transcribe voice.wav --engine parakeet --json   # word timestamps
   ```
   In a Tanglish read, the English keywords carry the timing and the Tamil words come out as junk, so work out each line's meaning from context.
2. **Ask once:** what to show for each step, and the comment keyword. Then collect the real screens:
   - **Screen recordings (best for app steps):** record the step itself (macOS ⌘⇧5, or the iPhone screen recorder) and drop it in `inputs/`. Trim it with `media_start` so the action lands on the spoken word, and add `clicks` if the recording has no visible cursor or tap.
   - **Desktop with Claude in Chrome:** open the real pages in the user's signed-in browser and only look and scroll. Never press Export, Save, Delete or similar. Screenshot them, and use the Gmail connector to find a specific email.
   - **Website as the subject:** `npx hyperframes capture <url> --json` (its `capture/screenshots/`).
   - **Brand footage** (for example, Spotify's Wrapped animation): prefer the brand's newsroom media kit over YouTube rips. Tell the user the kit's usage terms, get a yes before downloading (filename, source, size), and add a small "Footage: <brand>" credit.
   - **Privacy:** crop out the user's email address and any download links or tokens before they go in the video.
3. **Write `reel.json`** next to an `inputs/` folder (format below). Start every scene and every click on the spoken keyword's timestamp.
4. **Build:** `python3 <skill>/scripts/split_reel.py reel.json comp`
5. **Check:** `cd comp && npx hyperframes check --json` must have no errors. Then `npx hyperframes snapshot --at <t>` at each click and each card change, tiled into one sheet, and look at it:
   - Does the cursor tip sit on the button?
   - Is anything outside the top 768 px?
   - Can every caption be read?
6. **Render and master:**
   ```bash
   npx hyperframes render --output raw.mp4
   ffmpeg -y -i raw.mp4 -c:v copy -af loudnorm=I=-14:TP=-1.5:LRA=11 -c:a aac -b:a 192k ../<slug>.mp4
   ```
   Send the MP4. For changes, edit `reel.json` and re-run steps 4–6, saving the result as `<slug>-v2.mp4` and so on. Never overwrite the user's raw video.

## reel.json
```jsonc
{
  "face": "inputs/raw.mp4", "duration": 25.0, "face_offset": -190,
  "accent": "#00E5FF", "keyword_color": "#F5FF4A", "avatar_letter": "G",
  "scenes": [
    {"type": "video",  "src": "inputs/brand.mp4", "start": 0, "end": 2, "tag": "Spotify Wrapped", "tag_bg": "#1ED760", "credit": "Footage: Spotify"},
    {"type": "card",   "img": "inputs/cards/c01.png", "start": 2, "end": 4.3},            // 9:16 card, blurred bg made for you; <0.5 s = quick flick
    {"type": "recording", "src": "inputs/export.mp4", "start": 12.5, "end": 14.3, "media_start": 3.2,
       "crumb": "Data controls › *Export data", "clicks": [{"xy": [1234, 346], "at": 13.05}]},  // screen recording, muted; xy in the recording's pixels; any number of clicks
    {"type": "screen", "img": "inputs/settings.jpg", "start": 10.2, "end": 12.5,
       "crumb": "ChatGPT › Settings › *Data controls", "click": [85, 588], "click_at": 11.84},   // click = pixel in the ORIGINAL image
    {"type": "site",   "img": "inputs/site.png", "url": "example.com", "start": 16.1, "end": 18.6,
       "click": [1314, 343], "click_at": 17.1, "chip": "export.zip ✓"},
    {"type": "row",    "start": 18.6, "end": 21.3, "waves": [[18.64, ["a.png", "b.png", "c.png"]], [19.95, ["d.png", "e.png", "f.png"]]]},
    {"type": "cta",    "start": 21.3, "end": 25, "title": "Want the link?", "word": "WRAPPED", "type_at": 22.9, "dm": "I'll DM you the link 📩", "dm_at": 23.95}
  ],
  "captions": [[0.0, "There's a"], [0.38, "*Wrapped"]],   // *word = keyword colour; a leading * colours the whole beat
  "caption_ends": {"8.8": 9.6},                            // hold a beat longer before a pause
  "sfx": [{"file": "inputs/sfx/pop.mp3", "at": 4.3, "onset": 0.13, "vol": 0.45}]
}
```
- **`click` coordinates:** read them off the original screenshot (crop it and look). Aim for the centre of the button or label.
- **Recording vs screenshot:** use a recording when the motion explains the step (scrolling to an option, a page loading, a toggle flipping) and a screenshot when one click is enough. Recordings play muted; the voice comes from the face video.
- **SFX:** use only files the user sorted into `Movies/Assets/SFX/animation/<NN type>/`. Pop-in goes on card changes, slide-whoosh on scene changes, and a cork or drop when a file lands. If a needed folder (such as "15 Click") is empty, leave that beat silent and say so. `onset` is the silence before the hit (`ffmpeg -af silencedetect=noise=-40dB:d=0.02`).

## On mobile (Claude app / Claude Code on the web)
The cloud session can't see your Mac or your Chrome, so everything goes in through the repo:
1. Put the raw video and screenshots in `inputs/<slug>/` in a GitHub repo the session uses. GitHub's web and mobile upload is capped at 25 MB, so for a bigger video export a smaller copy first (`ffmpeg -i raw.mp4 -c:v libx264 -crf 26 -preset slow -c:a aac raw-small.mp4`), or attach it in the chat.
2. Screen-record or screenshot the steps on the phone, upload them the same way and say which button each step clicks. Claude finds the coordinates.
3. The session needs `ffmpeg`, Python 3 and Node 20+. Check with `ffmpeg -version`; on Debian/Ubuntu run `sudo apt-get install -y ffmpeg`. `npx hyperframes` fetches itself.
4. Ask Claude to commit the finished `<slug>.mp4` to `outputs/` on a branch, then download it from GitHub on the phone. Ask it not to commit the raw inputs to `main`.
