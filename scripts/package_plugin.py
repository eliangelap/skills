"""Build a ChatGPT plugin from the repository's root-level skills."""
import json
import re
from pathlib import Path
from sys import argv
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import yaml

MANIFEST = ".codex-plugin/plugin.json"
PLUGIN = "eliangelap-skills"


def validate_manifest(manifest):
    limits = {
        "description": 1024, "author.name": 120, "interface.displayName": 80,
        "interface.shortDescription": 240, "interface.longDescription": 4000,
        "interface.developerName": 120,
    }
    for key, limit in limits.items():
        value = manifest
        for field in key.split("."):
            value = value.get(field) if isinstance(value, dict) else None
        if not isinstance(value, str) or not value.strip() or len(value) > limit:
            raise ValueError(f"{MANIFEST}: invalid {key}")
    ui = manifest["interface"]
    capabilities = ui.get("capabilities")
    if not isinstance(capabilities, list) or not 1 <= len(capabilities) <= 20:
        raise ValueError("interface.capabilities must contain 1 to 20 strings")
    for index, item in enumerate(capabilities):
        if not isinstance(item, str) or not item.strip() or len(item) > 120 or not item.isprintable():
            raise ValueError(f"Invalid interface.capabilities[{index}]")
    if len(ui["shortDescription"].splitlines()) != 1:
        raise ValueError("interface.shortDescription must fit on one line")
    if ui.get("category") not in {
        "Productivity", "Creativity", "Developer Tools", "Business & Operations",
        "Data & Analytics", "Communication", "Education & Research", "Security",
        "Finance", "Healthcare", "Travel", "Entertainment", "Other",
    }:
        raise ValueError("Invalid interface.category")
    for key in ("logo", "composerIcon"):
        if ui.get(key) != "./assets/plugin.svg":
            raise ValueError(f"Expected bundled icon for interface.{key}")


def validate_skill(folder):
    source = folder / "SKILL.md"
    text = source.read_text(encoding="utf-8")
    match = re.fullmatch(r"---[ \t]*\n(.*?)\n---[ \t]*\n(.+)", text, re.S)
    if not match or not match[2].strip():
        raise ValueError(f"{source}: missing metadata or instructions")
    data = yaml.safe_load(match[1])
    if not isinstance(data, dict) or data.get("name") != folder.name:
        raise ValueError(f"{source}: name must match directory")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", folder.name) or len(f"{PLUGIN}:{folder.name}") > 64:
        raise ValueError(f"{source}: invalid skill name")
    description = data.get("description")
    if not isinstance(description, str) or not description.strip() or len(description) > 1024:
        raise ValueError(f"{source}: invalid description")
    agent = folder / "agents/openai.yaml"
    if agent.exists():
        metadata = yaml.safe_load(agent.read_text(encoding="utf-8"))
        ui = metadata.get("interface") if isinstance(metadata, dict) else None
        for key in ("display_name", "short_description"):
            if not isinstance(ui, dict) or not isinstance(ui.get(key), str) or not ui[key].strip():
                raise ValueError(f"{agent}: invalid interface.{key}")


def build(root, output, version):
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    if manifest["name"] != PLUGIN or not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError("Invalid plugin name or version")
    # Discover directly, even when the marketplace sync job has not run yet.
    folders = sorted(p for p in root.iterdir() if not p.name.startswith(".")
                     and not p.is_symlink() and (p / "SKILL.md").is_file())
    if not folders:
        raise ValueError("No skills found")
    validate_manifest(manifest)
    icon = root / "assets/plugin.svg"
    if icon.parent.is_symlink() or icon.is_symlink() or not icon.is_file():
        raise ValueError("Missing or unsafe plugin icon")
    files = {"assets/plugin.svg": icon}
    for folder in folders:
        for path in sorted(folder.rglob("*")):
            if path.is_symlink() or path.name.startswith(".") or path.suffix.lower() in {
                ".env", ".key", ".pem", ".p12", ".pfx", ".pyc"
            }:
                raise ValueError(f"Unsafe package entry: {path}")
            if path.is_dir():
                continue
            if not path.is_file() or (path.name == "SKILL.md" and path.parent != folder):
                raise ValueError(f"Invalid package entry: {path}")
            files["skills/" + path.relative_to(root).as_posix()] = path
        validate_skill(folder)

    manifest["skills"] = "./skills/"
    manifest["version"] = version
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", ZIP_DEFLATED) as archive:
        archive.writestr(ZipInfo(MANIFEST), json.dumps(manifest, ensure_ascii=False, indent=2))
        for name, path in files.items():
            # Stable timestamps keep retries of the same release byte-identical.
            entry = ZipInfo.from_file(path, name)
            entry.date_time = (1980, 1, 1, 0, 0, 0)
            archive.writestr(entry, path.read_bytes(), compress_type=ZIP_DEFLATED)
    with ZipFile(output) as archive:
        validate_manifest(json.loads(archive.read(MANIFEST)))
        if archive.testzip() or set(archive.namelist()) != set(files) | {MANIFEST}:
            raise ValueError("Archive integrity check failed")
        if len(archive.infolist()) > 5000 or output.stat().st_size > 100_000_000:
            raise ValueError("Archive exceeds upload limits")
        if sum(item.file_size for item in archive.infolist()) > 512 * 1024**2:
            raise ValueError("Extracted archive exceeds upload limit")
    print(f"{output.name} {version}: {len(folders)} skills, {len(files)} files plus manifest")


if __name__ == "__main__":
    root = Path(__file__).resolve().parents[1]
    version = json.loads((root / MANIFEST).read_text(encoding="utf-8"))["version"]
    build(root, Path(argv[1]), version)
