"""Rig two isolated TripoSR props in a furnished room. Run in a fresh process."""
import argparse
from math import radians
from pathlib import Path
import sys

import bpy
from mathutils import Matrix

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / "scripts"))
from reconstruction import check_sources, import_subject
from rigging import key, shot
from workshop import light, material, part


def place(label, png, path, center, span, axis, yaw):
    objects = import_subject(label, png, path)
    if len(objects) != 1:
        raise ValueError(f"Fit {label} as one connected asset for this example")
    obj = objects[0]
    transform = Matrix.Rotation(radians(yaw), 4, 'Z') @ obj.matrix_world
    obj.parent = None
    obj.matrix_world = Matrix.Identity(4)
    obj.data.transform(transform)
    obj.data.update()
    bpy.context.view_layer.update()
    bounds = list(zip(*obj.bound_box))
    origin = [(min(a) + max(a)) / 2 for a in bounds]
    origin[2] = min(bounds[2])
    scale = span / (max(bounds[axis]) - min(bounds[axis]))
    obj.data.transform(Matrix.Scale(scale, 4) @ Matrix.Translation([-v for v in origin]))
    obj.location = center
    return obj


def build(args):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = "CYCLES"
    s.cycles.samples = 24
    s.render.resolution_x, s.render.resolution_y = 720, 1280
    s.render.resolution_percentage = 100
    s.render.fps, s.frame_end = 30, 180
    s.render.filepath = "//frames/"
    s.render.image_settings.file_format = "PNG"
    s.world = bpy.data.worlds.new("Evening")
    s.world.color = (.04, .06, .12)
    wood = material("Wood", (.32, .13, .06))
    wall = material("Wall", (.02, .10, .14))
    for j in range(-12, 8):
        part("Floorboard", (0, j*.2, -.025), (4, .199, .05), wood)
    part("Wall", (0, 1, 1), (4, .12, 4), wall)
    part("Table", (.13, .34, .54), (.78, .54, .06), wood)
    for x in (-.18, .44):
        for y in (.16, .52):
            part("Leg", (x, y, .255), (.056, .056, .51), wood)
    place("Lamp", args.lamp_png, args.lamp_mesh, (.13, .34, .57), .45, 2, args.lamp_yaw)
    pedal = place("Pedal", args.pedal_png, args.pedal_mesh, (0, -.14, 0), .28, 0, args.pedal_yaw)
    cord = bpy.data.curves.new("Flex", "CURVE")
    cord.dimensions = "3D"
    cord.bevel_depth = .005
    path = cord.splines.new("BEZIER")
    points = [(.12, -.14, .035), (.27, -.1, .006), (.34, .27, .006),
              (.32, .66, .072), (.24, .64, .5), (.21, .58, .58), (.13, .34, .58)]
    path.bezier_points.add(len(points) - 1)
    for point, co in zip(path.bezier_points, points):
        point.co = co
        point.handle_left_type = point.handle_right_type = "AUTO"
    cord.materials.append(material("Insulation", (.01, .01, .015)))
    s.collection.objects.link(bpy.data.objects.new("Lamp cord", cord))
    # Fit a hinge deformation to the raised tread. Keep the low base still.
    pedal.shape_key_add(name="Rest")
    press = pedal.shape_key_add(name="Press")
    height = max(v.co.z for v in press.data)
    for v in press.data:
        tread = min(1, max(0, (v.co.z / height - .35) / .42))
        lever = min(1, max(0, (.09 - v.co.x) / .19))
        v.co.z -= .24 * height * tread * lever
    key(press, "value", [(1, 0), (65, 0), (77, 1), (92, 1), (104, 0)])
    light("Window", (-1, -.6, 1.65), 35, (.48, .72, 1), 1.2)
    pool = light("Lamp spill", (.13, .17, .87), 0, (1, .58, .24), .09, "POINT")
    key(pool.data, "energy", [(1, 0), (76, 0), (78, 42), (83, 33)])
    shot(s, "Room", 1, 45, (.51, -2.25, .92), (.22, -1.95, .82), (.07, .16, .52), 30)
    shot(s, "Tread", 46, 94, (-.41, -.78, .32), (-.12, -.77, .23), (0, -.14, .06), 34)
    shot(s, "Lit room", 95, 180, (.22, -1.95, .82), (.54, -2.3, .92), (.07, .16, .52), 30)
    s.frame_set(1)
    check_sources(s, {"Lamp", "Pedal"})
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=str(args.output.resolve()), compress=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("lamp_png", "lamp_mesh", "pedal_png", "pedal_mesh", "output"):
        parser.add_argument(name, type=Path)
    parser.add_argument("--lamp-yaw", type=float, default=-90)
    parser.add_argument("--pedal-yaw", type=float, default=-90)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:] if "--" in sys.argv else None)
    if args.output.exists():
        raise FileExistsError(args.output)
    args.output.parent.mkdir(exist_ok=True, parents=True)
    build(args)
