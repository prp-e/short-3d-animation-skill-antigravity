"""Reconstruction integrity and Blender round-trip checks with synthetic assets."""
from pathlib import Path
import tempfile
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

try:
    import bpy
except ImportError:
    bpy = None


@unittest.skipUnless(bpy, "Install bpy for the Blender import test")
class Reconstruction(unittest.TestCase):
    def test_packed_sources_and_motion(self):
        from reconstruction import import_subject, check_sources, register_rebuild, check_rebuilds
        from rigging import key

        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            bpy.ops.wm.read_factory_settings(use_empty=True)
            png = root / "switch.png"
            ref = bpy.data.images.new("Reference", width=8, height=8)
            ref.filepath_raw = str(png)
            ref.file_format = "PNG"
            ref.save()
            bpy.ops.mesh.primitive_cube_add()
            original = bpy.context.object
            bpy.ops.wm.ply_export(filepath=str(root / "test.ply"))
            bpy.ops.export_scene.gltf(filepath=str(root / "test.glb"), export_format="GLB")
            switch, = import_subject("Switch", png, root / "test.ply")
            lamp, = import_subject("Lamp", png, root / "test.glb")
            self.assertNotEqual(switch, lamp)
            self.assertIn(original.name, bpy.context.scene.objects)
            with self.assertRaises(ValueError):
                register_rebuild(switch, switch.copy())
            bpy.ops.mesh.primitive_cube_add()
            rebuilt = register_rebuild(switch, bpy.context.object)
            self.assertTrue(switch.hide_render)
            self.assertFalse(rebuilt.hide_render)
            key(rebuilt, "location", [(1, (0, 0, 0)), (5, (0, 0, -.05))])
            name = rebuilt.name
            dest = str(root / "set.blend")
            bpy.ops.wm.save_as_mainfile(filepath=dest)
            png.unlink()
            bpy.ops.wm.open_mainfile(filepath=dest)
            scene = bpy.context.scene
            check_sources(scene, {"Switch", "Lamp"})
            check_rebuilds(scene, {"Switch"})
            with self.assertRaises(ValueError):
                check_rebuilds(scene, {"Lamp"})
            model = scene.objects[name]
            model["mesh_sha256"] = "changed"
            with self.assertRaises(ValueError):
                check_rebuilds(scene, {"Switch"})
            with self.assertRaises(ValueError):
                check_sources(scene, {"Sofa"})
            scene.frame_set(5)
            self.assertAlmostEqual(scene.objects[name].matrix_world.translation.z, -.05)
            scene.objects[name]["image_sha256"] = "changed"
            with self.assertRaises(ValueError):
                check_sources(scene, {"Switch"})
