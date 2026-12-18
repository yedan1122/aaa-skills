#!/usr/bin/env python3
"""Check this repository's catalog and skill structure without executing skills.

This checks packaging prerequisites, not the effectiveness of skill instructions.
Only skills/<id>/ directories are discovered; templates are never installed.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    raise SystemExit("Missing PyYAML. Run: python -m pip install -r requirements-dev.txt")


if __package__:
    from .check_aaa_icons import MANIFEST, check_repository
else:
    from check_aaa_icons import MANIFEST, check_repository


ID_RE = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
VERSION_RE = re.compile(
    r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)"
    r"(?:-(?P<pre>[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*))?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
)
FIELDS = ("id", "display_name", "version", "category", "status", "path", "summary")
STATUSES = {"draft", "experimental", "validated", "deprecated"}


def nonempty(value: object) -> bool:
    return isinstance(value, str) and bool(value.strip())


def semver(value: str) -> bool:
    match = VERSION_RE.fullmatch(value)
    if not match:
        return False
    identifiers = (match.group("pre") or "").split(".")
    return not any(item.isdigit() and len(item) > 1 and item.startswith("0") for item in identifiers)


def within(path: Path, boundary: Path) -> bool:
    try:
        path.resolve().relative_to(boundary.resolve())
        return True
    except (ValueError, OSError, RuntimeError):
        return False


def read_catalog(root: Path, errors: list[str]) -> dict[str, dict]:
    catalog_path = root / "catalog.json"
    if not within(catalog_path, root):
        errors.append("catalog.json resolves outside the repository.")
        return {}
    try:
        catalog = json.loads(catalog_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        errors.append(f"Cannot read catalog.json: {exc}")
        return {}
    if not isinstance(catalog, dict):
        errors.append("catalog.json must be a JSON object.")
        return {}
    if type(catalog.get("schema_version")) is not int or catalog["schema_version"] != 1:
        errors.append("catalog.json schema_version must be 1.")
    if not isinstance(catalog.get("skills"), list):
        errors.append("catalog.json skills must be an array.")
        return {}

    registered: dict[str, dict] = {}
    seen_ids: set[str] = set()
    seen_paths: set[str] = set()
    for index, item in enumerate(catalog["skills"]):
        label = f"catalog.json skills[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{label}: entry must be an object.")
            continue
        missing = [key for key in FIELDS if not nonempty(item.get(key))]
        if missing:
            errors.append(f"{label}: non-empty strings required for {', '.join(missing)}.")
            continue
        skill_id, skill_path = item["id"], item["path"]
        if skill_id in seen_ids:
            errors.append(f"{label}: duplicate id {skill_id!r}.")
        if skill_path in seen_paths:
            errors.append(f"{label}: duplicate path {skill_path!r}.")
        seen_ids.add(skill_id)
        seen_paths.add(skill_path)
        if len(skill_id) > 64 or not ID_RE.fullmatch(skill_id):
            errors.append(f"{label}: invalid id {skill_id!r} (1-64 lowercase ASCII letters, digits, hyphens).")
            continue
        if skill_path != f"skills/{skill_id}":
            errors.append(f"{label}: path must be 'skills/{skill_id}'.")
            continue
        if not semver(item["version"]):
            errors.append(f"{label}: invalid semantic version {item['version']!r}.")
        if item["status"] not in STATUSES:
            errors.append(f"{label}: unknown status {item['status']!r}.")
        if item["status"] == "validated":
            evidence = item.get("evidence")
            evidence_path = root / evidence if isinstance(evidence, str) else root
            if (
                not nonempty(evidence)
                or not evidence.startswith("docs/validation/")
                or not within(evidence_path, root / "docs" / "validation")
                or not within(evidence_path, root)
                or not evidence_path.is_file()
            ):
                errors.append(f"{label}: validated status requires an existing evidence file under docs/validation/.")
        registered[skill_id] = item
    return registered


def read_skill(folder: Path, root: Path, errors: list[str]) -> dict | None:
    label = f"skills/{folder.name}/SKILL.md"
    if not within(folder, root):
        errors.append(f"skills/{folder.name}: directory resolves outside the repository.")
        return None
    skill_path = folder / "SKILL.md"
    if not within(skill_path, root):
        errors.append(f"{label}: file resolves outside the repository.")
        return None
    for resource in folder.rglob("*"):
        if resource.is_symlink() and not within(resource, root):
            errors.append(f"{resource.relative_to(root)}: symlink resolves outside the repository.")
    try:
        lines = skill_path.read_text(encoding="utf-8").splitlines()
    except (OSError, UnicodeError) as exc:
        errors.append(f"{label}: cannot read UTF-8 file: {exc}")
        return None
    if not lines or lines[0] != "---":
        errors.append(f"{label}: YAML frontmatter must start with '---' on the first line.")
        return None
    try:
        end = lines.index("---", 1)
    except ValueError:
        errors.append(f"{label}: YAML frontmatter has no closing '---'.")
        return None
    try:
        frontmatter = yaml.safe_load("\n".join(lines[1:end]))
    except yaml.YAMLError as exc:
        errors.append(f"{label}: invalid YAML: {exc}")
        return None
    if not isinstance(frontmatter, dict):
        errors.append(f"{label}: YAML frontmatter must be a mapping.")
        return None
    if not "\n".join(lines[end + 1:]).strip():
        errors.append(f"{label}: Markdown instructions must not be empty.")
    if frontmatter.get("name") != folder.name:
        errors.append(f"{label}: name must match directory id {folder.name!r}.")
    description = frontmatter.get("description")
    if not nonempty(description) or len(description) > 1024:
        errors.append(f"{label}: description must be a non-empty string of at most 1024 characters.")
    if "metadata" in frontmatter and not isinstance(frontmatter["metadata"], dict):
        errors.append(f"{label}: metadata, when provided, must be a mapping.")
    return frontmatter


def validate(root: Path) -> tuple[list[str], int]:
    errors: list[str] = []
    registered = read_catalog(root, errors)
    skills_path = root / "skills"
    if not within(skills_path, root) or not skills_path.is_dir():
        errors.append("skills/ must be an existing directory inside the repository.")
        return errors, 0
    folders = {path.name: path for path in sorted(skills_path.iterdir()) if path.is_dir()}
    for skill_id in sorted(registered.keys() - folders.keys()):
        errors.append(f"catalog.json: registered skill directory is missing: skills/{skill_id}.")
    for skill_id in sorted(folders.keys() - registered.keys()):
        errors.append(f"skills/{skill_id}: directory is not registered in catalog.json.")

    seen_names: set[str] = set()
    for skill_id, folder in folders.items():
        if len(skill_id) > 64 or not ID_RE.fullmatch(skill_id):
            errors.append(f"skills/{skill_id}: invalid skill directory id.")
        frontmatter = read_skill(folder, root, errors)
        if frontmatter is None:
            continue
        name = frontmatter.get("name")
        if isinstance(name, str):
            if name in seen_names:
                errors.append(f"skills/{skill_id}: duplicate frontmatter name {name!r}.")
            seen_names.add(name)
        metadata = frontmatter.get("metadata")
        if skill_id in registered and isinstance(metadata, dict) and "version" in metadata:
            if metadata["version"] != registered[skill_id]["version"]:
                errors.append(f"skills/{skill_id}: metadata.version must equal the catalog version (as a string).")
    if (root / MANIFEST).exists() or any(
        entry.get("icon_revision") == "aaa-icons-v1" for entry in registered.values()
    ):
        errors.extend(check_repository(root, registered))
    return errors, len(folders)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1], help="Repository root")
    args = parser.parse_args()
    root = args.root.resolve()
    errors, count = validate(root)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        print(f"FAILED: {len(errors)} structural issue(s); {count} skill directory/directories checked.", file=sys.stderr)
        return 1
    if count == 0:
        print("OK: 0 skills registered. Repository framework only; no installable skills yet.")
    else:
        print(f"OK: {count} skill(s) passed structural checks.")
    print("Structural checks do not verify skill effectiveness or client compatibility.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
