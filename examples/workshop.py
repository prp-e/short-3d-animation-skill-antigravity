"""Build the shadow demonstration in a fresh Blender process."""
from math import pi
from pathlib import Path
import sys
import bpy
from mathutils import Quaternion, Vector

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from rigging import follow_tip, frame, key, linkage, pivot, shot
from story import load


def material(name, color, metal=0, glow=0):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*color, 1)
    shader.inputs["Metallic"].default_value = metal
    shader.inputs["Roughness"].default_value = .36
    if glow:
        shader.inputs["Emission Color"].default_value = (*color, 1)
        shader.inputs["Emission Strength"].default_value = glow
    return mat


def part(name, pos, size, mat, kind="block"):
    mesh = bpy.ops.mesh
    if kind == "block":
        mesh.primitive_cube_add(size=1)
    elif kind == "ball":
        mesh.primitive_uv_sphere_add(segments=48, ring_count=32, radius=1)
        bpy.ops.object.shade_smooth()
    elif kind == "shade":
        mesh.primitive_cone_add(vertices=64, radius1=1, radius2=.38,
                               depth=1, end_fill_type="NOTHING")
    else:
        mesh.primitive_cylinder_add(vertices=64, radius=1, depth=1)
    obj = bpy.context.object
    obj.name, obj.location, obj.scale = name, pos, size
    obj.data.materials.append(mat)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if kind == "shade":
        obj.modifiers.new("Enamel shell", "SOLIDIFY").thickness = .004
    if kind != "ball":
        edge = obj.modifiers.new("Edge highlights", "BEVEL")
        edge.width, edge.segments = min(.008, min(size) / 5), 3
    return obj


def light(name, pos, power, color, radius, kind="AREA"):
    bpy.ops.object.light_add(type=kind, location=pos)
    obj = bpy.context.object
    obj.name, obj.data.energy, obj.data.color = name, power, color
    if kind == "AREA":
        obj.data.size = radius
        obj.rotation_euler = (-Vector(pos)).to_track_quat("-Z", "Y").to_euler()
    else:
        obj.data.shadow_soft_size = radius
    return obj


def build():
    data = load(HERE / "shadow.json")
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.samples = 32
    scene.cycles.use_denoising = True
    scene.render.resolution_x, scene.render.resolution_y = data["width"], data["height"]
    scene.render.resolution_percentage = 100
    scene.render.fps, scene.frame_end = data["fps"], data["frames"]
    scene.render.filepath = "//frames/"
    scene.render.image_settings.file_format = "PNG"
    scene.world = bpy.data.worlds.new("Twilight")
    scene.world.color = (.04, .06, .12)
    wood = material("Beech", (.47, .24, .093))
    blue = material("Petrol wall", (.024, .106, .164))
    black = material("Powder coat", (.018, .035, .053), .3)
    brass = material("Brass", (.78, .39, .095), .72)
    red = material("Vermilion enamel", (.75, .045, .014), .22)
    ivory = material("Ivory", (.94, .79, .53))
    glass = material("Lit glass", (1, .68, .28), glow=4)
    for i in range(-4, 6):
        part("Bench plank", (0, i*.23, -.04), (3, .229, .08), wood)
    part("Wall", (0, 1.08, .9), (4, .1, 3), blue)
    for z in (.22, .89, 1.56):
        part("Shelf", (0, .87, z), (3, .31, .035), wood)
        for i in range(13):
            height = .24 + (i*7 % 5)*.043
            part("Manual", (-.93+i*.124, .84, z+.018+height/2),
                 (.118, .18, height), [black, blue, ivory, red][i % 4])
    light("Window", (-1.6, -.9, 1.7), 45, (.53, .78, 1), 1.4)
    light("Rim", (.85, .58, 1.45), 38, (.56, .8, 1), .65)
    joints = [(-.36, .27, .08), (-.54, .27, .57), (.03, .27, .91)]
    part("Foot", (-.36, .27, .04), (.16, .16, .08), black, "round")
    sections = []
    for a, b in zip(joints, joints[1:]):
        delta = Vector(b) - Vector(a)
        bar = part("Arm", Vector(a)+delta/2, (.056, .054, delta.length), red)
        bar.rotation_euler = delta.to_track_quat("Z", "Y").to_euler()
        bolt = part("Axle", a, (.052, .052, .089), brass, "round")
        bolt.rotation_euler.x = pi/2
        sections.append([bar, bolt])
    rig = linkage("Lamp arm", joints, sections)
    for bone, angle in zip(rig.pose.bones, (.52, -.24)):
        bone.rotation_mode = "QUATERNION"
        axis = bone.bone.matrix_local.to_3x3().inverted() @ Vector((0, 1, 0))
        key(bone, "rotation_quaternion", [(f, Quaternion(axis, v*angle))
            for f, v in [(1, -.37), (47, -.37), (106, -.03), (161, 1), (174, .96)]])
    head = Vector(joints[-1])
    shade = part("Reflector", head-Vector((0, 0, .122)), (.184, .184, .23), red, "shade")
    cap = part("Socket", head, (.071, .071, .074), brass, "round")
    bulb = part("Bulb", head-Vector((0, 0, .18)), (.075,)*3, glass, "ball")
    bulb.visible_shadow = False
    source = light("Filament", head-Vector((0, 0, .19)), 49, (1, .72, .4), .024, "POINT")
    hinge = pivot("Swivel", head, [shade, cap, bulb, source])
    follow_tip(hinge, rig)
    key(hinge, "rotation_euler", [(1, (-.44, -.18, 0)), (47, (-.44, -.18, 0)),
                                 (106, (-.44, .04, 0)),
                                 (163, (-.44, .46, 0)), (177, (-.44, .42, 0))])
    ball = part("Ball", (0, 0, 0), (.115,)*3, ivory, "ball")
    ball.data.materials.append(red)
    for poly in ball.data.polygons:
        if abs(poly.center.z) < .024:
            poly.material_index = 1
    for f, x in [(1, .39), (16, .14), (31, .04), (42, .03), (180, .03)]:
        key(ball, "location", [(f, (x, -.045, .115))])
        key(ball, "rotation_euler", [(f, (0, .785 + (x-.03)/.115, 0))])
    _, second, third = [frame(cue[0], data["fps"]) for cue in data["cues"]]
    shot(scene, "Room", 1, second-1, (.72, -2.72, 1.17), (.42, -2.33, 1.05),
         (-.09, .12, .43), 34)
    shot(scene, "Mechanism", second, third-1, (.31, -1.32, .44), (.36, -1.12, .62),
         (-.03, .27, .735), 43)
    shot(scene, "Shadow", third, scene.frame_end, (.15, -1.09, 1.09), (.13, -.81, .97),
         (-.04, -.12, .067), 48, 7)
    scene.frame_set(1)
    return scene


if __name__ == "__main__":
    args = sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else sys.argv[1:]
    destination = Path(args[0]).resolve()
    if destination.exists():
        raise FileExistsError(destination)
    destination.parent.mkdir(parents=True, exist_ok=True)
    build()
    bpy.ops.wm.save_as_mainfile(filepath=str(destination), compress=True)
