# Dodo video house style

Use this look on every Dodo video unless the user asks for something else. The user approved it on real videos; departures from it got sent back.

## Colours
| Token | Hex | Use |
|---|---|---|
| ink | `#0D0D0D` | all text, icons, dark cards |
| muted | `#5B6270` | secondary text, mono labels |
| line | `#E3E6EB` | card borders |
| mist | `#F6F7F9` | landscape background (with a faint 48 px ink grid and soft lime/blue glows) |
| **lime** | `#C6FE1E` | **only** as a box *behind* one black word per frame (`.lm`), or a CTA button fill. Never lime text on white. |
| blue | `#1264FF` | data, meters, connections, "safe / after / on" |
| red | `#E83439` | warnings, "exposed / before / off", crossed-out options |
| small accents | `#00D87D` `#EE46BC` `#FF8B37` `#7A5AF8` | tiny details only |

Explainer frames (1280×1000, 1080×1080) use a **white** ground with a `#D5D9DF` 20 px dot grid and no glows.
Dark outro cards use `#0D0D0D` with lime headline text (the one place lime text is allowed, because it is on black).

## Type
- **Bricolage Grotesque ExtraBold**: titles and hooks, lowercase, −2% tracking, 0.95–0.98 leading.
- **Inter 500/600/700**: body, UI copy, card labels.
- **IBM Plex Mono 500**: numbers, labels, code, URL bars, small uppercase kickers.
- **Instrument Serif italic**: human lines ("that's the part I kept thinking about", "here's where it went wrong").

The fonts are bundled in `shared/fonts/` (all SIL Open Font License).

## Layout
- White cards: `#E3E6EB` 2 px border, 22–26 px radius, soft shadow `0 24px 64px rgba(13,13,13,.08–.10)`.
- Keep key text inside the 80% title-safe box. Explainers keep everything inside the 1080×800 middle area.
- One headline per scene. If a scene has a big diagram, drop the top title rather than squeezing both in.
- Centre things the user will read. Left-aligned stacks that leave half the frame empty were sent back.

## Motion
- No hard cuts and no colour-block wipes. Scenes flow with `xf()`: the outgoing camera pushes in and dissolves while the next settles from slightly wide. Better still, grow the next scene out of an element of the last one: a card that expands, a screen the camera dives into, a cable that becomes the next diagram.
- Entrances: fast in, then hold. A short label holds ≥ 0.8 s; a sentence ~0.3 s per word.
- Pop for icons and chips, rise for cards, a box sweep for the lime word, a draw-on for lines and arrows, count-ups for numbers (one at a time).
- Fades over drops: "comes from the top" bounces were changed to fade-ins twice.

## Real assets over drawings
- **Logos:** official logos in their real colours (`scripts/logos.py`). Multi-colour brands (Slack) use the official multi-colour mark, not a one-colour icon.
- **Websites:** capture the real page (`npx hyperframes capture <url>`) and crop the hero/section you need.
- **Dashboards:** capture from the user's own signed-in Chrome, look only (see workflow.md).
- **Social posts:** recreate the real post faithfully: avatar, name, verified badge, handle, time, real counts. Highlight the key line word by word as it's read.
- **Draw only what has no real source:** a USB-C plug, a server stack, a stick figure.

## Things the user rejected (don't do them)
- Highlight boxes or rings drawn over screenshots.
- Colour wipe transitions between scenes.
- Hits, risers and booms in the middle of a video. They go only on the hook and the end card.
- Indian names for made-up customers in Dodo videos. Use plausible foreign names (Emma Walsh, Leo, Maya, Omar…).
- AI-generated humans or Seedance people in motion-graphics launch videos. Real people only come from a supplied character sheet.
- Changing a supplied asset's colour (e.g. tinting the user's magnifier PNG). Use it as given.
- Text overlapping a face in talking-head edits. Move captions down.
