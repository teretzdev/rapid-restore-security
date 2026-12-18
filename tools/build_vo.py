#!/usr/bin/env python3
"""Build the voiceover one clip per scene, mix it with a music bed, and write
the scene times the video uses.

The voice sets the timing. Each scene gets its voice clip, measured, then
enough quiet after it to breathe. A scene can have a longer ``min`` time in
content.json when the picture needs more reading time. The result goes to
flyer-remotion/audio/timing.json, and the Remotion cuts, the HyperFrames cut
and the captions all read that file.

Usage:
  python3 tools/build_vo.py                 # build every take in content.json
  python3 tools/build_vo.py film32          # build one take

Needs the piper voice model and the ffmpeg binary. Run tools/setup_voice.sh
once to put them in tools/.voice/. Set PIPER, PIPER_MODEL, FFMPEG or FFPROBE
to use other copies.
"""

import json
import os
import pathlib
import shutil
import subprocess
import sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
CONTENT = ROOT / "content.json"

OUT = ROOT / "flyer-remotion" / "audio"
TIMING = OUT / "timing.json"
HF_VOICE = ROOT / "flyer-hyperframes" / "assets" / "audio" / "flyer-vo.wav"

# Quiet time after each voice line, in seconds.
TAIL = 0.35


def pick(env_name, *candidates):
    """Use the env var, then the copies in this repo, then the bare name."""
    value = os.environ.get(env_name)
    if value:
        return value
    for candidate in candidates:
        if candidate and pathlib.Path(candidate).exists():
            return str(candidate)
    return candidates[-1] if candidates else env_name.lower()


# tools/setup_voice.sh puts the voice tools in tools/.voice/. The /tmp paths are
# only for the box where the first cuts were made.
PIPER = pick("PIPER", ROOT / "tools/.voice/venv/bin/piper",
             "/tmp/venv/bin/piper", "piper")
MODEL = pick("PIPER_MODEL", ROOT / "tools/.voice/en_US-lessac-medium.onnx",
             "/tmp/voice/voice.onnx")
FFMPEG = pick("FFMPEG", ROOT / "flyer-remotion/node_modules/ffmpeg-static/ffmpeg",
              "/tmp/ff/node_modules/ffmpeg-static/ffmpeg", "ffmpeg")
FFPROBE = pick("FFPROBE",
               ROOT / "flyer-remotion/node_modules/ffprobe-static/bin/linux/x64/ffprobe",
               "/tmp/ff/node_modules/ffprobe-static/bin/linux/x64/ffprobe", "ffprobe")


def need(path):
    if pathlib.Path(path).exists() or shutil.which(path):
        return
    raise SystemExit(
        f"missing tool or model: {path}\n"
        "Run tools/setup_voice.sh, or set PIPER, PIPER_MODEL, FFMPEG, FFPROBE."
    )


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
    """Return the take's timing: total length and each scene's start and end."""
    work = OUT / "vo-parts" / take_name
    work.mkdir(parents=True, exist_ok=True)
    clips, scenes, clock = [], [], 0.0

    for index, scene in enumerate(take["scenes"], start=1):
        clip = work / f"{scene['key']}.wav"
        spoken = say(scene["say"], scene["scale"], clip)
        length = max(scene.get("min", 0.0), spoken + TAIL)
        start = round(clock, 3)
        end = round(clock + length, 3)
        clips.append((clip, start))
        scenes.append({"key": scene["key"], "start": start, "end": end,
                       "voice": round(spoken, 3)})
        clock = end
        print(f"  {take_name} {scene['key']}: voice {spoken:5.2f}s, "
              f"scene {start:5.2f} to {end:5.2f}s")

    total = scenes[-1]["end"]

    inputs = []
    for clip, _ in clips:
        inputs += ["-i", str(clip)]
    bed = work / "bed.wav"
    make_bed(total, bed)
    inputs += ["-i", str(bed)]

    filters, labels = [], []
    for i, (_, start) in enumerate(clips):
        delay_ms = int(round(start * 1000))
        filters.append(f"[{i}:a]adelay={delay_ms}|{delay_ms}[s{i + 1}]")
        labels.append(f"[s{i + 1}]")
    filters.append(f"[{len(clips)}:a]volume=0.20[bed]")
    mix = (
        "".join(labels) + "[bed]amix=inputs=" + str(len(clips) + 1)
        + ":duration=longest:normalize=0,loudnorm=I=-16:TP=-1.5:LRA=11[mix]"
    )

    mixed = OUT / f"mix-{take_name}.wav"
    subprocess.run(
        [FFMPEG, "-y", "-v", "error", *inputs,
         "-filter_complex", ";".join(filters + [mix]),
         "-map", "[mix]", "-ar", "48000", "-t", str(total), str(mixed)],
        check=True,
    )
    print(f"  wrote {mixed.name} ({duration(mixed):.2f}s)")
    return {"duration": total, "scenes": scenes}


def main(argv):
    sys.path.insert(0, str(HERE))
    for path in (PIPER, MODEL, FFMPEG, FFPROBE):
        need(path)
    content = json.loads(CONTENT.read_text())
    takes = content["takes"]
    wanted = argv[1:] or list(takes)
    timing = json.loads(TIMING.read_text()) if TIMING.exists() else {}
    for name in wanted:
        if name not in takes:
            raise SystemExit(f"no such take in content.json: {name}")
        print(f"building {name}")
        timing[name] = build(name, takes[name])
    TIMING.write_text(json.dumps(timing, indent=2) + "\n")
    print(f"wrote {TIMING.relative_to(ROOT)}")
    if "film32" in timing:
        shutil.copyfile(OUT / "mix-film32.wav", HF_VOICE)
        print(f"copied the voice to {HF_VOICE.relative_to(ROOT)}")
        import build_hyperframes
        build_hyperframes.main()
    import make_captions
    make_captions.main()
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
