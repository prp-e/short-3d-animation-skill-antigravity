"""Render neighboring frames at camera cuts and user-specified contacts."""
import argparse
from pathlib import Path
import sys
import bpy


def review(source, directory, contacts, percent):
    if not 1 <= percent <= 100:
        raise ValueError("Choose a preview percentage from 1 to 100")
    bpy.ops.wm.open_mainfile(filepath=str(source.resolve(strict=True)))
    scene = bpy.context.scene
    first, last = scene.frame_start, scene.frame_end
    if any(f < first or f > last for f in contacts):
        raise ValueError("Contact outside the scene frame range")
    events = {first, last, *contacts}
    events.update(m.frame for m in scene.timeline_markers if m.camera)
    frames = sorted({f + step for f in events for step in (-2, -1, 0, 1, 2)
                     if first <= f + step <= last})
    directory = directory.resolve()
    directory.mkdir(parents=True, exist_ok=False)
    scene.render.resolution_percentage = percent
    scene.render.image_settings.file_format = "PNG"
    scene.render.use_sequencer = False
    if scene.render.engine == "CYCLES":
        scene.cycles.samples = min(6, scene.cycles.samples)
    for f in frames:
        scene.frame_set(f)
        scene.render.filepath = str(directory / f"{f:04d}.png")
        bpy.ops.render.render(write_still=True)
    return frames


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("scene", type=Path)
    parser.add_argument("directory", type=Path)
    parser.add_argument("contacts", nargs="*", type=int)
    parser.add_argument("--percent", type=int, default=25)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else None)
    print(review(args.scene, args.directory, args.contacts, args.percent))
