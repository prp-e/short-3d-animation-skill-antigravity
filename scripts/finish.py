"""Burn captions into numbered Blender PNGs and verify the MP4."""
import argparse
import json
from pathlib import Path
import subprocess
import wave
from PIL import Image, ImageDraw, ImageFont
from story import load, subtitles


def caption(text, font_path, width, height):
    layer = Image.new("RGBA", (width, height))
    draw = ImageDraw.Draw(layer)
    base = min(width, height)
    for size in range(round(base * .078), max(5, round(base * .031)), -1):
        font = ImageFont.truetype(str(font_path), size)
        lines = []
        for paragraph in text.splitlines():
            line = ""
            for word in paragraph.split():
                trial = (line + " " + word).strip()
                if line and font.getlength(trial) > width * .86:
                    lines.append(line)
                    line = word
                else:
                    line = trial
            if line:
                lines.append(line)
        if len(lines) <= 2 and max(map(font.getlength, lines)) <= width * .86:
            break
    else:
        raise ValueError(f"Split long caption into shorter timed phrases: {text}")
    for i, line in enumerate(lines):
        y = height * .8 + (i - (len(lines) - 1) / 2) * size * 1.24
        draw.text((width / 2, y), line, font=font, anchor="mm",
                  fill="#ffda47" if i else "white", stroke_width=max(1, round(size * .08)),
                  stroke_fill="#0e1120")
    return layer


def verify(path, data):
    raw = subprocess.check_output(["ffprobe", "-v", "error", "-show_streams",
                                   "-of", "json", str(path)])
    streams = {s["codec_type"]: s for s in json.loads(raw)["streams"]}
    video = streams["video"]
    if (int(video["nb_frames"]) != data["frames"] or
            video["width"] != data["width"] or video["height"] != data["height"]):
        raise ValueError("Unexpected frame count or resolution")
    for kind in ("audio", "video"):
        if abs(float(streams[kind]["duration"]) - data["seconds"]) > .05:
            raise ValueError(f"Unexpected {kind} duration")
    subprocess.run(["ffmpeg", "-v", "error", "-xerror", "-i", str(path),
                    "-f", "null", "-"], check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("story", "frames", "wav", "font", "output"):
        parser.add_argument(key, type=Path)
    args = parser.parse_args()
    data = load(args.story)
    width, height = data["width"], data["height"]
    with wave.open(str(args.wav), "rb") as wav:
        if abs(wav.getnframes() / wav.getframerate() - data["seconds"]) > .001:
            raise ValueError("Provide a full-length PCM WAV including pauses")
    if args.output.suffix.lower() != ".mp4":
        raise ValueError("Choose an MP4 destination")
    for number in range(1, data["frames"] + 1):
        path = args.frames / f"{number:04}.png"
        if not path.is_file():
            raise FileNotFoundError(path)
    if args.output.with_suffix(".srt").exists():
        raise FileExistsError("Choose a new stem to preserve the existing subtitle file")
    cmd = ["ffmpeg", "-v", "error", "-n", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{width}x{height}", "-r", str(data["fps"]), "-i", "-",
           "-i", str(args.wav), "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
           "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart",
           str(args.output)]
    cues = iter(data["cues"])
    end, overlay = 0, None
    with subprocess.Popen(cmd, stdin=subprocess.PIPE) as proc:
        for i in range(data["frames"]):
            t = i / data["fps"]
            if t >= end:
                start, end, text = next(cues, (float("inf"), float("inf"), ""))
                overlay = caption(text, args.font, width, height) if text else None
            with Image.open(args.frames / f"{i+1:04}.png") as source:
                if source.size != (width, height):
                    raise ValueError(f"Wrong resolution at frame {i+1}")
                frame = source.convert("RGB")
            if overlay is not None and t >= start:
                frame.paste(overlay, mask=overlay)
            proc.stdin.write(frame.tobytes())
    if proc.returncode:
        raise SystemExit(proc.returncode)
    verify(args.output, data)
    subtitles(data, args.output.with_suffix(".srt"))


if __name__ == "__main__":
    main()
