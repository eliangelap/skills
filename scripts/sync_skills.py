"""Synchronize the Codex plugin manifest with root-level skills."""
import argparse
import json
from pathlib import Path


def synchronize(root: Path, check: bool = False) -> bool:
    manifest = root / ".codex-plugin" / "plugin.json"
    original = manifest.read_text(encoding="utf-8")
    data = json.loads(original)
    skills = sorted(
        f"./{directory.name}/"
        for directory in root.iterdir()
        if not directory.name.startswith(".")
        and not directory.is_symlink()
        and directory.is_dir()
        and not (directory / "SKILL.md").is_symlink()
        and (directory / "SKILL.md").is_file()
    )
    if data.get("skills") == skills:
        return True
    if check:
        print("Skill manifest is out of sync.")
        return False
    data["skills"] = skills
    manifest.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Registered {len(skills)} skills.")
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    return 0 if synchronize(Path(__file__).resolve().parents[1], args.check) else 1


if __name__ == "__main__":
    raise SystemExit(main())
