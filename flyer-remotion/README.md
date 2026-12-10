# Flyer video — Remotion

Turns the Rapid Restore Security flyer "Your website just got hacked. Now what?"
into two videos:

| Composition | Size | Length |
| --- | --- | --- |
| `FlyerVertical` | 1080x1920 | 960 frames, 30 fps (32 s) |
| `FlyerSquare` | 1080x1080 | 900 frames, 30 fps (30 s) |

Both use the same `Flyer` component. The square cut is tighter and drops one
line in the "what a hack costs you" scene.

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
- Legal wording: the video says "I start within one business day". It never
  promises a finish time or a day when a Google warning clears.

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
