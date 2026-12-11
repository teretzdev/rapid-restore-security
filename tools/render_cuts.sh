#!/usr/bin/env bash
# Render the cuts, add the voice, and burn in the captions.
#
#   tools/render_cuts.sh              # all four cuts
#   tools/render_cuts.sh remotion     # the three Remotion cuts
#   tools/render_cuts.sh hyperframes  # the one HyperFrames cut
#
# First run: npm install in flyer-remotion/ (for Remotion and ffmpeg) and in
# flyer-hyperframes/ (nothing to install; the CLI comes from npx).
# The voice files are in the repo. If you changed the script, rebuild them
# first with: python3 tools/build_vo.py
set -euo pipefail

HERE=$(cd "$(dirname "$0")" && pwd)
ROOT=$(dirname "$HERE")
RM="$ROOT/flyer-remotion"
HF="$ROOT/flyer-hyperframes"
FONTS="$HERE/fonts"

pick() {
  local candidate
  for candidate in "$@"; do
    if [ -n "$candidate" ] && [ -x "$candidate" ]; then
      printf '%s' "$candidate"
      return 0
    fi
  done
  return 1
}

FFMPEG=$(pick "${FFMPEG:-}" \
  "$RM/node_modules/ffmpeg-static/ffmpeg" \
  /tmp/ff/node_modules/ffmpeg-static/ffmpeg \
  "$(command -v ffmpeg || true)") || {
  echo "No ffmpeg. Run npm install in flyer-remotion/, or set FFMPEG." >&2
  exit 1
}

# HyperFrames looks for ffmpeg and ffprobe on PATH. The npm copies are enough.
FFPROBE=${FFPROBE:-}
if [ -z "$FFPROBE" ]; then
  FFPROBE=$(pick "$RM/node_modules/ffprobe-static/bin/linux/x64/ffprobe" \
    /tmp/ff/node_modules/ffprobe-static/bin/linux/x64/ffprobe \
    "$(command -v ffprobe || true)") || true
fi
export PATH="$(dirname "$FFMPEG"):$(dirname "${FFPROBE:-$FFMPEG}"):$PATH"
# HyperFrames reads its own names for the two binaries.
export HYPERFRAMES_FFMPEG_PATH="$(cd "$(dirname "$FFMPEG")" && pwd)/$(basename "$FFMPEG")"
if [ -n "${FFPROBE:-}" ]; then
  export HYPERFRAMES_FFPROBE_PATH="$(cd "$(dirname "$FFPROBE")" && pwd)/$(basename "$FFPROBE")"
fi

# Chrome headless needs a few system libraries. This box has none, so take the
# copies in /tmp when they are there. A normal machine does not need this.
if [ -d /tmp/deps/root/usr/lib/x86_64-linux-gnu ]; then
  export LD_LIBRARY_PATH="/tmp/deps/root/usr/lib/x86_64-linux-gnu${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
fi
if [ -f /tmp/fonts/fonts.conf ]; then
  export FONTCONFIG_FILE=/tmp/fonts/fonts.conf
fi

# HyperFrames downloads its own Chrome, which also needs those libraries. If
# Remotion's Chrome is installed, point both tools at it and skip the download.
CHROME=$(ls -d "$RM"/node_modules/.remotion/chrome-headless-shell/*/linux64/chrome-headless-shell-linux64/chrome-headless-shell 2>/dev/null | tail -1)
if [ -n "$CHROME" ] && [ -x "$CHROME" ] && [ -d /tmp/deps/root/usr/lib/x86_64-linux-gnu ]; then
  export CHROME_PATH="$CHROME"
  export PUPPETEER_EXECUTABLE_PATH="$CHROME"
fi

# Captions come from the same scene windows as the voice.
python3 "$HERE/make_captions.py"

mux() { # silent video + voice mix -> video with sound
  local video=$1 mix=$2 out=$3
  if [ ! -f "$mix" ]; then
    echo "missing $mix. Run: python3 tools/build_vo.py" >&2
    exit 1
  fi
  "$FFMPEG" -y -v error -i "$video" -i "$mix" -map 0:v:0 -map 1:a:0 \
    -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$out"
}

burn() { # video + caption sheet -> video with the text on the picture
  local video=$1 out=$2 sheet=$3
  "$FFMPEG" -y -v error -i "$video" \
    -vf "ass=$RM/audio/$sheet:fontsdir=$FONTS" \
    -c:v libx264 -crf 18 -preset veryfast -c:a copy \
    -movflags +faststart "$out"
}

remotion_cut() { # composition id, output base, voice mix, caption sheet
  local id=$1 base=$2 mix=$3 sheet=$4
  echo "rendering $id"
  ( cd "$RM" && npx remotion render "$id" "out/$base.mp4" --log=error )
  mux "$RM/out/$base.mp4" "$RM/audio/$mix" "$RM/out/$base-vo.mp4"
  burn "$RM/out/$base-vo.mp4" "$RM/out/$base-captions.mp4" "$sheet"
  echo "wrote flyer-remotion/out/$base-captions.mp4"
}

hyperframes_cut() {
  echo "rendering the HyperFrames cut"
  ( cd "$HF" && npx --yes hyperframes@0.10.29 render --output out/flyer-hyperframes.mp4 )
  burn "$HF/out/flyer-hyperframes.mp4" \
    "$HF/out/flyer-hyperframes-captions.mp4" captions-hf.ass
  echo "wrote flyer-hyperframes/out/flyer-hyperframes-captions.mp4"
}

what=${1:-all}
case "$what" in
  all|remotion)
    remotion_cut FlyerVertical flyer-vertical mix-film32rm.wav captions-film32.ass
    remotion_cut FlyerSquare flyer-square mix-film32rm.wav captions-film32-square.ass
    remotion_cut FlyerAd15 flyer-ad15 mix-ad15.wav captions-ad15.ass
    ;;
esac
case "$what" in
  all|hyperframes) hyperframes_cut ;;
esac
