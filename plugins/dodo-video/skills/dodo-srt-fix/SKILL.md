---
name: dodo-srt-fix
description: Check and correct an SRT subtitle file against its audio — spelling, misheard product names, capitals, and cues split in the wrong place — and save a "<name> corrected.srt" that keeps the original format (UTF-8 BOM, CRLF, same cue count). Also writes one-word-per-cue English captions for Tanglish/English reels and English SRTs from a script. Use whenever the user sends an .srt (with or without an mp3) and says "check the spelling", "check the words with the audio", "fix the captions", "arrange the words", "capital and small errors", "single-word subtitle", or "give me an SRT for this video".
---

# SRT check, fix and one-word captions

`KIT` = this skill's folder + `/../../shared`.

## A. Correct an existing SRT
1. **Read the SRT and transcribe the audio:**
   ```bash
   python3 $KIT/scripts/srt_tools.py show IN.srt
   bash $KIT/scripts/transcribe.sh AUDIO.mp3
   ```
   If the user pasted the script, use it for wording ("some words change while recording": the audio decides what was actually said, the script decides spelling).
2. **Compare cue by cue. Fix only real errors:**
   - **Product names and acronyms:** Supabase (not "super Bass" / "Superbase"), RLS (not "are less" / "roles"), Lovable, USB-C, MCP, Framer, Rust, Kubernetes, API, 2FA, Dodo Payments.
   - **Numbers:** "one 59,000" → 159,000; keep the speaker's rounding.
   - **Capitals:** sentence starts, proper nouns. Hyphenate compound adjectives (front-end code).
   - **Misaligned breaks:** a word that belongs to the next sentence ("with that / key roles / prevents this…"). Move the break to the real word boundary using the transcript times, and change only those cues' times.
   - Leave correct cues untouched, including their timing.
3. **Write the fixes** to a JSON (`{"9": "after scanning 159,000", "36": {"time": "00:00:42,533 --> 00:00:43,366", "text": "with that key."}}`) and apply them:
   ```bash
   python3 $KIT/scripts/srt_tools.py fix IN.srt "OUT/<name> corrected.srt" fixes.json
   ffmpeg -v error -i "OUT/<name> corrected.srt" -c:s srt -f srt - | grep -c -- "-->"   # parses, same count
   ```
4. **Where it goes:**
   - **Save location:** the project's Dodo folder (e.g. `Movies/Dodo/Sharon/<date>/input/<name> corrected.srt`), never overwriting the original. Name it "… corrected.srt" exactly.
   - **Reply:** a table of Cue | Was | Now, one line per change explaining any timing moves, and the **exact path**.

## B. One-word-per-cue captions (reels)
- For a Tanglish voice, captions are in **English**, translated by meaning, one word per cue (the user's standing condition).
- Build `phrases.txt`, one phrase per line: `start end word word@anchor …`. Anchor every English word the speaker actually says to its transcript time ("Hosting@6.24"). The rest are spread between anchors.
  ```bash
  python3 $KIT/scripts/srt_tools.py oneword phrases.txt OUT/<name>_single_word.srt
  ```
- **If it stops** with "overlaps" or "too short", the anchors are out of order or the first word is anchored at the phrase start. Reorder the words or move the phrase start.
- **Tell the user:** which lines had no English words to anchor (translated, spread evenly), and that Tamil parts are a translation they should skim.

## C. English SRT from a script (no SRT given)
- **Cue lengths:** use the script's sentences, split into 1–2 line cues of ≤ 42 characters, timed to the transcript.
- **Format:** UTF-8 BOM + CRLF (`srt_tools.py fix` on a generated file, or write with `\r\n` and `﻿`).
- **Reply:** give the exact path.
