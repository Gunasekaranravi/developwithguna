---
name: dodo-founder-video
description: Make a 16:9 Dodo founder / story video from a voiceover — light Dodo kit, seamless camera transitions, the founder's real tweet recreated, live dashboard captures, and optional Higgsfield character shots of the founder generated from a character sheet (room, laptop, night). Use whenever someone sends a founder voiceover (Ayush-style "here's what we learned", security lessons, tech-stack advice, X/LinkedIn video posts) and wants a landscape video, says "same animation with seamless transitions", gives a tweet link, or attaches a character sheet and asks for "him working on a laptop" — even if they just say /brag with an mp3.
---

# Dodo founder video (16:9, story-led)

The format of the "Don't be the easiest target" (X2) and "Stop debating your tech stack" (Nov 30) videos: 90–120 s, 1920×1080, mist grid background, one idea per scene, flowing like one camera move.

`KIT` = this skill's folder + `/../../shared`. Read `KIT/house-style.md`, `KIT/workflow.md` and `KIT/gotchas.md`.

## 1. Inputs
- The voiceover MP3, and the script if the user has it (on-screen text follows the script, timing follows the audio).
- **A tweet link** if the voice says "I posted a tweet". Open it in the user's Chrome (Claude in Chrome), read the text, date, views, replies and likes, and grab the avatar URL (`profile_images/..._400x400.jpg`). Recreate the post in X's light UI: avatar, name, blue check, handle, X logo, text, `7:03 PM · Nov 22, 2026 · 1,684 Views`, and a reply/repost/like row with the real numbers. Leave a count blank if it isn't visible. Highlight the key line **word by word** (one `.hl` span per word) as it's read.
- **A character sheet** if the user wants the founder on screen (see section 4).
- **Dashboard features** (passkeys, 2FA, invoices…): capture them from the user's signed-in Chrome, look only (`workflow.md`), or from the Dodo docs.

## 2. Plan
As in `workflow.md`. Notes for this format:
- **Hook:** the topic word slammed with the lime box, with real news headline cards behind it (outlet name + the real headline). Find them with a web search, and cite the sources in the share copy.
- **Numbered advice:** a small persistent **checklist card** in the top-right that ticks as each point lands, so the 3–4 tips stay readable.
- **Every claim about Dodo comes from the voice or the docs.** Label illustrative numbers (regions, user counts) as illustrative when you deliver.
- **Ending:** the one-line takeaway, then the Dodo logo end card (~1.5 s hold).

## 3. Build
```bash
bash $KIT/scripts/new_project.sh Output/<slug> landscape research/voice.mp3 <sfx_dir>
python3 $KIT/scripts/logos.py Output/<slug>/composition/assets/img postgresql mongodb framer rust kubernetes github
```
Patterns that worked:
- **Chains and diagrams:** attacker → Fireworks AI → Notion → customers, with a red pulse travelling along the links and a "breached" stamp.
- **Timeline ruler:** "6 months" lit lime and "5 years" in red. Don't add an extra "not 5 years" card; the user removed it.
- **Architecture:** a "million-user" architecture map, left-aligned, that collapses next to a "users: 0" card.
- **Growth:** a staircase of infra steps lighting up one by one, then fading in (not dropping) "day one" blocks.
- **Close:** three lime-tick lines, with the user-growth stack and counter **under** them on the left.

## 4. Character shots with Higgsfield (optional)
For "show him working on a laptop in his room" over a part of the voice:
1. `higgsfield account status`, then check the cost with `higgsfield generate cost nano_banana_pro ...` and `higgsfield generate cost seedance_2_5 --duration 4 --resolution 1080p --generate_audio false ...`. Put the total in the plan (2 keyframes + 2 × 4 s ≈ 132 credits) and wait for approval.
2. **Keyframes** (`nano_banana_pro`, `--image-references character-sheet.png --aspect_ratio 16:9 --resolution 2k`). The prompt restates the sheet: hair, beard, glasses, earring, clothes, flat 2D cel-shaded style, warm lamp and rainy city window, "No text, no logos". Make one wide shot at the desk and one over-the-shoulder shot with a **plain blank white laptop screen** (that white screen becomes the transition).
3. **Animate:** `seedance_2_5 --mode omni_reference --start-image kfX.png --duration 4 --resolution 1080p --generate_audio false`. Use a gentle push-in and typing, and say "keep the exact style, no new objects, no text, no cuts". Run both in the background with `--wait --json`.
4. **Into the composition:**
   - Trim A to the beat. Retime B with `setpts` if it must cover a longer stretch, and re-encode both to 30 fps.
   - The previous scene's small card grows into the full-frame video (CSS full size, `scale` 0.33 → 1).
   - Motion-graphics cards pop in beside him on keywords (Framer + waitlist form, Rust code card, "1 server"). Keep them off his face.
   - Leave the scene by zooming `scale` → 3.4 into the laptop screen with the transform-origin on the screen, then fade a mist layer to white. The next scene starts on that white.
5. **Deliver the raw clips and keyframes too** (`higgsfield-clips/`).

## 5. Check, render, deliver
Follow `workflow.md`: `render.sh ... <poster_time> -15`. Deliver both MP4s, the poster, the share copy and the Higgsfield clips. The share copy gets the real numbers and sources.

## 6. Editable link (if asked)
`npx hyperframes publish -y <composition>` needs a HeyGen sign-in. The user runs `npx hyperframes auth login` themselves (Claude never signs in), then you publish.
