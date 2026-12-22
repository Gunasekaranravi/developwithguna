# Reel brief: draft 1 (analysis of `inputs/raw.mp4`)

## Technical
- 20.4 s, 720×1280 (stored as 1280×720 and rotated, so it plays upright 9:16), ~30 fps, with audio.
- Framing: the face is centred and the shoulders are in shot. I'll start with `face_offset` around −380, so the face window runs from just above the hair to the chest.
- Pauses: 6.8–8.0 s (between the two takes), 12.5–13.1 s and 16.8–17.6 s.

## What you say (Tamil; my best reading of the auto-transcript)
| Time | Machine heard | My clean reading |
|---|---|---|
| 0.0–3.3 | ஒரு டீம் இப்ப அட்லாண்டிக் ஓஷன்ல ஒரு கேப்பில் எழுத்துட்டு இருக்காங்க | "Oru team ippo Atlantic Ocean-la oru **kappal(?)** edutthuttu irukkanga" (a team is now pulling a **ship(?)** out of the Atlantic Ocean) |
| 3.3–6.8 | அந்த கேப்பில் கிட்டத்தட்ட 20 வருஷமா ஓஷன் குள்ள தான் இருக்கு | **Take 1:** "That ship has been inside the ocean for almost 20 years" |
| 8.0–12.5 | அந்த கேப்பில் கிட்டத்தட்ட 20 வருஷமா அட்லாண்டிக் ஓஷன் குள்ள தான் இருக்கு | **Take 2** of the same line, this time with "Atlantic" |
| 13.1–16.8 | என்னவென்று தெரிஞ்சுக்கறதுக்கு முன்னாடி, இந்த மாதிரி இன்ட்ரெஸ்டிங்கான கண்டென்ட்டுக்கு நம்ப பேஜை பாலோ பண்ணிக்குங்க | "Before we find out what it is, follow our page for interesting content like this" |
| 17.6–20.4 | (garbled) | ? An outtake, or the line that continues the story |

The words the machine got wrong include "கேப்பில்" (ship or cable?) and "நெந்து" (= -la).

## Beats and what goes on top
| # | Time | Beat | Top half | Source | Status |
|---|---|---|---|---|---|
| 1 | 0.0–3.3 | Hook: a team is pulling something out of the Atlantic | Real footage or photo of the recovery operation, with a tag naming the ship and place | News or official footage | **need from you** |
| 2 | 3.3–6.8 or 8.0–12.5 | "In the ocean for almost 20 years" (keep **one** take) | The wreck underwater, plus a "20 YEARS" card | Footage or photo | **need from you** |
| 3 | 13.1–16.8 | "Before we find out what it is → follow" | Teaser card (a blurred shot of the wreck with "What is it? 👀") | Made from beat 2's image | ready once 2 arrives |
| 4 | 16.8–end | CTA | **Follow** CTA (a "Follow" button pulses), not a comment keyword | Built in | need your OK |

This is a story/teaser reel, so there are no app screens or click steps. The story-card and video scene types fit it.

## Privacy
Nothing sensitive is on screen; it's only your face.

## Decisions (your answers)
- Keep **take 2** (8.0–12.5 s) and cut take 1 (3.3–8.0 s).
- Cut the outtake after 16.8 s. The reel runs about 0–3.3 s + 8.0–12.5 s + 13.1–16.8 s, roughly 12 s in total.
- End on a **Follow** CTA (profile card, then "Follow", then "Following ✓").

## Build (v1)
- Story: **TAT-8**, the first transatlantic fibre-optic cable (live 1988, retired 2002), now being pulled up by MV Maasvliet.
- Face: `inputs/face.mp4` = raw 0–3.68 s + 9.05–12.55 s + 13.05–17.55 s, with a 1.2 s hold at the end for the CTA (12.9 s total).
- Top half: graphics drawn from real facts (`make_graphics.py`), with no official footage yet:
  map of the cable route (USA → UK / France) · "20 YEARS" counter · "Why pull it up now?" teaser · Follow card.
- Build: `python3 build_reel.py reel.json comp` (the skill script plus a `follow` scene and local GSAP), then render and master to −14 LUFS.
- Output: `outputs/tat8-teaser.mp4`
