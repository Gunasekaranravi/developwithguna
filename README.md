# Guna's video skills for Claude Code

Two packs of Claude Code skills that make finished motion-graphics videos from a voiceover. They're built on [HyperFrames](https://hyperframes.dev) (HTML → MP4) and follow the exact workflow and house style used for Dodo Payments videos and @develop.with.guna reels.

| Pack | Skill | What you get |
|---|---|---|
| **dodo-video** | `dodo-explainer` | Voice-led explainer, 1280×1000 white dot grid (or 1:1), real logos and screenshots, seamless scenes |
| | `dodo-founder-video` | 16:9 founder/story video: real tweet recreated, live dashboard captures, optional Higgsfield character shots from a character sheet |
| | `dodo-video-patch` | Re-recorded line → finds the changed part of the audio → drop-in clip + Premiere cut points |
| | `dodo-outro-card` | Outro from a storyboard image: blue-screen tiles for your footage, typing text, CTA, Dodo logo (MP4, silent MP4, ProRes) |
| | `dodo-srt-fix` | Checks an SRT against the audio, saves "… corrected.srt" in the same format; one-word captions |
| | `dodo-infographic` | Standalone animated infographic + final still |
| **develop-with-guna** | `guna-reel` | Vertical 1080×1920 Tanglish reel: keyword-timed scenes, theme colours, real product pages and logos, follow/comment CTA, one-word English captions, patch clips |
| | `guna-split-reel` | Raw face-cam → 40/60 split-screen reel: real screens on top (story cards, brand footage, settings and website screenshots with a cursor that clicks the option), you below to the shoulders, captions on the seam, comment-keyword CTA. One `reel.json` drives it; works from the Claude mobile app too |

Every skill works the same way: **transcribe → plan (you approve) → build → check → snapshot review → render → deliver** (`brag.mp4`, `brag-sfx-only.mp4`, a poster baked in as frame 0, and `share-copy.txt`).

## Install

In Claude Code:

```text
/plugin marketplace add Gunasekaranravi/developwithguna
/plugin install dodo-video@guna-video-skills
/plugin install develop-with-guna@guna-video-skills
```

Or copy a skill folder into `~/.claude/skills/`. Copy its pack's `shared/` folder next to it too, as `~/.claude/skills/<skill>/../../shared` (the skills look for the kit two levels up).

## Requirements

| Tool | Why | Check |
|---|---|---|
| Node 20+ and `npx hyperframes` | builds and renders the videos | `npx hyperframes --version` |
| ffmpeg / ffprobe | encoding, loudness, poster, audio diff | `ffmpeg -version` |
| Python 3 | build scripts and helpers (standard library only) | `python3 --version` |
| HyperFrames Claude skills (recommended) | the composition rules | `npx hyperframes skills` |
| Claude in Chrome (optional) | real dashboard, tweet and Instagram captures in your signed-in browser | |
| Higgsfield CLI (optional) | character shots for founder videos (uses your credits; the skill estimates cost first) | `higgsfield account status` |

**Sound effects aren't included.** Keep your own SFX library in a folder and pass it when starting a project. The build scripts look for names like `hit`, `pop`, `click`, `swl`, `swq`, `typing07`, `digits`, `ding`, `boom`, `riser`, `textpop`, `stdswoosh`, `swipe`, `wrong`, `correct`, `page`, `tick`, `stampfail`. Rename your files to match, or edit the cue sheet in `build.py`.

## Start a video

Just talk to Claude Code:

> make an explainer from ~/Downloads/v1.mp3 in the 1280×1000 dotted frame

> /brag this reel audio ~/Guna/Zoho_catalyst/out/cat.mp3, red blue white theme

> check the spelling of ~/Downloads/v1.srt against the audio and save the corrected one in the Dodo folder

The kit scripts (in `plugins/<pack>/shared/scripts/`) can also be run by hand:

```bash
bash new_project.sh Output/my-video explainer voice.mp3 ~/SFX     # explainer | square | landscape | vertical | dark
python3 logos.py Output/my-video/composition/assets/img supabase claude slack
bash check.sh Output/my-video/composition
bash snap.sh Output/my-video/composition "2 8 15 30" /tmp/sheet.jpg
bash render.sh Output/my-video/composition 2.5 -15
python3 audio_diff.py old.mp3 new.mp3
python3 srt_tools.py show file.srt
```

## What's in the kit

```text
plugins/<pack>/shared/
├── house-style.md / channel-style.md   colours, type, motion, what was rejected
├── workflow.md                         plan → approve → build → check → render → deliver
├── gotchas.md                          failures that came up and their fixes
├── fonts/                              Bricolage Grotesque, Inter, Plex Mono, Instrument Serif (OFL)
├── img/                                Dodo logo (dark + light) / @develop.with.guna handle
├── templates/                          template.html + build.py (frame, kit CSS, helpers, SFX cue sheet)
└── scripts/                            new_project, check, snap, sheet, render, bake_poster,
                                        transcribe, audio_diff, srt_tools, logos
```

Fonts licence and brand-asset note: see `FONTS-LICENSE.md`.
