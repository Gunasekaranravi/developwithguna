# guna-split-reel: edit any face-cam video into a @develop.with.guna reel

A Claude Code skill for **@develop.with.guna**. You give it a raw talking-head video, and you get back a finished vertical reel in the locked style of the xQc AI-game reel (v3.1):

- **Top 40%:** a light editorial page (off-white, white rounded cards, black Inter headlines with one **red #FF0000 serif italic** word). The real screens, b-roll and footage you talk about sit in white cards and change on your words; screenshots get a cursor that **clicks the exact option**; concepts become animated cards.
- **Bottom 60%:** you, from your hair down to your shoulders.
- **On the seam:** captions of 1–3 words per beat, with keywords in yellow.
- **Ending:** a Follow card ("Follow" → "Following ✓") and/or a comment box typing your keyword, both with your own profile photo.
- **Audio:** your voice, mastered to −14 LUFS. **No SFX or music**: you add those in your own editor.
- **Extras:** the reel cover (1080×1920, checked against the profile-grid crop) and the Instagram caption, when you ask.

## How to use it (one-shot)

### 1. Install, once
In Claude Code (desktop, web or the Claude app):
```text
/plugin marketplace add Gunasekaranravi/developwithguna
/plugin install develop-with-guna@guna-video-skills
```
To get updates later, run `/plugin marketplace update guna-video-skills`.

### 2. Start
Attach or point to your raw video and say:
> /guna-split-reel edit this video

### 3. Claude analyses, then checks with you before editing anything
It reads the whole video first: length and framing, the full transcript with word timings, the steps you explain, the comment keyword, and anything private on screen. Then it shows you a **brief**, one row per beat:

| Time | What you say | What shows on top | Source | Status |
|---|---|---|---|---|

Answer its one round of questions:
- **Fix the transcript:** correct any wrong words (for example "rap" → WRAPPED).
- **Send each screen it marks "need from you":** a screen recording or a screenshot, plus the button it should click. On desktop it can capture the pages from your signed-in Chrome instead (look only, never pressing anything).
- **Brand footage:** OK it, or say no. It uses the brand's official media kit and adds a credit.
- **Result cards:** pick which ones to show at the end.
- **Ending:** Follow card, comment keyword or both, spelled exactly.
- **Script:** paste it if you have it written down; it saves about an hour of Tamil transcription.
- **Trimming:** whether to trim dead air, plus the output name.

It verifies every file and every click position before it starts editing, and waits for your **go**.

### 4. You get the reel
`<name>.mp4` (1080×1920), then the cover if you want one. For changes, just say what and where ("at 12 s click Export instead"). Each change comes back as a new file (`-v2`, `-v3`, …), and your raw video is never touched.

## What to prepare
| Need | Tip |
|---|---|
| Raw face-cam video, vertical | Leave a little room above your head. The frame shows down to your shoulders |
| A screen recording or screenshot for each step you explain | Recordings are best when movement explains the step; a screenshot is enough for one click |
| Result or story images (optional) | Shown three at a time when you say "you'll get all this" |
| Your comment keyword | Said at the end ("comment WRAPPED") |

**On your phone:**
- Attach the video and clips in the chat (export trimmed videos at 1080p, 30 fps to keep them small). Never put them in this repo: it's public.
- Claude sends the finished MP4 and cover back in the chat. Download them, because the cloud session gets wiped.

## Requirements
Node 20+ (`npx hyperframes` installs itself), ffmpeg and Python 3. Claude in Chrome is optional, for capturing real pages on desktop.

## What's in this repo
```
.claude-plugin/marketplace.json                     install entry
plugins/develop-with-guna/skills/guna-split-reel/
  SKILL.md             the full flow: analyse → brief and verify → edit → check → render
  scripts/split_reel.py   builds the reel from one reel.json (scenes, clicks, captions, endings)
  scripts/guna_style.py   draws the animated cards and white-card b-roll in the locked style
  scripts/make_cover.py   the reel cover
  assets/                 your profile photo, Instrument Serif (SIL OFL) and a local GSAP
  examples/xqc_cards_example.py   the xQc reel's 8 animated cards
  reel.example.json       the xQc AI-game reel itself, as a working example
```
