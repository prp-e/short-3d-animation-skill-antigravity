"""Run an installed TripoSR in its own environment."""
import argparse
import json
from provenance import record
from pathlib import Path
import subprocess
import sys


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("runner", type=Path, help="upstream run.py or a compatible PLY script")
    parser.add_argument("image", type=Path)
    parser.add_argument("output", type=Path, help="new directory for one asset")
    parser.add_argument("--python", default=sys.executable)
    parser.add_argument("--ply", action="store_true", help="use --out and --resolution")
    parser.add_argument("--resolution", type=int, default=256)
    args = parser.parse_args()
    runner = args.runner.resolve(strict=True)
    image = args.image.resolve(strict=True)
    dest = args.output.resolve()
    dest.mkdir(parents=True, exist_ok=False)
    if args.ply:
        options = ["--out", str(dest), "--resolution", str(args.resolution)]
        mesh = dest / (image.stem + ".ply")
    else:
        options = ["--output-dir", str(dest), "--model-save-format", "glb",
                   "--mc-resolution", str(args.resolution)]
        mesh = dest / "0" / "mesh.glb"
    subprocess.run([args.python, str(runner), str(image), *options], check=True)
    if not mesh.is_file() or not mesh.stat().st_size:
        raise SystemExit(f"Runner did not produce {mesh}")
    Path(str(mesh) + ".json").write_text(json.dumps(record(image, mesh)), encoding="utf-8")
    print(mesh)


if __name__ == "__main__":
    main()
