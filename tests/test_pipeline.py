"""Portable smoke tests without model downloads."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPTS = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS))
import story
from provenance import verify


class Pipeline(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="short 3d ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.source = self.root / "story.json"
        self.data = json.loads((SCRIPTS.parent / "examples" / "story.json").read_text())

    def load(self):
        self.source.write_text(json.dumps(self.data), encoding="utf-8")
        return story.load(self.source)

    def test_subtitles(self):
        data = self.load()
        self.assertEqual(data["frames"], 180)
        target = self.root / "captions.srt"
        story.subtitles(data, target)
        text = target.read_text(encoding="utf-8")
        self.assertIn("00:00:00,100 --> 00:00:02,800", text)
        self.assertIn(self.data["cues"][1][2], text)

    def test_bad_timing(self):
        for start, end in [(2, 4), (3, 7), (3, 3.01), (4, 3)]:
            self.data["cues"][1][:2] = start, end
            with self.assertRaises(ValueError):
                self.load()

    def test_runner_paths(self):
        runner = self.root / "mock runner.py"
        runner.write_text("""
import sys
from pathlib import Path
if '--out' in sys.argv:
    output = Path(sys.argv[sys.argv.index('--out') + 1]) / 'input image.ply'
else:
    output = Path(sys.argv[sys.argv.index('--output-dir') + 1]) / '0' / 'mesh.glb'
output.parent.mkdir(exist_ok=True)
output.write_bytes(b'mock')
""", encoding="utf-8")
        image = self.root / "input image.png"
        image.touch()
        for kind in ("glb", "ply"):
            command = [sys.executable, str(SCRIPTS / "mesh.py"), str(runner), str(image),
                       str(self.root / kind)]
            if kind == "ply":
                command.append("--ply")
            result = subprocess.check_output(command, text=True)
            mesh = Path(result.strip())
            self.assertEqual(mesh.suffix, "." + kind)
            verify(image, mesh)
            mesh.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                verify(image, mesh)
            mesh.write_bytes(b"mock")
            image.write_bytes(b"changed")
            with self.assertRaises(ValueError):
                verify(image, mesh)
            image.write_bytes(b"")


if __name__ == "__main__":
    unittest.main()
