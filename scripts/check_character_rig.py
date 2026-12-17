"""Run in a fresh Blender Python process. Creates one weighted adult character."""
import bpy
import importlib

def build():
    for addon in ("rigify", "bl_ext.user_default.mpfb"):
        if addon not in bpy.context.preferences.addons:
            bpy.ops.preferences.addon_enable(module=addon)
    services = "bl_ext.user_default.mpfb.services."
    human = importlib.import_module(services + "humanservice").HumanService
    target = importlib.import_module(services + "targetservice").TargetService
    rigging = importlib.import_module(services + "rigservice").RigService
    settings = target.get_default_macro_info_dict()
    settings.update(gender=0.0, age=0.52)
    body = human.create_human(macro_detail_dict=settings)
    meta = human.add_builtin_rig(body, "rigify.human_toes")
    rig = rigging.generate_rigify_rig(meta)
    assert rig and any(m.type == "ARMATURE" and m.object == rig for m in body.modifiers)
    return body, rig

def positions(body):
    bpy.context.view_layer.update()
    mesh = body.evaluated_get(bpy.context.evaluated_depsgraph_get()).data
    return [v.co.copy() for v in mesh.vertices]

if __name__ == "__main__":
    body, rig = build()
    head = rig.pose.bones["head"]
    before = positions(body)
    head.rotation_mode = "XYZ"
    head.rotation_euler.z = 0.3
    after = positions(body)
    head.rotation_euler.z = 0
    moved = sum((x-y).length > 0.001 for x,y in zip(before, after))
    assert moved > 50 and len(before) == len(after)
    print("Rig bones", len(rig.pose.bones), "moved vertices", moved)
