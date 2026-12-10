#!/usr/bin/env python3
"""Build the voiceover one clip per scene, then mix it with a music bed.

One clip per scene keeps the voice in step with the picture: each clip starts
exactly when its scene starts, so the captions can follow the same windows.

Usage:
  python3 tools/build_vo.py                 # build every take in the manifest
  python3 tools/build_vo.py film32          # build one take

Needs the piper voice model and the ffmpeg binary. Set them with PIPE_R and
FFMPEG if they are not in the default places used here.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
MANIFEST = HERE / "vo_manifest.json"

PIPER = os.environ.get("PIPER", "/tmp/venv/bin/piper")
MODEL = os.environ.get("PIPER_MODEL", "/tmp/voice/voice.onnx")
FFMPEG = os.environ.get("FFMPEG", "/tmp/ff/node_modules/ffmpeg-static/ffmpeg")
FFPROBE = os.environ.get(
    "FFPROBE", "/tmp/ff/node_modules/ffprobe-static/bin/linux/x64/ffprobe"
)

OUT = ROOT / "flyer-remotion" / "audio"


def need(path):
    if not pathlib.Path(path).exists():
        raise SystemExit(f"missing tool or model: {path}")


def duration(path):
    out = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", str(path)],
        capture_output=True, text=True, check=True,
    )
    return float(out.stdout.strip())


def say(text, scale, target):
    subprocess.run(
        [PIPER, "--model", MODEL, "--length_scale", str(scale),
         "--output_file", str(target)],
        input=text, text=True, check=True,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return duration(target)


def make_bed(seconds, target):
    fade_out = max(seconds - 3, 0)
    subprocess.run(
        [FFMPEG, "-y", "-v", "error",
         "-f", "lavfi", "-i", f"sine=f=110:d={seconds}",
         "-f", "lavfi", "-i", f"sine=f=164.81:d={seconds}",
         "-f", "lavfi", "-i", f"sine=f=220:d={seconds}",
         "-f", "lavfi", "-i", f"anoisesrc=color=pink:d={seconds}:a=0.06",
         "-filter_complex",
         "[0:a]volume=0.30[a];[1:a]volume=0.20[b];[2:a]volume=0.12[c];"
         "[3:a]lowpass=f=1400,highpass=f=180,volume=0.5[d];"
         "[a][b][c][d]amix=inputs=4:duration=longest:normalize=0,"
         "tremolo=f=0.12:d=0.35,lowpass=f=900,"
         f"afade=t=in:st=0:d=2.5,afade=t=out:st={fade_out}:d=3",
         str(target)],
        check=True,
    )


def build(take_name, take):
    work = OUT / "vo-parts" / take_name
    work.mkdir(parents=True, exist_ok=True)
    inputs, filters, labels = [], [], []
    problems = []

    for index, scene in enumerate(take["scenes"], start=1):
        clip = work / f"scene{index:02d}.wav"
        seconds = say(scene["text"], scene["scale"], clip)
        window = scene["end"] - scene["start"]
        flag = "OVER" if seconds > window else "ok"
        print(
            f"  {take_name} scene {index}: {seconds:5.2f}s in a "
            f"{window:4.2f}s window  {flag}"
        )
        if seconds > window:
            problems.append(index)
        inputs += ["-i", str(clip)]
        delay_ms = int(round(scene["start"] * 1000))
        filters.append(f"[{index - 1}:a]adelay={delay_ms}|{delay_ms}[s{index}]")
        labels.append(f"[s{index}]")

    bed = work / "bed.wav"
    make_bed(take["bed_seconds"], bed)
    bed_index = len(take["scenes"])
    inputs += ["-i", str(bed)]

    mixed = OUT / f"mix-{take_name}.wav"
    n = len(labels)
    graph = ";".join(filters) + ";" + "".join(labels) + \
        f"[{bed_index}:a]volume=0.20[bed];" + \
        "".join(labels) + "[bed]amix=inputs=" + str(n + 1) + \
        ":duration=first:normalize=0,volume=1.0[mix]"

    subprocess.run(
        [FFMPEG, "-y", "-v", "error", *inputs,
         "-filter_complex",
         ";".join(filters)
         + ";" + f"[{bed_index}:a]volume=0.20[bed]"
         + ";" + "".join(labels) + "[bed]amix=inputs=" + str(n + 1)
         + ":duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[mix]",
         "-map", "[mix]", "-ar", "48000", "-t", str(take["duration"]),
         str(mixed)],
        check=True,
    )
    print(f"  wrote {mixed} ({duration(mixed):.2f}s)")
    if problems:
        print(f"  scenes over their window: {problems}", file=sys.stderr)
    return not problems


def main(argv):
    for path in (PIPER, MODEL, FFMPEG, FFPROBE):
        need(path)
    takes = json.loads(MANIFEST.read_text())
    wanted = argv[1:] or list(takes)
    ok = True
    for name in wanted:
        if name not in takes:
            raise SystemExit(f"no such take in the manifest: {name}")
        print(f"building {name}")
        ok = build(name, takes[name]) and ok
    return 0 if ok else 2


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
