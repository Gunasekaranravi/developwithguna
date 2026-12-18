# guna-split-reel: edit any face-cam video like the AI Wrapped reel

A Claude Code skill for **@develop.with.guna**. You give it a raw talking-head video, and you get back a finished vertical reel in the same style as the AI Wrapped reel:

- **Top 40%:** the real screens you talk about, changing on your words. That means screen recordings, screenshots where a cursor moves to and **clicks the exact option**, story cards, and the brand's own footage.
- **Bottom 60%:** you, from your hair down to your shoulders.
- **On the seam:** captions of 1–3 words per beat, with keywords in yellow.
- **Ending:** "Want the link?", a comment box typing your keyword, and an "I'll DM you the link" pill.
- **Audio:** your voice, mastered to −14 LUFS.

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
> /guna-split-reel edit this video like the Wrapped reel

### 3. Claude analyses, then checks with you before editing anything
It reads the whole video first: length and framing, the full transcript with word timings, the steps you explain, the comment keyword, and anything private on screen. Then it shows you a **brief**, one row per beat:

| Time | What you say | What shows on top | Source | Status |
|---|---|---|---|---|

Answer its one round of questions:
- **Fix the transcript:** correct any wrong words (for example "rap" → WRAPPED).
- **Send each screen it marks "need from you":** a screen recording or a screenshot, plus the button it should click. On desktop it can capture the pages from your signed-in Chrome instead (look only, never pressing anything).
- **Brand footage:** OK it, or say no. It uses the brand's official media kit and adds a credit.
- **Result cards:** pick which ones to show at the end.
- **Comment keyword and DM line:** spelled exactly.
- **SFX and trimming:** whether to add SFX and trim dead air, plus the output name.

It verifies every file and every click position before it starts editing, and waits for your **go**.

### 4. You get the reel
`<name>.mp4` (1080×1920). For changes, just say what and where ("at 12 s click Export instead"). Each change comes back as a new file (`-v2`, `-v3`, …), and your raw video is never touched.

## What to prepare
| Need | Tip |
|---|---|
| Raw face-cam video, vertical | Leave a little room above your head. The frame shows down to your shoulders |
| A screen recording or screenshot for each step you explain | Recordings are best when movement explains the step; a screenshot is enough for one click |
| Result or story images (optional) | Shown three at a time when you say "you'll get all this" |
| Your comment keyword | Said at the end ("comment WRAPPED") |

**On your phone:**
- Put the video and recordings in a **private** repo of yours (not this one), or attach them in the chat. GitHub uploads cap at 25 MB, so export a smaller copy if needed.
- Claude commits the finished MP4 to a branch there, and you download it from the GitHub app.
- Your SFX library lives on your Mac, so phone edits come without SFX unless you upload the sounds.

## Requirements
Node 20+ (`npx hyperframes` installs itself), ffmpeg and Python 3. Claude in Chrome is optional, for capturing real pages on desktop.

## What's in this repo
```
.claude-plugin/marketplace.json                     install entry
plugins/develop-with-guna/skills/guna-split-reel/
  SKILL.md             the full flow: analyse → brief and verify → edit → check → render
  scripts/split_reel.py   builds the reel from one reel.json (scenes, clicks, captions, SFX)
  reel.example.json       the AI Wrapped reel itself, as a working example
```
