---
name: guna-split-reel
description: Edit a raw talking-head video into a vertical 1080×1920 split-screen reel for @develop.with.guna in the locked light editorial style (xQc AI-game reel, Dec 2026). The top 40% is an off-white page with real screens and b-roll in white rounded cards, timed to the words, and animated cards with black Inter headlines and one red serif italic word; the bottom 60% shows the speaker down to the shoulders, captions sit on the seam, and it ends with a Follow card or a comment-keyword CTA using Guna's own profile photo. No SFX (Guna adds them). Also makes the reel cover and the Instagram caption. Before editing, it analyses the whole video and verifies every input with the user. Use whenever Guna sends a face-cam video and says "edit this video", "edit like the xQc video", "edit like the Wrapped video", "split screen", "tutorial reel", "how-to reel" or "/guna-split-reel", including from the Claude mobile app or Claude Code on the web.
---

# develop.with.guna split-screen reel

Turn a raw face-cam video into a reel that looks like the **xQc AI-game reel** (Dec 2026). Its full config is `reel.example.json` in this folder, and `examples/xqc_cards_example.py` draws its animated cards.

The skill runs in three phases: **analyse → verify with the user → edit**. Never start editing before phase 2 is signed off.

## The look (locked: don't ask)
- **40/60 split.** Screens take the top 768 px; the face takes the bottom 1152 px, framed from just above the hair down to the shoulders. (A 50/50 split that showed only the head was rejected.)
- **Captions on the seam: unchanged.** A cyan seam line (#00E5FF) with captions centred on it, 1–3 words per beat, white with a black outline, and the keywords in yellow (#F5FF4A). Guna said to keep the captions exactly like this; the new style below applies only to the top half.
- **Top half: light editorial page.** Off-white #F8F8F8, white rounded cards with soft shadows, navy #13234A for buttons and number badges.
  - **Headlines:** Inter Black, tight tracking, black #0E0E12, with **one** word in Instrument Serif Italic in pure red **#FF0000** (not maroon), e.g. "Can it *scale*?", "Roadmap + *resources*". In reel.json titles and crumbs, `*word*` makes that word red serif.
  - **Labels:** small spaced uppercase JetBrains Mono, with a navy number chip for steps ("01 SCALABILITY").
  - **B-roll and footage** sit inside a white rounded card on the page (`video` scenes do this by default), with a small mono label above and a grey "CLIP: <source>" credit below. Screenshots, sites, recordings and result cards also sit on the page in white frames.
  - **Animated explainer cards** (concepts, comparisons, counters, checklists) are drawn with `scripts/guna_style.py`.
- **Screens follow the words.** Each scene and each click lands on the word that names it.
- **Screenshots are never zoomed.** A dark cursor glides to the exact button or option and clicks it (press + red ripple).
- **Screen recordings** play muted, trimmed so the action lands on the word, with clicks overlaid if no tap shows.
- **Real sources only.** Use the real app screens, the real email, the real website and the brand's official footage. Never draw a fake stand-in UI.
- **No extra text on the speaker's intro lines or on cutaways.** No coloured tags like "xQc · streamer", and no joke or meme text (like "LIKE THIS 😂") burned onto a funny clip. If a moment deserves a funny line, give Guna 6–10 text options (English and Tanglish) to add in their own editor.
- **Cutaways:** a funny or key moment from the b-roll can play full screen for 2–3 s with its own audio (`overlay` scene) while the face freezes; build the face track with the freeze and the clip's audio spliced in.
- **Endings** (light cards, both use Guna's own profile photo from `assets/avatar.jpg`, never a letter):
  - **Follow:** "Roadmap + *resources*" over a profile card for develop.with.guna; the cursor clicks the navy **Follow** on the word "follow" and it flips to "Following ✓".
  - **Comment keyword:** a title like "Craziest AI *prompt?*", a comment box typing the keyword with a red "Post", then a navy pill ("Comment it 👇" or "I'll DM you the link 📩").
- **Audio:** the speaker's own voice (plus a cutaway's own clip audio), mastered to −14 LUFS. **No SFX and no music:** Guna adds those in their external editor. Leave `"sfx": []`.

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
   - an **animated card** (guna_style) for a concept, a list, a number or a comparison;
   - a **recording** when motion explains it;
   - a **screen** (screenshot + click) when one click does;
   - a **site** for a website;
   - a **card** for result or story cards;
   - a **video** for official brand footage or a creator's clip (in a white card);
   - an **overlay** cutaway for one funny or key moment, full screen;
   - a **row** for "you'll get all this";
   - the **follow** card or the **cta** comment box for the ending.
6. **CTA:** does the speaker ask to follow, to comment a keyword, or both? Note the exact words and times ("follow pannunga" → follow card; "comment pannunga" → comment box).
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
5. **Ending:** Follow card, comment keyword, or both? The keyword and pill line, spelled exactly.
6. **Script:** if Guna has the script written down, ask them to paste it. Matching a script to word times takes minutes; transcribing Tamil accurately on a cloud CPU takes about an hour.
7. **Trim** the dead air at the start or end? And the output name.
Don't ask about SFX: there are none.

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
6. **Cover:** once the reel is approved, offer a cover. Suggest 5–8 hooks of 3–5 words (English first, a few Tanglish), then build the chosen one:
   ```bash
   ffmpeg -ss <t> -i inputs/raw.mp4 -frames:v 1 face.png      # an expressive frame of the speaker
   ffmpeg -ss <t> -i inputs/clip.mp4 -frames:v 1 clip.png     # the most surprising b-roll moment
   python3 <this skill>/scripts/make_cover.py --face face.png --clip clip.png --lines "HE BUILT|A GAME BY" \
       --accent talking --emoji 🎮 --chip "xQc × AI" --label "NO CODE. JUST TALKING." --pill "Live on stream" --out <slug>-cover.png
   ```
   Look at `<slug>-cover-grid.png` (the profile-grid crop): the headline, clip and face must all be inside it. Send the cover PNG.
7. **Instagram caption** (when asked): Tanglish, the hook line first, the key points as short numbered lines, then "follow pannunga 👉 @develop.with.guna" and the comment ask, 8–13 hashtags, plus a short version. Credit any creator's clip ("🎥 Clip: <name>").

## reel.json
```jsonc
{
  "face": "inputs/face.mp4", "duration": 74.5, "face_offset": -390, "face_media_start": 0,
  // optional overrides; by default the skill's assets/ are used: "avatar": "inputs/avatar.jpg", "serif": "...ttf", "gsap": "...js"
  "scenes": [
    {"type": "video", "src": "inputs/clip.mp4", "media_start": 50, "start": 16.8, "end": 23.8,
       "label": "No coding background", "credit": "Clip: xQc"},                          // in a white card; "full": true fills the top half
    {"type": "overlay", "src": "inputs/insert.mp4", "start": 3.44, "end": 5.94},       // full-screen cutaway; its audio is already in face.mp4
    {"type": "video", "src": "inputs/g5.mp4", "start": 42.4, "end": 49.6, "full": true},   // an animated card from guna_style
    {"type": "screen", "img": "inputs/settings.jpg", "start": 10.2, "end": 12.5,
       "crumb": "ChatGPT › Settings › *Data controls", "click": [85, 588], "click_at": 11.84},    // click = pixel in the ORIGINAL screenshot
    {"type": "recording", "src": "inputs/export.mp4", "start": 12.5, "end": 14.3, "media_start": 3.2,
       "crumb": "Data controls › *Export data", "clicks": [{"xy": [1234, 346], "at": 13.05}]},   // muted; xy in the recording's own pixels
    {"type": "site", "img": "inputs/site.png", "url": "example.com", "start": 16.1, "end": 18.6,
       "click": [1314, 343], "click_at": 17.1, "chip": "export.zip ✓"},
    {"type": "card", "img": "inputs/cards/c01.png", "start": 2, "end": 4.3},             // 9:16 card on a blurred copy of itself
    {"type": "row", "start": 18.6, "end": 21.3, "waves": [[18.64, ["a.png", "b.png", "c.png"]], [19.95, ["d.png", "e.png", "f.png"]]]},
    {"type": "follow", "start": 66.3, "end": 71.3, "title": "Roadmap + *resources*", "handle": "develop.with.guna",
       "sub": "Coming in my next video", "follow_at": 70.34},
    {"type": "cta", "start": 71.3, "end": 74.5, "title": "Craziest AI *prompt?*", "word": "make me a game", "type_at": 72.2,
       "dm": "Comment it 👇", "dm_at": 73.6}
  ],
  "captions": [[0.0, "We've all"], [0.38, "*Wrapped"]],   // *word = keyword colour; a leading * colours the whole beat
  "caption_ends": {"8.8": 9.6},                            // hold a beat longer before a pause
  "sfx": []                                                // always empty: Guna adds SFX
}
```
- **Scenes** must cover the whole duration with no gaps.
- **Captions:** 1–3 words per beat, starting on the first word's time. Each holds until the next (at most 1.2 s); use `caption_ends` to hold one longer.
- **Animated cards:** write a small script per reel with `scripts/guna_style.py` (`intro`, `headline`, `label`, `card`, `pillc`, `check`, `write`), copying from `examples/xqc_cards_example.py`; `broll()` renders a clip in a white card if you'd rather pre-render it. Render each to `inputs/gN.mp4` (1080×768, 30 fps) and place it as a `video` scene with `"full": true`. Look at the last frame of each before building.

## On mobile (Claude app / Claude Code on the web)
The cloud session can't reach the user's Mac or Chrome:
- **Inputs:** the raw video, recordings and screenshots come in through a private working repo (not this skills repo), under `<slug>/inputs/`, or as chat attachments. GitHub's upload limit is 25 MB, so ask for a smaller export if needed.
- **Screens:** phone screen recordings and screenshots work. Find the click pixels on them yourself.
- **SFX:** none (Guna adds them).
- **Tools:** check for `ffmpeg`, Python 3 and Node 20+; on Debian/Ubuntu install with `sudo apt-get install -y ffmpeg`. `npx hyperframes` fetches itself.
- **Delivery:** send the MP4 and the cover straight into the chat (SendUserFile) and keep the project local. **Never push raw videos or reels to a public repo** (this skills repo is public); only code, if asked. Remind Guna to download the files, because the cloud session gets wiped.
- **Fonts:** Inter and JetBrains Mono come from the system (`/usr/share/fonts`); Instrument Serif and GSAP are bundled in `assets/` because the font and CDN hosts may be blocked.
