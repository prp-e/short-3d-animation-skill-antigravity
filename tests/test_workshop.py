"""Integration checks with optional standalone bpy. Use a fresh test process."""
import sys
import unittest
from pathlib import Path

try:
    import bpy
except ImportError:
    bpy = None


@unittest.skipUnless(bpy, "Install bpy to evaluate the Blender example")
class Workshop(unittest.TestCase):
    def test_motion_and_cuts(self):
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "examples"))
        import workshop
        scene = workshop.build()
        objects = scene.objects
        arm = objects["Lamp arm"]
        ball = objects["Ball"]
        swivel = objects["Swivel"]
        self.assertEqual(len(arm.pose.bones), 2)
        self.assertEqual(scene.frame_end, 180)
        lights = {}
        for f in range(1, scene.frame_end + 1):
            scene.frame_set(f)
            self.assertEqual(scene.camera.name, "Room" if f < 55 else
                             "Mechanism" if f < 109 else "Shadow")
            tip = arm.matrix_world @ arm.pose.bones[-1].tail
            self.assertLess((swivel.matrix_world.translation - tip).length, 1e-5)
            lights[f] = objects["Filament"].matrix_world.translation.copy()
            self.assertAlmostEqual((lights[f] - tip).length, .19, places=5)
            self.assertAlmostEqual(ball.location.z, .115, places=5)
            self.assertAlmostEqual(ball.location.x - .03,
                                   .115 * (ball.rotation_euler.y - .785), places=5)
            if f >= 42:
                self.assertAlmostEqual(ball.location.x, .03, places=5)
        self.assertGreater(lights[180].x - lights[109].x, .2)


if __name__ == "__main__":
    unittest.main()
