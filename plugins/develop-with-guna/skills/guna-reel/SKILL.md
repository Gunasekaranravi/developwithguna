---
name: guna-reel
description: Make a vertical 1080×1920 motion-graphics reel for the @develop.with.guna channel from a Tanglish (Tamil + English) voiceover — scenes timed to the English keywords, a per-video colour theme, real product pages and logos as individual tiles, tweet cards, an Instagram follow / comment-CTA ending — plus English one-word captions and patch clips for re-recorded lines. Use whenever Guna (or a teammate) sends a reel voiceover mp3, says "/brag" for a reel, "make a reel for develop with guna", "use only this audio", "red/blue/white theme", "tweet animation", "follow animation at the end", or asks for a single-word SRT for a reel.
---

# develop.with.guna reel

Past reels in this format: Zoho Catalyst (61 s, red/blue/white), career-ops (tweet + follow ending), AI bill shock.

`KIT` = this skill's folder + `/../../shared`. Read `KIT/channel-style.md`, `KIT/workflow.md` and `KIT/gotchas.md` first.

## 1. Inputs
- **The voiceover MP3.** Use **only the audio** the user gives. If a raw video exists, don't use its footage unless asked ("Don't use that real short video, use only that audio I give").
- **Theme colours,** if given. Otherwise propose two from the product.
- **The product URL** (for real captures) and any tweet or Instagram links.

## 2. Transcribe a Tanglish voice
```bash
bash $KIT/scripts/transcribe.sh research/voice.mp3        # English keywords come out with good timestamps
bash $KIT/scripts/transcribe.sh research/seg.wav 12        # boosted short segment when a part is unclear
```
- Parakeet writes Tamil words as junk ("Ningi", "panalong", "Catless"). Ignore those, and keep the **English keyword timestamps** ("project", "hosting", "authentication", "deployment", "Catalyst", "agent skill", "MCP", "student", "$250", "comment").
- Work out each line's meaning from the keywords plus context. If the user has a script (the guna-script skill writes them), use its clean English lines for on-screen text.

## 3. Plan, then wait
Write `brag-plan.md` (`workflow.md` §2). A scene starts on each keyword. Typical arc for a tool reel:

| Beat | On screen |
|---|---|
| Hook (0–6 s) | Relatable pain made visual: a browser on `localhost:3000` with "✓ works on my machine", and a stripe "ONLY ON YOUR LAPTOP" |
| The ask | The needed things as **centred pills** that pop in on each word (Hosting · Authentication · Deployment · Backend). No header text |
| Problem | Two progress cards: "Building the app 100% ✓" vs "localhost → real users 18% STUCK", plus blocker chips |
| Tool chaos | A 3×3 grid of **real tool logos** with price tags, adding up to "−$251/mo", plus a clock |
| Reveal | Only the product logo, centred, with a ring burst. No extra text |
| What it is | Build · Deploy · Scale blocks, centred and bigger. No top text, no unreadable screenshot |
| Agents/MCP | Real agent logos (Claude, Cursor, Codex, Copilot, Gemini) as tiles in a ring around the product hub, MCP cables drawing in with dots flowing, then a terminal "deploy my app → ✓ live" |
| Who it's for | Audience pills, then "your ideas → real users" |
| Offer | Real offer cards. If there are separate sign-up paths, show both pages side by side with arrows |
| CTA | A comment box typing the keyword, a "🔗 link in bio" chip, the follow card and the handle |

## 4. Build
```bash
bash $KIT/scripts/new_project.sh Output/<slug> vertical research/voice.mp3 <sfx_dir>
python3 $KIT/scripts/logos.py Output/<slug>/composition/assets/img claude cursor openai githubcopilot googlegemini vercel firebase supabase auth0
npx hyperframes capture https://<product>/ --json   # real hero / pricing / students page screenshots
```
- Set the theme colours in `:root` and use them consistently: colour A = problem / before, colour B = product / after.
- Generate repeated layouts (tiles, rings, pods) in `build.py`. Ring positions: `x = cx + r·cos(θ)`, `y = cy + r·sin(θ)`, with cables as SVG `<line>`s drawn with `ln()`.
- **Price tags or claims about third-party tools** must be real list prices. Say they're approximate in the delivery note.

## 5. Check, render, deliver
`check.sh` → `snap.sh` (6–9 scene mid-points, 1080×1920 tiles at 360×640) → `render.sh <composition> <hook_time> -14`.

Deliver `brag.mp4`, `brag-sfx-only.mp4`, `brag.jpg` and `share-copy.txt` (Instagram caption, with the comment keyword). Then: "give me the time or scene for changes".

## 6. Captions: English, one word per cue
```bash
python3 $KIT/scripts/srt_tools.py oneword phrases.txt Output/<slug>/<name>_single_word.srt
```
- Write `phrases.txt` from the meaning of each line, anchoring English words to their timestamps (`Hosting@6.24`).
- The output is UTF-8 BOM + CRLF.
- Tell the user which lines are translated and should be skimmed.

## 7. Patches (re-recorded lines)
When the user re-records a line (often because a brand asked for a wording change):
1. Write the new Tanglish line first (with English meaning and a short version) and wait.
2. When the audio arrives, run `python3 $KIT/scripts/audio_diff.py old.mp3 new.mp3` to find the new part. A take appended at the end of the file is the corrected one.
3. Build **only that part** as a drop-in clip in the same style.
4. Deliver `patch-<name>.mp4` + `-sfx-only`, keeping old versions in `v1-old/`, with the start time and how far to shift the rest in Premiere.
