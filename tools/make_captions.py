#!/usr/bin/env python3
"""Build burned-in caption files (.ass) from the voiceover manifest.

Captions follow the scene windows in tools/vo_manifest.json, so a caption
appears only while its line is spoken and while its scene is on screen.
"""

import json
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
MANIFEST = HERE / "vo_manifest.json"
OUT = ROOT / "flyer-remotion" / "audio"

# take -> (output file, font size, margin from the bottom, play height,
#          most characters on one caption line)
JOBS = {
    # The HyperFrames cut has its own scene lengths, so it needs its own sheet.
    "film32": [
        ("captions-hf.ass", 46, 300, 1920, 34),
    ],
    "film32rm": [
        ("captions-film32.ass", 46, 300, 1920, 34),
        ("captions-film32-square.ass", 40, 150, 1080, 32),
    ],
    "ad15": [
        ("captions-ad15.ass", 50, 300, 1920, 30),
    ],
}


def split_long(part, limit):
    """Break a long phrase at the space nearest the middle, twice if needed."""
    if len(part) <= limit:
        return [part]
    words = part.split()
    if len(words) < 2:
        return [part]
    best, best_gap = 1, None
    for cut in range(1, len(words)):
        left = len(" ".join(words[:cut]))
        gap = abs(left - len(part) / 2)
        if best_gap is None or gap < best_gap:
            best, best_gap = cut, gap
    left = " ".join(words[:best])
    right = " ".join(words[best:])
    return split_long(left, limit) + split_long(right, limit)


def phrases(text, limit):
    """Split a scene's line into short phrases at sentence ends and commas."""
    parts = re.split(r"(?<=[.!?])\s+|(?<=,)\s+", text.strip())
    out = []
    for part in parts:
        part = part.strip()
        if part:
            out += split_long(part, limit)
    return out


def stamp(seconds):
    seconds = max(seconds, 0.0)
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{int(hours)}:{int(minutes):02d}:{secs:05.2f}"


def build(take, font_size, margin_v, play_height, max_chars):
    lines = [
        "[Script Info]",
        "ScriptType: v4.00+",
        "WrapStyle: 2",
        "ScaledBorderAndShadow: yes",
        "PlayResX: 1080",
        f"PlayResY: {play_height}",
        "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, "
        "OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
        "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, "
        "Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: Cap,Inter,{font_size},&H00FFFFFF,&H00FFFFFF,&H00000000,"
        f"&H660B1220,-1,0,0,0,100,100,0,0,3,10,0,2,150,150,{margin_v},1",
        "",
        "[Events]",
        "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, "
        "Effect, Text",
    ]
    count = 0
    for scene in take["scenes"]:
        chunks = phrases(scene["text"], max_chars)
        if not chunks:
            continue
        total = sum(len(chunk) for chunk in chunks)
        window = scene["end"] - scene["start"]
        clock = scene["start"]
        for chunk in chunks:
            share = window * len(chunk) / total
            # Leave a hair between captions so they read as separate beats.
            gap = min(0.04, share * 0.1)
            start = clock
            end = min(clock + share - gap, scene["end"])
            lines.append(
                f"Dialogue: 0,{stamp(start)},{stamp(end)},Cap,,0,0,0,,{chunk}"
            )
            count += 1
            clock += share
    return "\n".join(lines) + "\n", count


def main():
    takes = json.loads(MANIFEST.read_text())
    for take_name, jobs in JOBS.items():
        for name, font, margin, height, max_chars in jobs:
            body, count = build(takes[take_name], font, margin, height, max_chars)
            target = OUT / name
            target.write_text(body)
            print(f"wrote {target.name}: {count} captions")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
