"""Synthesize timed Kokoro narration without clipping words."""
import argparse
import wave
import numpy as np
from kokoro_onnx import Kokoro
from story import load


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("story")
    parser.add_argument("model")
    parser.add_argument("voices")
    parser.add_argument("output")
    parser.add_argument("--voice", default="af_heart")
    parser.add_argument("--lang", default="en-us")
    parser.add_argument("--speed", type=float, default=1.0)
    args = parser.parse_args()
    data = load(args.story)
    engine = Kokoro(args.model, args.voices)
    track = None
    for i, (start, end, text) in enumerate(data["cues"], 1):
        audio, rate = engine.create(" ".join(text.split()), voice=args.voice,
                                    speed=args.speed, lang=args.lang)
        if track is None:
            hz = rate
            track = np.zeros(round(hz * data["seconds"]), dtype=np.float32)
        a, b = round(hz * start), round(hz * end)
        if rate != hz or not len(audio) or not np.isfinite(audio).all():
            raise ValueError(f"Invalid audio at cue {i}")
        print(f"Cue {i} uses {len(audio)/hz:.2f}s of {end-start:.2f}s")
        if len(audio) > b - a:
            raise ValueError(f"Shorten cue {i}, extend it or adjust --speed")
        track[a:a+len(audio)] = audio
    with wave.open(args.output, "wb") as stream:
        stream.setparams((1, 2, hz, 0, "NONE", "NONE"))
        stream.writeframes((np.clip(track, -1, 1) * 32767).astype("<i2").tobytes())


if __name__ == "__main__":
    main()
