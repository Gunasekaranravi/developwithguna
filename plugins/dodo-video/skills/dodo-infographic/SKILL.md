---
name: dodo-infographic
description: Turn a video's content (or a few numbers and steps) into a standalone animated infographic in the Dodo kit — a designed static frame of 3–5 cards (icon, key number, label) joined by connectors, revealed in a staggered cascade with count-ups and a held final frame, plus the final frame as a still. Use whenever the user asks for an "infographic", "by the numbers", "X in 3 steps", "a sample infographic from this", a carousel/still from a video, or a stats summary card — even as a "sample run" that must not replace anything.
---

# Animated infographic (Dodo kit)

`KIT` = this skill's folder + `/../../shared`. Read `KIT/house-style.md`.

**A great animated infographic is a great static infographic that happens to move.** Design the final frame first. Animation only decides *when* each already-placed element appears.

## 1. Content
- **One central insight** as the title (e.g. "MCP: build once, connect everywhere.") and **3–5 supporting items**.
- Pull the items from the source video or script. Keep its real numbers and wording.
- **Each item:** a step label (BEFORE / THE STANDARD / FOR EACH TOOL / WITH MCP), an icon, a key number, a label and an optional sub-line.
- **A bottom strip** for the warning or takeaway, with the single lime word ("only connect servers you **trust.**"). Add a small "example: 3 assistants × 5 tools" note if the numbers are illustrative.
- **If it's a "sample run",** put it in its own folder and touch nothing else.

## 2. Layout (static first)
- **Frame:** default 1280×1000 dotted (stage 1080×800) to match the source; square or vertical on request.
- **Header:** a mono kicker with a logo, then a Bricolage title of ~60 px on one line.
- **Cards:** a row of 4 at 230×420 with ~53 px gaps, at the same width; `.num` 80 px Bricolage with `font-variant-numeric: tabular-nums`.
  - Colour the "problem" number red and the "result" number blue (with a blue border on that card).
- **Connectors:** short SVG arrows between cards at card mid-height. Hide them (`opacity: 0`) until drawn, or the arrowheads show early.
- **Strip:** full width under the cards, with the Dodo logo small in the bottom-right corner.

## 3. Choreography (reveal order = hierarchy)
| Tier | Element | Motion |
|---|---|---|
| 1 | kicker + title | fade/rise, held alone ~1.5 s |
| 2 | card + icon | card rises, then the icon pops (`back.out(2.4)`) |
| 3 | number | count up over 1 s with `power3.out` (only one counting at a time). Static numbers pop instead |
| 4 | label, sub-line | fade 1.4 s and 1.8 s after the icon |
| 5 | connector | draws in the gap before the next card |

~4 s per item, then the strip, then **hold the finished frame ≥ 3 s**. Light SFX only: a swoosh on the title, pops on the icons, digits on the counters, a ding on the result.

## 4. Check, deliver
- **Check:** `check.sh` must pass with no `text_box_overflow`. Snapshot the title-only moment, mid-cascade and the final hold, and check each number is exact.
- **Render:** `npx hyperframes render`, then encode `<name>.mp4` (SFX levelled) and export the final frame as `<name>.jpg` (a still that works as a post on its own).
- **Tell the user:** it's separate from the source video and nothing was replaced.
