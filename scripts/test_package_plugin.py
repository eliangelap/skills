import json
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from package_plugin import MANIFEST, PLUGIN, build


class PackageTest(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.output = self.root / "dist/plugin.zip"
        self.manifest = self.root / MANIFEST
        self.manifest.parent.mkdir()
        self.original = json.dumps({
            "name": PLUGIN, "skills": ["./old/"], "description": "Test plugin",
            "author": {"name": "Test"},
            "interface": {
                "displayName": "Test", "shortDescription": "Short", "longDescription": "Long",
                "developerName": "Test", "category": "Developer Tools",
                "capabilities": ["Review code"],
                "logo": "./assets/plugin.svg", "composerIcon": "./assets/plugin.svg",
            },
        })
        (self.root / "assets").mkdir()
        (self.root / "assets/plugin.svg").write_text('<svg width="128" height="128"/>')
        self.manifest.write_text(self.original)
        self.skill = self.root / "new"
        self.skill.mkdir()
        (self.skill / "SKILL.md").write_text("---\nname: new\ndescription: Test\n---\nInstructions")

    def package(self):
        build(self.root, self.output, "1.0.7")

    def test_discovers_skills_and_preserves_source(self):
        (self.root / "README.md").write_text("excluded")
        (self.skill / "references").mkdir()
        (self.skill / "references/example.md").write_text("example")
        self.package()
        self.assertEqual(self.manifest.read_text(), self.original)
        with ZipFile(self.output) as archive:
            self.assertEqual(set(archive.namelist()), {
                MANIFEST, "assets/plugin.svg", "skills/new/SKILL.md", "skills/new/references/example.md"
            })
            manifest = json.loads(archive.read(MANIFEST))
            self.assertEqual(manifest["interface"]["capabilities"], ["Review code"])
            self.assertEqual(manifest["skills"], "./skills/")
            self.assertEqual(manifest["version"], "1.0.7")

    def test_web_metadata(self):
        for field in ("longDescription", "developerName", "displayName", "shortDescription"):
            for value in (None, "   "):
                data = json.loads(self.original)
                if value is None:
                    del data["interface"][field]
                else:
                    data["interface"][field] = value
                self.manifest.write_text(json.dumps(data))
                with self.subTest(field=field, value=value), self.assertRaisesRegex(ValueError, field):
                    self.package()

    def test_rejects_missing_or_invalid_capabilities(self):
        for value in (None, "Review", [], [42], ["  "], ["x" * 121], ["x"] * 21):
            data = json.loads(self.original)
            if value is None:
                del data["interface"]["capabilities"]
            else:
                data["interface"]["capabilities"] = value
            self.manifest.write_text(json.dumps(data))
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, "interface.capabilities"):
                self.package()

    def test_accepts_capability_limits(self):
        data = json.loads(self.original)
        data["interface"]["capabilities"] = [str(i).zfill(120) for i in range(20)]
        self.manifest.write_text(json.dumps(data))
        self.package()

    def test_author_and_category(self):
        data = json.loads(self.original)
        data["interface"]["category"] = "Development"
        self.manifest.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "category"):
            self.package()
        del data["author"]
        self.manifest.write_text(json.dumps(data))
        with self.assertRaisesRegex(ValueError, "author.name"):
            self.package()

    def test_missing_plugin_icon(self):
        (self.root / "assets/plugin.svg").unlink()
        with self.assertRaisesRegex(ValueError, "icon"):
            self.package()

    def test_invalid_skill(self):
        for text in ("missing", "---\nname: other\ndescription: Test\n---\nBody",
                     "---\nname: new\ndescription: ''\n---\nBody",
                     "---\nname: new\ndescription: Test\n---\n "):
            (self.skill / "SKILL.md").write_text(text)
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.package()

    def test_invalid_interface(self):
        (self.skill / "agents").mkdir()
        (self.skill / "agents/openai.yaml").write_text("interface: {}")
        with self.assertRaises(ValueError):
            self.package()

    def test_rejects_links_and_private_files(self):
        for name in (".env", "secret.key", "link"):
            path = self.skill / name
            if name == "link":
                path.symlink_to(self.manifest)
            else:
                path.touch()
            with self.subTest(name=name), self.assertRaises(ValueError):
                self.package()
            path.unlink()

    def test_empty_package(self):
        (self.skill / "SKILL.md").unlink()
        with self.assertRaises(ValueError):
            self.package()
