"""Regression tests for baked angular motion."""
from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from joint_dynamics import driven_joint


def motor(track, fps=30, **options):
    settings = dict(frequency=3, damping=0.55, limits=(-1, 1))
    return driven_joint(track, fps, **{**settings, **options})


class JointMotion(unittest.TestCase):
    def test_follow_through(self):
        angles = motor([0] + [0.5] * 60)
        self.assertTrue(0 < angles[1] < 0.5 < max(angles))
        self.assertAlmostEqual(angles[-1], 0.5, places=5)

    def test_limits_and_pin_release(self):
        angles = motor([0, 5, 5, 5, 0, 0, 0], pins={4: 0})
        self.assertEqual(max(angles), 1)
        self.assertEqual(angles[4:], [0, 0, 0])

    def test_inertia_and_gravity(self):
        self.assertLess(motor([0, 0], parent=[0, 0.2], carry=0.5)[1], 0)
        self.assertLess(motor([0.3, 0.3], gravity=10)[1], 0.3)

    def test_same_gesture_at_two_frame_rates(self):
        def gesture(fps):
            return motor([min(i / fps, 0.5) for i in range(fps + 1)], fps)
        for a, b in zip(gesture(30), gesture(60)[::2]):
            self.assertAlmostEqual(a, b, delta=0.005)

    def test_bad_input(self):
        for args in (dict(fps=0), dict(parent=[1]), dict(pins={2: 0}),
                     dict(substeps=1.5), dict(frequency=200), dict(damping=float("nan"))):
            with self.subTest(args=args), self.assertRaises(ValueError):
                motor([0, 0], **args)
