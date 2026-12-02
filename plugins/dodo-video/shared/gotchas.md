# Gotchas that came up again and again

## HyperFrames contract (check fails or render is wrong)
- **Don't put a CSS `transform` on an element that GSAP also transforms.** Rotate a wrapper with CSS and animate a child with GSAP, or move the rotation into GSAP.
- **Don't tween `letterSpacing`, `width`, `height`, `left` or `top`** (`gsap_non_transform_motion`). Use `scale`/`scaleX`/`scaleY`/`x`/`y`. To grow a card into full screen, give it its full-screen size in CSS and animate `scale` from small to 1.
- **`text_occluded`:** when overlap is intended (a strike line over text, a stamp over a card, a chip overlapping), put `data-layout-allow-occlusion` **on the text element itself**, not just the scene.
- **`text_box_overflow`:** the text is wider than its card. Shrink the font, widen the card or allow wrapping.
- **`fromTo` renders its from-state at time 0** (`immediateRender`). A tap ring with `fromTo({opacity:.9}...)` shows up at t=0. Add `immediateRender: false` to every `fromTo` that isn't the element's first appearance, and to repeated tweens on the same target.
- **Two tweens writing the same property at the same time conflict.** Drive a counter with one proxy object, not stacked count tweens.
- **No `tl.call()` or `tl.set()` that changes text or DOM.** They don't rewind when the renderer seeks. Use two elements and crossfade them (e.g. "OFF"/"ON", "15"/"8").
- **No `Date.now()`, `Math.random()` without a seed, timers or `repeat: -1`.** Use a finite `repeat`.
- **Video in a composition:** time the `<video class="clip">`, not its wrapper. Put the wrapper outside the scene clips if it must outlive a scene. Videos need `muted` unless they carry wanted audio.
- **Typing effect:** wrap each character in a span with `opacity: 0` and reveal them with a stagger. Show the caret only after the line is fully typed; a caret placed at the end of the full-width line sits in the wrong spot while typing.
- **Overlays with a default `opacity: 1` in CSS** (a flash layer, a ring) cover the frame until animated. Give them `opacity: 0` in CSS.

## Shell (macOS zsh)
- **zsh doesn't word-split `$VAR`**, so `for t in $TIMES` runs once. Write the list inline (`for t in 1 2 3`) or run the loop under `bash -c`.
- **`hyperframes snapshot --output X` writes a folder:** the PNG is `X/frame-00-at-<t>s.png`.
- **The safety check blocks `rm -rf $VAR` and `rmdir` of the working directory.** Use `"${DIR:?}/${name:?}"`, or just leave temp folders.
- **Run long renders in the background** and wait for the notification. Don't poll.

## Audio
- **`afade=t=out:st=0`** mutes the whole clip. Don't use it on SFX.
- **A corrupt SFX mp3** can still be decoded with `-err_detect ignore_err`.
- **Silence detection fails when there's a music bed under the voice.** Use word timestamps or `audio_diff.py` instead.
- **Loudness:** voiced deliverables use `loudnorm=I=-15` (explainers) or `-14` (reels). SFX-only versions use `volume=3dB,alimiter=limit=0.89`.

## Transcription
- Parakeet mangles Tamil, but its timestamps for English words are reliable. Time scenes on those.
- whisper.cpp `medium.en` hallucinates repeated lines ("There is a … that you can …") over long Tanglish stretches. Use it only to cross-check meaning on short segments.
- Boost quiet takes by +12 dB before transcribing a short segment.

## Assets
- Simple Icons doesn't have every brand (AWS, Lovable and Fireworks were missing). Fetch `favicon.svg` / `icon.svg` from the brand's site, or devicon for AWS (`devicon@2.16.0/icons/amazonwebservices/amazonwebservices-original-wordmark.svg`).
- **A logo SVG without a `viewBox`** won't scale. Add `viewBox="0 0 W H"`.
- **Dodo logo on dark backgrounds:** use `dodo-logo-light.svg` (white wordmark, lime mark).
- **Check every downloaded SVG** for `<script>` before using it.
