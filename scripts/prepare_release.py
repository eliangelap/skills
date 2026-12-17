"""Prepare the marketplace manifest before packaging a release."""
import json
import re
import subprocess
from pathlib import Path

from sync_skills import synchronize

STABLE = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")
MANIFEST = ".codex-plugin/plugin.json"


def parse(value):
    if not isinstance(value, str) or not STABLE.fullmatch(value):
        raise ValueError(f"Expected a stable SemVer version, got {value!r}")
    return tuple(map(int, value.split(".")))


def next_version(current, latest):
    # Honor an explicit higher version or reuse one pushed before a failed release.
    current_parts = parse(current)
    if latest is None:
        return current
    major, minor, patch = parse(latest)
    if current_parts > (major, minor, patch):
        return current
    return f"{major}.{minor}.{patch + 1}"


def prepare(root, latest, changed):
    synchronize(root)
    path = root / MANIFEST
    data = json.loads(path.read_text(encoding="utf-8"))
    inputs = [MANIFEST, "assets", "scripts/package_plugin.py", *data["skills"]]
    if latest and not changed(latest, inputs):
        return None
    data["version"] = next_version(data["version"], latest)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return data["version"]


def changed_since(version, paths):
    result = subprocess.run(["git", "diff", "--quiet", f"refs/tags/plugin-v{version}", "--", *paths])
    if result.returncode not in (0, 1):
        result.check_returncode()
    return result.returncode == 1


if __name__ == "__main__":
    tags = subprocess.check_output(["git", "tag", "--list", "plugin-v*"], text=True)
    versions = [tag[8:] for tag in tags.splitlines() if STABLE.fullmatch(tag[8:])]
    latest = max(versions, key=parse, default=None)
    version = prepare(Path.cwd(), latest, changed_since)
    with open("release-version.txt", "w", encoding="utf-8") as output:
        output.write(version or "")
