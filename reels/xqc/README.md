# Reel style kit (xQc AI-game reel)

Locked @develop.with.guna look: off-white top half, Inter Black headlines with one red (#FF0000)
Instrument Serif italic word, mono numbered labels, b-roll inside white rounded cards, light Follow/comment cards
with the profile photo. Captions stay as in the guna-split-reel skill. No SFX.

Files (videos are not in git; put them in `inputs/` locally):
- `make_graphics.py`: renders the animated cards g1–g8 and the carded b-roll b_*.mp4 (needs inputs/xqc.mp4).
- `build_reel.py reel.json comp`: builds the HyperFrames composition (needs inputs/face.mp4, inputs/avatar.jpg,
  inputs/InstrumentSerif-Italic.ttf copied from fonts/). Then `npx hyperframes render`.
- `make_thumbnail.py`: the 1080×1920 cover (needs thumb/face_12.0.png and thumb/roll_23.5.png frames).
- `fonts/`: Instrument Serif (SIL Open Font License, Google Fonts).
