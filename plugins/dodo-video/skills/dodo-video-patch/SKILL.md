---
name: dodo-video-patch
description: Patch an already-delivered video after the speaker re-records part of the voiceover — find exactly where the new audio differs from the old one, animate ONLY that part in the same style, and hand back a drop-in clip plus Premiere cut points. Use whenever the user sends a "patch audio", "re-recorded line", "corrected sentence", "replace only this part", "I'll extend it in Premiere", or a brand asks for a wording change in a finished video (e.g. "students must sign up via the Students page").
---

# Video patch (re-recorded line → drop-in clip)

`KIT` = this skill's folder + `/../../shared`. Read `KIT/gotchas.md`.

The user edits in Premiere and only wants the changed part. **Don't re-render the whole video unless they ask.**

## 1. When the request is a wording change from a brand
Before any audio exists:
- Find the current line in the transcript and say what's being changed.
- Check the facts on the real site (e.g. capture `catalyst.zoho.com/students` and the main page).
- Write the replacement line in the speaker's language (Tanglish for Guna: `Students-ku idhu completely free — aana Students page vazhiya sign up pannaa dhaan…`), with an English meaning and a shorter alternative.
- Describe the on-screen change, and offer two visual options when the brand rule is about **two paths** (A: side-by-side real pages with arrows, B: a yes/no fork).
- **Don't touch the video until the user approves.** If they ask "should we add a voiceover?", recommend yes when the message is easy to miss without it.

## 2. Locate the patch in the new audio
```bash
python3 $KIT/scripts/audio_diff.py OLD_voice.mp3 NEW_patch.mp3
bash $KIT/scripts/transcribe.sh <segment.wav> 12      # transcribe just the new part, boosted
```
- `audio_diff.py` reports how far the files match, where the old audio resumes (and the shift), and any **extra take** appended at the end.
- A patch file is often the old voice + the new line spliced in, or the old voice + **the corrected take at the very end**. When a later file adds a take at the end, that take is the one the user wants.
- Write down the new part's start and end in the new file, plus word timestamps for its keywords.

## 3. Build the patch clip
- Copy the original project's look: same size, background, fonts, cards and colours. Start from its `template.html` so the clip matches.
- **Clip time 0** = a little before the new speech (e.g. `cat_v2.mp3` 66.2 s). Cut the voice to that window: `ffmpeg -ss <start> -t <len> -i new.mp3 assets/audio/voice.mp3`. Length = speech + ~0.5 s hold.
- Restate the scene's heading so the clip stands alone, then animate the new message on its keywords. **The two-path layout** (students vs everyone else) was:
  - two offer cards (red FREE "sign up via the **Students page**", blue $250 "sign up on the **main page**");
  - the real Students page in a browser frame with the URL bar, with a cursor tapping START BUILDING and a red tag "students → Students page";
  - on "student illa-na", it shrinks to the left, and the real main page slides in on the right;
  - the cursor taps START FREE TRIAL, a blue tag "everyone else → main page" appears, and $0 counts up to $250;
  - arrows join each card to its page.
- Every tap ring and cursor `fromTo` needs `immediateRender: false`, otherwise rings appear at t=0.

## 4. Render and hand over
```bash
cd <patch>/composition && python3 scripts/build.py && npx hyperframes render --output ../raw-v.mp4
NOVOICE=1 python3 scripts/build.py && npx hyperframes render --output ../raw-s.mp4
```
- **Encode:** `patch-<name>.mp4` (voice + SFX) and `patch-<name>-sfx-only.mp4`. Keep the voice level **as recorded** (no loudnorm) so it matches the user's timeline.
- **Replace, don't add:** when replacing an earlier patch, keep the old files in `v1-old/` and write the new ones under the same names.
- **Tell the user:**
  - where the new part is in their audio file;
  - where the clip goes (e.g. "starts at 46.9 s; put the rest of the old video at +1.8 s");
  - whether an old line now repeats the new one ("trim the old '$250… offering' line");
  - the level difference if the new take is quieter.
