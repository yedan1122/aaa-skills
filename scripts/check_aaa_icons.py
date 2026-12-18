#!/usr/bin/env python3
"""只读检查 AAA 图标。核对仓库文件和两个实际入口，不改写安装目录。

在仓库根目录运行 python scripts/check_aaa_icons.py。
脚本独立存放时用 --root 指定 aaa-skills 路径。
每个 --installed 参数接一个解包目录或安装目录，可传多次。
退出码 0 表示文件一致，1 表示有差异，2 表示参数或读取错误。
界面显示需要另行核实。依赖 Python 3.10+ 和 PyYAML。
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import sys

try:
    import yaml
except ImportError:
    raise SystemExit("Missing PyYAML. Run: python -m pip install -r requirements-dev.txt")


MANIFEST = "docs/icons/aaa-icons-v1-2026-12-17-hand-drawn-vfx.manifest.json"
LOCK_SHA256 = "d52e2d6ba2fd95d49b7823890a8a1b81842347de060c6fde75e8fab5eda0ced0"
SVG = "assets/icon.svg"
PNG = "assets/icon-aaa-v1-128.png"
COPY = "assets/icon-aaa-v1.svg"
ROUTES = ("icon_small", "icon_large")
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")


def digest(folder: Path, name: str) -> str:
    """Never follow an icon outside the selected folder."""
    path = folder / name
    if not path.is_file() or path.is_symlink() or not path.resolve().is_relative_to(folder.resolve()):
        raise ValueError(f"missing or unsafe icon {name}")
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_lock(root: Path) -> dict[str, dict[str, str]]:
    lock = root / MANIFEST
    if lock.is_symlink() or not lock.resolve().is_relative_to(root.resolve()):
        raise ValueError("unsafe manifest path")
    raw = lock.read_bytes()
    if hashlib.sha256(raw).hexdigest() != LOCK_SHA256:
        raise ValueError("icon manifest changed. Review icon revisions separately")
    source = json.loads(raw)
    if source["revision"] != "aaa-icons-v1" or not source["skills"]:
        raise ValueError("expected a nonempty AAA icon manifest")
    locked = {}
    for row in source["skills"]:
        key = row["id"]
        if not SLUG.fullmatch(key) or key in locked:
            raise ValueError(f"invalid or duplicate id {key}")
        expected = {}
        prefix = f"skills/{key}/"
        for item in row["files"]:
            name = item["path"].removeprefix(prefix)
            if (item["path"] != prefix + name or name in expected
                    or not re.fullmatch(r"assets/icon[-.a-z0-9]+", name)
                    or not re.fullmatch(r"[a-f0-9]{64}", item["sha256"])):
                raise ValueError(f"{key}: invalid icon record")
            expected[name] = item["sha256"]
        if not {SVG, PNG} <= expected.keys():
            raise ValueError(f"{key}: approved SVG or PNG absent")
        locked[key] = expected
    return locked


def check_entries(folder: Path, expected: dict[str, str], installed: bool) -> list[str]:
    issues = []
    meta = folder / "agents/openai.yaml"
    if not meta.resolve().is_relative_to(folder.resolve()) or meta.is_symlink():
        raise ValueError("unsafe metadata path")
    interface = yaml.safe_load(meta.read_text(encoding="utf-8"))["interface"]
    allowed = {SVG: expected[SVG]}
    if installed:
        allowed.update({COPY: expected[SVG], PNG: expected[PNG]})
    for key in ROUTES:
        path = interface.get(key)
        name = path.removeprefix("./") if isinstance(path, str) else ""
        if name not in allowed:
            issues.append(f"{key}: unexpected path")
        elif digest(folder, name) != allowed[name]:
            issues.append(f"{key}: {name} differs from series artwork")
    return issues


def check_repository(root: Path, catalog: dict) -> list[str]:
    errors = []
    try:
        locked = load_lock(root)
        branded = {k for k, v in catalog.items() if v.get("icon_revision") == "aaa-icons-v1"}
        for key in sorted(set(locked) | branded):
            if key not in locked or key not in catalog:
                errors.append(f"{key}: catalog and icon manifest disagree")
                continue
            entry, expected = catalog[key], locked[key]
            if entry.get("icon_revision") != "aaa-icons-v1" or entry.get("icon") != f"skills/{key}/{SVG}":
                errors.append(f"{key}: unexpected catalog icon or revision")
            folder = root / "skills" / key
            if not folder.resolve().is_relative_to(root.resolve()) or folder.is_symlink():
                errors.append(f"{key}: invalid skill directory")
                continue
            try:
                for name, sha in expected.items():
                    if digest(folder, name) != sha:
                        errors.append(f"{key}: {name} differs from approved SHA-256")
                errors.extend(f"{key}: {error}" for error in check_entries(folder, expected, False))
            except (OSError, ValueError, KeyError, TypeError, AttributeError, yaml.YAMLError) as exc:
                errors.append(f"{key}: {exc}")
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        errors.append(f"icon manifest: {exc}")
    return errors


def check_installed(root: Path, folder: Path) -> list[str]:
    # Identify the source by the actual name, never by a client-generated folder name.
    source = folder / "SKILL.md"
    if source.is_symlink() or not source.resolve().is_relative_to(folder.resolve()):
        raise ValueError("unsafe SKILL.md path")
    lines = source.read_text(encoding="utf-8-sig").splitlines()
    if not lines or lines[0] != "---" or "---" not in lines[1:]:
        raise ValueError("invalid SKILL.md frontmatter")
    key = yaml.safe_load("\n".join(lines[1:lines.index("---", 1)]))["name"]
    locked = load_lock(root)
    if key not in locked:
        raise ValueError("no approved icon set for this skill")
    expected = locked[key]
    issues = []
    for name, origin in ((PNG, PNG), (COPY, SVG)):
        if name == COPY and not (folder / name).exists() and not (folder / name).is_symlink():
            continue  # GitHub packages keep the canonical SVG at assets/icon.svg.
        if digest(folder, name) != expected[origin]:
            issues.append(f"{key}: {name} backup mismatch")
    if not (folder / COPY).exists() and digest(folder, SVG) != expected[SVG]:
        issues.append(f"{key}: original series SVG unavailable")
    issues.extend(f"{key}: {msg}" for msg in check_entries(folder, expected, True))
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--installed", type=Path, action="append", default=[],
                        help="read back one or more individual skill directories")
    args = parser.parse_args()
    try:
        catalog = json.loads((args.root / "catalog.json").read_text(encoding="utf-8"))["skills"]
        registered = {c["id"]: c for c in catalog}
        if len(registered) != len(catalog):
            raise ValueError("duplicate catalog id")
        errors = check_repository(args.root, registered)
        for folder in args.installed:
            try:
                errors.extend(check_installed(args.root, folder))
            except (OSError, ValueError, KeyError, TypeError, AttributeError, yaml.YAMLError) as exc:
                errors.append(f"{folder.name}: {exc}")
    except (OSError, ValueError, TypeError, KeyError, AttributeError, yaml.YAMLError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 2
    for message in errors:
        print(f"ERROR: {message}", file=sys.stderr)
    if not errors:
        print(f"OK: {len(load_lock(args.root))} icon sets and {len(args.installed)} copies. UI not tested.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
