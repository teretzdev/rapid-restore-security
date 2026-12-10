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

- All on-screen text lives in `src/Flyer.tsx`.
- Phone, hours and email live in `src/theme.ts`.
- Scene lengths are `TIMELINE`, font sizes and padding are `LAYOUT`.
- Legal wording: the video says "I start within two business days". It never
  promises a finish time or a day when a Google warning clears.
- Voice and captions: `tools/build_vo.py` makes one voice clip per scene from
  `tools/vo_manifest.json`, and `tools/make_captions.py` builds the .ass files
  from the same scene windows. Change the manifest, not the old scripts.

## Two environment notes

1. **No system fonts.** This box has no fontconfig and no fonts, so Chrome drew
   no text at all. The project ships Inter in `public/fonts/` and loads it with
   `FontFace` plus `delayRender` in `src/fonts.ts`.
2. **Chromium system libraries.** Chrome headless needs `libnspr4`, `libnss3`
   and `libnssutil3`, and apt is not usable here (no root). They were extracted
   from Ubuntu packages into `/tmp/deps/root/usr/lib/x86_64-linux-gnu`, so run
   the commands above with:

   ```bash
   export LD_LIBRARY_PATH=/tmp/deps/root/usr/lib/x86_64-linux-gnu
   ```

   On a normal machine, or a root shell with `apt-get install libnss3 libnspr4`,
   none of this is needed.
