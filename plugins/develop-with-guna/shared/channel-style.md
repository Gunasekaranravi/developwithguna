# @develop.with.guna reel style

Reels for Guna's Instagram/YouTube Shorts channel: Tanglish (Tamil + English) voiceovers about developer tools, AI and careers. One voice, no face cam needed; everything on screen is motion graphics.

## Frame and type
- **1080×1920**, 30 fps, white background. Content stays inside the 80% title-safe box (x 108–972, y 192–1728). The bottom ~350 px is covered by Instagram's caption UI, so keep key text above y ≈ 1550.
- **Fonts:** Bricolage Grotesque ExtraBold for big words (90–120 px), Inter 600/700 for UI and labels (34–52 px), Plex Mono for URLs, code and counters.
- **Big words are short:** 2–5 words per line, centred. One headline per scene.

## Colour: a theme per video
- **Pick 2 brand colours from the product being covered**, plus ink `#111111` on white. Example (Zoho Catalyst):
  - red `#E32D2C` for problems / before / students-free;
  - blue `#1B6FC5` for the product / after / everyone else.
- **Ask for the theme if the user names one** ("use the red and blue and white background colour theme"). Otherwise take it from the product's site (`npx hyperframes capture <url>` → tokens).
- **Highlight one word per line** in the theme colour (coloured text is fine on white for this channel).

## Real assets
- **Product site:** capture the real pages (hero, pricing, students page) and crop the relevant part into a browser frame with a URL bar.
- **Logos:** real logos in brand colours via `scripts/logos.py` (Claude, Cursor, Codex/OpenAI, Copilot, Gemini; Vercel, Firebase, Supabase, Auth0, MongoDB, Cloudflare, Netlify, Heroku, Clerk…). Show them as **individual tiles**, never a screenshot of a logo list.
- **Tweets:** recreate tweets faithfully (avatar, name, handle, text, counts).

## Ending
- **"Follow" moment:** an Instagram-style profile card for **@develop.with.guna**. Capture the avatar from `instagram.com/develop.with.guna` with the user's Chrome; don't invent it. A Follow button gets tapped and turns to "Following".
- **Comment CTA:** when the voice asks for a comment keyword ("comment CATALYST"), add a comment box typing the keyword and a "🔗 link in bio" chip.
- **End mark:** `img/handle.svg` (Instagram glyph + @develop.with.guna).

## Motion and sound
- No colour wipes (the user removed them). Scenes cut or dissolve, and **elements stay centred**, a bit bigger rather than smaller.
- Remove top text over a scene when the visual already says it, and drop screenshots that are too small to read.
- Hits and risers only at the hook and the CTA. Pops, clicks and typing in between. Loudness `-14` LUFS.

## Captions
The channel posts English one-word captions for Tanglish reels (see the SRT section of the guna-reel skill).
