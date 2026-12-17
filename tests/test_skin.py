"""Evaluate actual bone deformation on a small joint."""
from pathlib import Path
import sys
import unittest

try:
    import bpy
except ImportError:
    bpy = None


@unittest.skipUnless(bpy, "Install bpy for the skinning test")
class Skin(unittest.TestCase):
    def test_blended_joint(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
        from rigging import bind_skin, linkage
        bpy.ops.wm.read_factory_settings(use_empty=True)
        rig = linkage("Spine", [(0, 0, 0), (0, 0, 1), (0, 0, 2)], [[], []])
        mesh = bpy.data.meshes.new("Test surface")
        mesh.from_pydata([(0, 0, .1), (.1, 0, 1), (0, 0, 2)], [], [(0, 1, 2)])
        obj = bpy.data.objects.new("Skin", mesh)
        bpy.context.scene.collection.objects.link(obj)
        with self.assertRaises(ValueError):
            bind_skin(obj, rig, [{"Link 1": 1}, {}, {"Link 2": 1}])
        self.assertFalse(obj.vertex_groups)
        bind_skin(obj, rig, [{"Link 1": 1}, {"Link 1": 2, "Link 2": 3}, {"Link 2": 1}])
        self.assertAlmostEqual(obj.vertex_groups["Link 2"].weight(1), .6)
        tip = rig.pose.bones[-1]
        tip.rotation_mode = "XYZ"
        tip.rotation_euler.x = .55
        bpy.context.view_layer.update()
        evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
        verts = evaluated.data.vertices
        self.assertLess((verts[0].co - mesh.vertices[0].co).length, 1e-5)
        self.assertGreater((verts[2].co - mesh.vertices[2].co).length, .4)
        self.assertLess((verts[2].co - tip.tail).length, 1e-5)
