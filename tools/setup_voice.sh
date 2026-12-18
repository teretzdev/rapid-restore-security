#!/usr/bin/env bash
# Put the voice tools inside this repo, so a fresh clone can rebuild the voice.
#
#   tools/setup_voice.sh
#
# It writes to tools/.voice/ and git ignores that folder. Needs python3, curl
# and network. The video cuts do not need this: the rendered voice files are
# committed. Run this only when you change the voice lines in content.json.
set -euo pipefail

HERE=$(cd "$(dirname "$0")" && pwd)
VOICE="$HERE/.voice"
MODEL="$VOICE/en_US-lessac-medium.onnx"
MODEL_JSON="$MODEL.json"
BASE=https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx
# The voice the cuts were made with, so a rebuild sounds the same.
SUM=5efe09e69902187827af646e1a6e9d269dee769f9877d17b16b1b46eeaaf019f

mkdir -p "$VOICE"

if [ ! -x "$VOICE/venv/bin/piper" ]; then
  echo "installing piper in tools/.voice/venv"
  python3 -m venv "$VOICE/venv"
  "$VOICE/venv/bin/pip" install --quiet --upgrade pip
  "$VOICE/venv/bin/pip" install --quiet piper-tts
fi

if [ ! -f "$MODEL" ] || [ ! -f "$MODEL_JSON" ]; then
  echo "downloading the voice model (63 MB)"
  curl -L --fail --output "$MODEL" "$BASE"
  curl -L --fail --output "$MODEL_JSON" "$BASE.json"
fi

if command -v sha256sum >/dev/null; then
  got=$(sha256sum "$MODEL" | cut -d' ' -f1)
  if [ "$got" != "$SUM" ]; then
    echo "warning: the model checksum is not the one the cuts used" >&2
  fi
fi

echo "voice ready"
echo "build the takes with:  python3 tools/build_vo.py"
