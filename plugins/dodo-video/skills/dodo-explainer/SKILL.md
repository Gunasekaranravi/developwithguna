---
name: dodo-explainer
description: Make a Dodo Payments motion-graphics explainer from a voiceover MP3 — the 1280×1000 white dot-grid frame (or a 1:1 square), real logos and screenshots, scenes timed to the voice, seamless transitions, plan-first. Use whenever someone sends a Dodo/Sharon voiceover and wants "an animated video", "an explainer", "motion graphics for this audio", or mentions topics like RLS, auth, refunds, MCP, security, payments concepts — even if they only drop an mp3 and say "/brag" or "make the video".
---

# Dodo explainer (voice-led, 1280×1000 dotted)

Turns a 45–95 s voiceover into a motion-graphics explainer the user can post as-is. Past videos made this way: Row-level security, AuthN vs AuthZ, Refunds (1:1), "24,000 Lovable apps, no login needed", "MCP is a USB-C port for AI".

`KIT` = this skill's folder + `/../../shared`. Read `KIT/house-style.md` and `KIT/workflow.md` before planning, and `KIT/gotchas.md` before building.

## 1. Inputs to collect
- The voiceover MP3 (required). Optional: the script the speaker read, which wins for on-screen wording.
- **Frame:** default **1280×1000 dotted** (`explainer`). Use `square` (1080×1080) when they say 1:1 or feed post. Ask only if unclear.
- **Audience:** usually non-technical. Prefer real logos, plugs and cables over code. Show code only when the topic *is* code (an RLS policy, a client file).

## 2. Plan (then wait for approval)
Transcribe, then write `brag-plan.md` as in `workflow.md`. What made these plans work:
- **One angle in a sentence:** "your anon key is public, so the database is the only door left".
- **A hook frame for the first 2 s:** a big number (`24,000+`), a slammed keyword with the lime box, or a real headline stack.
- **Each scene starts on an English keyword timestamp.** Quote those words in the storyboard table.
- **Continuity:** reuse one object through the whole video (the same `profiles` table, the same assistant card, the same plug) so scenes grow out of each other.
- **Facts:** check any number or claim in the script with a web search, and put the source on screen as a small chip ("Crissy Field × Handelsblatt · Nov 2026"). If the voice hedges ("not all were confirmed leaks"), show the hedge too.
- **Close:** a one-line takeaway with the lime word, then the Dodo logo end card (`dodo-logo-dark.svg` on white).

## 3. Build
```bash
bash $KIT/scripts/new_project.sh Output/<slug> explainer research/voice.mp3 <sfx_library_dir>
python3 $KIT/scripts/logos.py Output/<slug>/composition/assets/img supabase claude openai googlegemini hubspot slack
```
- Group related beats into one scene clip when they share objects (hook + study + caveat in scene A). Change scenes with `xf()` only when the picture really changes.
- **Patterns that worked:**
  - **Grid of app tiles:** generated in `build.py` (14×4). Some flip red, then turn orange "exposed ≠ confirmed leak".
  - **Before/after tangle:** SVG lines between N assistants and M tools, drawn with `ln()`. They collapse into one hub, with the counter going 15 → 8.
  - **Toggle card:** RLS OFF (red) → ON (blue), with the two labels crossfaded (not text swapped).
  - **Dark terminal or editor card:** code typed with a `clipPath` reveal, and a translucent lime marker under the key line.
  - **Permission dialog:** rows of ticks that get unticked on "check the permissions".
- **Sound:** a hit at 0 s and a boom on the end card only. In between: pop, click, swoosh, typing, digits, ding. ~60–90 cues for a 70–90 s video is normal.

## 4. Check, look, render, deliver
Follow `workflow.md` steps 4–5:
```bash
bash $KIT/scripts/check.sh Output/<slug>/composition
bash $KIT/scripts/snap.sh Output/<slug>/composition "<scene mid-points + last frame>" /tmp/<slug>.jpg 4 384 300
bash $KIT/scripts/render.sh Output/<slug>/composition <hook_time> -15
```
Deliver `brag.mp4`, `brag-sfx-only.mp4`, `brag.jpg` and `share-copy.txt`. List the scenes with times, and end with "give me the time or scene for changes".

## Example storyboard row (the level of detail expected)
| 5 RLS off | 33.0–43.3 | "if RLS is switched off… send any row to anyone… with that key" | An **RLS OFF** toggle flips red. A stranger's laptop sends the anon key to the `profiles` table, and every email row flies back out to "anyone". |
