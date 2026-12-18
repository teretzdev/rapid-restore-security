# Flyer video — Remotion

Turns the Rapid Restore Security flyer "Your website just got hacked. Now what?"
into two videos:

| Composition | Size | Length |
| --- | --- | --- |
| `FlyerVertical` | 1080x1920 | 960 frames, 30 fps (32 s) |
| `FlyerSquare` | 1080x1080 | 960 frames, 30 fps (32 s) |
| `FlyerAd15` | 1080x1920 | 450 frames, 30 fps (15 s) |

The two long cuts use the same `Flyer` component and the same scene lengths, so
one voice track and one caption sheet fit both. `FlyerAd15` is a separate,
tighter film.

## Commands

```bash
npm install
npx tsc --noEmit                           # typecheck
npx remotion compositions                  # list both compositions
npx remotion studio                        # live preview
npx remotion render FlyerVertical out/flyer-vertical.mp4
npx remotion render FlyerSquare out/flyer-square.mp4
npx remotion still FlyerVertical out/frame-060.png --frame=60
```

## Copy and timing

- Prices, phone, hours, email, promises and the voice lines live in
  `../content.json`. `src/theme.ts` reads them. Do not type them in a component.
- The voice sets the scene times. `tools/build_vo.py` makes one voice clip per
  scene, measures it and writes `audio/timing.json`. `src/timing.ts` turns that
  into frames for the compositions. `tools/build_hyperframes.py` writes the
  same times into the HyperFrames cut. Do not type scene lengths by hand.
- Font sizes and padding are `LAYOUT` in `src/Flyer.tsx`.
- Legal wording: the video says "I start within two business days". It never
  promises a finish time or a day when a Google warning clears.
- Captions: `tools/make_captions.py` builds the .ass files from `content.json`
  and `audio/timing.json`. A caption stays up only while its line is spoken.

## From a fresh clone

```bash
npm install                 # Remotion, ffmpeg, ffprobe
cd .. && tools/render_cuts.sh
```

`tools/render_cuts.sh` renders all four cuts, adds the voice and burns in the
captions. It also uses the local `ffmpeg-static` from `npm install`, so nothing
outside the repo is needed.

The voice and music takes are committed: `audio/mix-film32.wav` for the two
32 s cuts, `audio/mix-ad15.wav` for the 15 s ad, and
`flyer-hyperframes/assets/audio/flyer-vo.wav` (a copy of `mix-film32.wav`) for
the HyperFrames cut. The Remotion compositions are silent; the script adds the
voice after the render.

To change the words or a price: run `../tools/setup_voice.sh` once (it installs
Piper and the voice model in `tools/.voice/`), edit `../content.json`, run
`python3 ../tools/build_vo.py`, then render again. That one command rebuilds
the voice takes, `audio/timing.json`, the captions and the HyperFrames data.

## Two environment notes

1. **No system fonts.** This box has no fontconfig and no fonts, so Chrome drew
   no text at all. The project ships Inter in `public/fonts/` and loads it with
   `FontFace` plus `delayRender` in `src/fonts.ts`. For the HyperFrames cut and
   the caption burn, `tools/fonts.conf` points fontconfig at `tools/fonts/`;
   `tools/render_cuts.sh` sets `FONTCONFIG_FILE` to it.
2. **Chromium system libraries.** Chrome headless needs `libnspr4`, `libnss3`
   and `libnssutil3`, and apt is not usable here (no root). They were extracted
   from Ubuntu packages into `/tmp/deps/root/usr/lib/x86_64-linux-gnu`, so run
   the commands above with:

   ```bash
   export LD_LIBRARY_PATH=/tmp/deps/root/usr/lib/x86_64-linux-gnu
   ```

   On a normal machine, or a root shell with `apt-get install libnss3 libnspr4`,
   none of this is needed.
