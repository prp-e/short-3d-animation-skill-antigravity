"""Bring TripoSR outputs into a working Blender set without resetting it."""
import hashlib
from pathlib import Path

import bpy

from provenance import verify


def import_subject(label, image, mesh):
    """Import one reconstruction. Return all its mesh objects in name order."""
    image = Path(image).resolve(strict=True)
    mesh = Path(mesh).resolve(strict=True)
    suffix = mesh.suffix.lower()
    if suffix not in {".glb", ".ply"}:
        raise ValueError("Expected a TripoSR GLB or PLY")
    hashes = verify(image, mesh)
    source = bpy.data.images.load(str(image), check_existing=False)
    source.pack()
    before = set(bpy.data.objects)
    if suffix == ".glb":
        bpy.ops.import_scene.gltf(filepath=str(mesh))
    else:
        bpy.ops.wm.ply_import(filepath=str(mesh))
    parts = sorted((o for o in bpy.data.objects if o not in before and
                    o.type == "MESH" and len(o.data.polygons)), key=lambda o: o.name)
    if not parts:
        raise ValueError(f"No mesh faces in {mesh.name}")
    for i, obj in enumerate(parts, 1):
        obj.name = f"TripoSR • {label} • {i}"
        obj["subject"] = label
        obj["reference"] = source
        for key, value in hashes.items():
            obj[key] = value
        data = obj.data
        if not data.materials and data.color_attributes:
            mat = bpy.data.materials.new(label)
            mat.use_nodes = True
            tree = mat.node_tree
            color = tree.nodes.new("ShaderNodeVertexColor")
            color.layer_name = data.color_attributes[0].name
            shader = tree.nodes.get("Principled BSDF")
            tree.links.new(color.outputs["Color"], shader.inputs["Base Color"])
            data.materials.append(mat)
    bpy.context.view_layer.update()
    return parts


def check_sources(scene, labels):
    """Check that the requested subjects retain their packed reference bytes."""
    checked = set()
    for obj in scene.objects:
        if obj.type != "MESH" or obj.get("subject") not in labels:
            continue
        source = obj.get("reference")
        if not source or not source.packed_file:
            raise ValueError(f"Missing packed reference for {obj.name}")
        digest = hashlib.sha256(source.packed_file.data).hexdigest()
        if digest != obj.get("image_sha256"):
            raise ValueError(f"Changed reference for {obj.name}")
        checked.add(obj["subject"])
    missing = set(labels) - checked
    if missing:
        raise ValueError(f"Missing reconstructed subjects: {sorted(missing)}")


def register_rebuild(source, model):
    """Link a newly modeled Blender surface to one verified TripoSR part."""
    if source.type != "MESH" or model.type != "MESH" or source.data == model.data:
        raise ValueError("Build a separate mesh for the animated surface")
    if not model.data.polygons or model.get("rebuild_source") or source.get("rebuild_source"):
        raise ValueError("Expected an imported source and an unregistered surface")
    if any(key not in source for key in ("subject", "reference", "image_sha256", "mesh_sha256")):
        raise ValueError("Import the source with import_subject first")
    if model.parent == source:
        raise ValueError("Keep the rig independent of the hidden source")
    for key in ("subject", "reference", "image_sha256", "mesh_sha256"):
        model[key] = source[key]
    model["rebuild_source"] = source
    source.hide_render = True
    source.hide_set(True)
    return model


def check_rebuilds(scene, labels):
    """Check links after reopening. Inspect rendered likeness and motion separately."""
    labels = set(labels)
    check_sources(scene, labels)
    missing = labels.copy()
    for model in scene.objects:
        label = model.get("subject")
        if label not in labels or "rebuild_source" not in model:
            continue
        src = model.get("rebuild_source")
        if (not src or scene.objects.get(src.name) != src or not src.hide_render
                or src.type != "MESH" or model.type != "MESH"
                or src.data == model.data or not model.data.polygons
                or any(src.get(k) != model.get(k) for k in
                       ("subject", "reference", "image_sha256", "mesh_sha256"))):
            raise ValueError(f"Broken reconstruction link for {model.name}")
        missing.discard(label)
    if missing:
        raise ValueError(f"Missing rebuilt surfaces for {sorted(missing)}")
