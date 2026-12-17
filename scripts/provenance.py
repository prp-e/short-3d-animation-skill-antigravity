"""Pair a TripoSR result with its input without storing local paths."""
import hashlib
import json
from pathlib import Path


def digest(path):
    result = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(chunk)
    return result.hexdigest()


def record(image, mesh):
    return {"image_sha256": digest(image), "mesh_sha256": digest(mesh)}


def verify(image, mesh):
    """Check a reconstruction when a matching sidecar is available."""
    pair = record(image, mesh)
    sidecar = Path(str(mesh) + ".json")
    if sidecar.exists() and json.loads(sidecar.read_text(encoding="utf-8")) != pair:
        raise ValueError(f"Image or mesh differs from the original reconstruction: {mesh}")
    return pair
