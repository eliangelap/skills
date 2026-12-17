import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from prepare_release import MANIFEST, next_version, prepare


class ReleaseTest(unittest.TestCase):
    def test_patch_and_migration(self):
        self.assertEqual(next_version("1.0.0", "1.0.4"), "1.0.5")
        self.assertEqual(next_version("2.3.9", "2.3.9"), "2.3.10")

    def test_first_release_or_pending_version(self):
        self.assertEqual(next_version("1.0.0", None), "1.0.0")
        self.assertEqual(next_version("2.0.0", "1.0.9"), "2.0.0")
        self.assertEqual(next_version("1.0.5", "1.0.4"), "1.0.5")

    def test_invalid_version(self):
        for value in ("1.2", "1.0.01", "latest", None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                next_version(value, "1.0.4")

    def test_sync_before_comparison_and_no_duplicate(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / MANIFEST
            path.parent.mkdir()
            path.write_text(json.dumps({"version": "1.0.4", "skills": ["./old/"]}))
            (root / "new").mkdir()
            (root / "new/SKILL.md").touch()

            def changed(version, paths):
                self.assertEqual(version, "1.0.4")
                self.assertIn("./new/", paths)
                self.assertIn(MANIFEST, paths)
                return True

            self.assertEqual(prepare(root, "1.0.4", changed), "1.0.5")
            data = json.loads(path.read_text())
            self.assertEqual(data["skills"], ["./new/"])
            self.assertEqual(data["version"], "1.0.5")
            self.assertIsNone(prepare(root, "1.0.5", lambda *_: False))
            self.assertEqual(data, json.loads(path.read_text()))
