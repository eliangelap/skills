import json
import tempfile
import unittest
from pathlib import Path

from sync_skills import synchronize


class SyncSkillsTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.manifest = self.root / ".codex-plugin" / "plugin.json"
        self.manifest.parent.mkdir()
        self.metadata = {"name": "example", "version": "1.0.0", "skills": [], "interface": {"displayName": "Example"}}
        self.manifest.write_text(json.dumps(self.metadata), encoding="utf-8")

    def skill(self, name):
        directory = self.root / name
        directory.mkdir(parents=True)
        (directory / "SKILL.md").write_text("---\nname: example\n---\n", encoding="utf-8")
        return directory

    def registered(self):
        return json.loads(self.manifest.read_text(encoding="utf-8"))["skills"]

    def test_add_sorted_and_preserve_metadata(self):
        self.skill("zeta")
        self.skill("alpha")
        self.assertTrue(synchronize(self.root))
        self.assertEqual(self.registered(), ["./alpha/", "./zeta/"])
        self.assertEqual(json.loads(self.manifest.read_text(encoding="utf-8")),
                         {**self.metadata, "skills": ["./alpha/", "./zeta/"]})

    def test_remove_and_rename(self):
        old = self.skill("old")
        removed = self.skill("removed")
        synchronize(self.root)
        old.rename(self.root / "new")
        (removed / "SKILL.md").unlink()
        synchronize(self.root)
        self.assertEqual(self.registered(), ["./new/"])

    def test_ignore_hidden_nested_and_non_skill(self):
        self.skill(".system")
        self.skill("parent/nested")
        (self.root / "docs").mkdir()
        self.assertTrue(synchronize(self.root))
        self.assertEqual(self.registered(), [])

    def test_check_does_not_write_and_sync_is_idempotent(self):
        self.skill("alpha")
        original = self.manifest.read_bytes()
        self.assertFalse(synchronize(self.root, check=True))
        self.assertEqual(self.manifest.read_bytes(), original)
        synchronize(self.root)
        updated = self.manifest.read_bytes()
        self.assertTrue(synchronize(self.root, check=True))
        self.assertTrue(synchronize(self.root))
        self.assertEqual(self.manifest.read_bytes(), updated)

    def test_ignore_symlinks(self):
        real = self.skill("real")
        (self.root / "alias").symlink_to(real, target_is_directory=True)
        fake = self.root / "fake"
        fake.mkdir()
        (fake / "SKILL.md").symlink_to(real / "SKILL.md")
        synchronize(self.root)
        self.assertEqual(self.registered(), ["./real/"])


if __name__ == "__main__":
    unittest.main()
