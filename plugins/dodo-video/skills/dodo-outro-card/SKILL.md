---
name: dodo-outro-card
description: Build a short Dodo outro / end-card clip straight from a storyboard image — blue-screen (chroma) tiles where the user will key in their own footage, centred typing text on dark, a CTA button and the real Dodo Payments logo — delivered as MP4 with SFX, silent MP4 and ProRes MOV for Premiere. Use whenever the user attaches a storyboard/frame plan image (E1/E2/E3 boxes with timings) and asks for an outro, end card, "leave space for my video", "blue screen", "typing animation", or "add the Dodo logo at the end".
---

# Outro card from a storyboard image

Built for the "App Marketplace is live" outro: E1 is a 2×2 grid of reactions, E2 is "Everything else can wait. / App Marketplace is live.", E3 is "Install Slack, HubSpot, PostHog and 15 more in one click", a "Dashboard → Apps" button and the logo.

`KIT` = this skill's folder + `/../../shared`. Read `KIT/gotchas.md` (the typing and caret notes in particular).

## 1. Read the storyboard
- Each panel gives a **time range**, a **frame**, an **action** and a **sound/line**. Copy the text exactly (punctuation and capitals).
- The panel timings are the clip's own timeline (0:25–0:31 becomes 0–6 s). Keep the total length exactly as planned.
- **The user's own footage goes in "freeze frame / reaction / video" panels.** Make those tiles solid **#0000FF blue screen** with the panel's frame styling (dark background, rounded border). Keep small UI marks that sit on top (e.g. the lime notification pill) unless the user says pure blue.
- No plan approval needed: the image *is* the approved plan. Say in one line that you're building it as drawn.

## 2. Build
```bash
bash $KIT/scripts/new_project.sh Output/<slug> dark "" <sfx_dir>
```
Then write `index.html` (a single file is fine for a 6 s clip):
- **Tiles:** absolute-positioned 908×488 tiles with 24 px gaps and a 40 px margin on 1920×1080. They slam in (`scale` 1.12 → 1, 0.18 s, `power4.out`) at 0.05, 0.45, 0.85 and 1.25 s; the pill lights 0.15 s after each.
- **Typing:** wrap every character in a `span.ch` (`opacity: 0`, spaces as `&nbsp;`, `<br/>` for line breaks), and reveal with `tl.to('.cls', {opacity: 1, duration: .01, stagger: dur / n})`.
  - Typing time is ~0.6 s for a short line and ~0.85 s for two lines.
  - Show the caret only **after** the line finishes, then blink it once or twice.
- **Colours:** grey `#A7ADB7` for the setup line and lime `#C6FE1E` bold for the reveal (lime text is fine on black).
- **CTA button:** a lime pill with black text, popping in with `back.out`. Make it wide enough that the text has padding (480 px for "Dashboard → Apps").
- **Logo:** `dodo-logo-light.svg` (white wordmark). It fades up last.
- **SFX:** one hit per tile, typing under each typed line, a pop on the button, then a boom and a ding (chime) on the logo.

## 3. Check, look, deliver
```bash
bash $KIT/scripts/check.sh Output/<slug>/composition      # or npx hyperframes check for a single-file build
bash $KIT/scripts/snap.sh Output/<slug>/composition "1.9 2.5 3.9 4.6 5.9" /tmp/outro.jpg 5 480 270
```
Render once with `npx hyperframes render --output raw.mp4`, then encode three files:
- `outro-<name>.mp4`: H.264 with SFX (`volume=3dB,alimiter=limit=0.89`).
- `outro-<name>-silent.mp4`: `-an`, for when their music already has the hits.
- `outro-<name>.mov`: `-c:v prores_ks -profile:v 3 -an`, best for keying.

Tell the user how to key the blue (Premiere **Ultra Key** on #0000FF), and that the end card holds only as long as the plan says (offer to stretch it).
