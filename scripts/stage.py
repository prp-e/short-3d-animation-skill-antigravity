"""Start a new Blender scene in a fresh background process."""
from pathlib import Path
import sys
import math
import bpy
from mathutils import Vector

sys.path.insert(0, str(Path(__file__).resolve().parent))
from story import load


def point(obj, target):
    obj.rotation_euler = (Vector(target) - obj.location).to_track_quat("-Z", "Y").to_euler()


def build(data, mesh, destination):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = 16
    scene.render.fps = data["fps"]
    scene.frame_start, scene.frame_end = 1, data["frames"]
    scene.render.resolution_x = data["width"]
    scene.render.resolution_y = data["height"]
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.filepath = "//frames/"
    scene.world = bpy.data.worlds.new("Fill")
    scene.world.color = (.055, .095, .15)
    if mesh.suffix.lower() == ".glb":
        bpy.ops.import_scene.gltf(filepath=str(mesh))
    elif mesh.suffix.lower() == ".ply":
        bpy.ops.wm.ply_import(filepath=str(mesh))
    else:
        raise ValueError("Expected GLB or PLY")
    bpy.context.view_layer.update()
    objects = [o for o in scene.objects if o.type == "MESH"]
    if not objects:
        raise ValueError("No mesh found")
    bounds = [obj.matrix_world @ Vector(v) for obj in objects for v in obj.bound_box]
    low = Vector(map(min, zip(*bounds)))
    high = Vector(map(max, zip(*bounds)))
    center = (low + high) / 2
    radius = (high - low).length / 2
    if radius <= 0:
        raise ValueError("Empty bounding box")
    for obj in objects:
        mesh_data = obj.data
        mesh_data.polygons.foreach_set("use_smooth", [True] * len(mesh_data.polygons))
        if not mesh_data.materials and len(mesh_data.color_attributes):
            mat = bpy.data.materials.new("Reconstructed color")
            mat.use_nodes = True
            tree = mat.node_tree
            color = tree.nodes.new("ShaderNodeVertexColor")
            color.layer_name = mesh_data.color_attributes[0].name
            tree.links.new(color.outputs["Color"], tree.nodes.get("Principled BSDF").inputs["Base Color"])
            mesh_data.materials.append(mat)
    for position, color, energy in [
        ((-3, -4, 4), (1, .82, .67), 440),
        ((3, -2, 1), (.58, .77, 1), 165),
        ((1, 2, 3), (1, .78, .51), 500),
    ]:
        bpy.ops.object.light_add(type="AREA", location=center + radius * Vector(position))
        lamp = bpy.context.object
        lamp.data.energy = energy * radius**2
        lamp.data.size = 3 * radius
        lamp.data.color = color
        point(lamp, center)
    bpy.ops.object.camera_add()
    camera = scene.camera = bpy.context.object
    camera.data.lens = 50
    camera.data.clip_start = radius * .01
    aspect = data["width"] / data["height"]
    distance = radius * 3.2 * max(aspect, 1/aspect)
    camera.data.clip_end = distance * 10
    for frame, angle in [(1, -.14), (data["frames"], .14)]:
        camera.location = center + distance * Vector((math.sin(angle), -math.cos(angle), .08))
        point(camera, center)
        for key in ("location", "rotation_euler"):
            camera.keyframe_insert(key, frame=frame)
    for start, _, text in data["cues"]:
        scene.timeline_markers.new(text[:48], frame=1 + round(start * data["fps"]))
    scene.frame_set(1)
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=True)


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
    story, mesh, output = args
    build(load(story), Path(mesh).resolve(strict=True), Path(output).resolve())
