"""Check the shared timeline and write UTF-8 subtitles."""
import json
import math
from pathlib import Path
import sys


def load(path):
    data = json.loads(Path(path).read_text(encoding="utf-8-sig"))
    for name in ("width", "height", "fps"):
        if type(data[name]) is not int or data[name] < 1:
            raise ValueError(f"{name} must be a positive integer")
    if data["width"] % 2 or data["height"] % 2:
        raise ValueError("Use even image dimensions for H.264")
    duration = data["seconds"]
    frames = round(duration * data["fps"])
    if frames < 1 or not math.isclose(frames / data["fps"], duration, abs_tol=1e-8):
        raise ValueError("Duration must contain an exact number of frames")
    if not data["cues"]:
        raise ValueError("Supply at least one caption")
    last = 0
    for start, end, text in data["cues"]:
        if not (last <= start < end <= duration and text.strip() and
                end - start >= 1 / data["fps"] - 1e-9):
            raise ValueError(f"Check cue timing or text near {start}")
        last = end
    data["frames"] = frames
    return data


def stamp(seconds):
    minutes, ms = divmod(round(seconds * 1000), 60000)
    hours, minutes = divmod(minutes, 60)
    return f"{hours:02}:{minutes:02}:{ms // 1000:02},{ms % 1000:03}"


def subtitles(data, path):
    with Path(path).open("w", encoding="utf-8", newline="") as stream:
        for i, (start, end, text) in enumerate(data["cues"], 1):
            stream.write(f"{i}\n{stamp(start)} --> {stamp(end)}\n{text.strip()}\n\n")


if __name__ == "__main__":
    timeline = load(sys.argv[1])
    subtitles(timeline, sys.argv[2])
    print(timeline["frames"], "frames")
