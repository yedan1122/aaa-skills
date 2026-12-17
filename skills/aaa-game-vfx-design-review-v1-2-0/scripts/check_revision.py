#!/usr/bin/env python3
"""Compare exported VFX properties for one target. No editor or network access."""
import argparse
import json
from pathlib import Path
import sys


def require(ok, why):
    if not ok:
        raise ValueError(why)


def unique(pairs):
    obj = {}
    for key, value in pairs:
        require(key not in obj, f"重复字段 {key}")
        obj[key] = value
    return obj


def canonical(value):
    # Preserve type differences such as True vs 1. Export consistent number types.
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def read(path):
    require(path.is_file(), f"缺少文件 {path.name}")
    data = json.loads(path.read_text(encoding="utf-8-sig"), object_pairs_hook=unique)
    canonical(data)
    require(isinstance(data, dict), f"{path.name} 需要 JSON 对象")
    return data


def label(value):
    return isinstance(value, str) and bool(value) and value == value.strip()


def diff(a, b):
    return sorted(k for k in set(a) | set(b)
                  if k not in a or k not in b or canonical(a[k]) != canonical(b[k]))


def compare(path):
    plan = read(path)
    target, steps = plan.get("target"), plan.get("steps")
    require(label(target), "缺少目标标识 target")
    require(isinstance(steps, list) and steps, "需要非空步骤列表 steps")
    keep = plan.get("keep")
    require(isinstance(keep, list) and all(map(label, keep)) and len(keep) == len(set(keep)),
            "keep 需要不重复的保护字段列表，无保护字段时显式给空列表")
    base = path.parent
    seen_files, seen_ids, rows = {path}, set(), []
    previous = None
    settled = set(keep)

    def snapshot(step, phase):
        name = step.get(phase)
        require(label(name) and not Path(name).is_absolute(), f"{phase} 需要相对文件名")
        record = (base / name).resolve()
        require(base in record.parents and record not in seen_files, f"{name} 越界或被复用")
        seen_files.add(record)
        item = read(record)
        require((item.get("target"), item.get("batch"), item.get("phase")) ==
                (target, step["id"], phase), f"{name} 的目标、批号或阶段不符")
        values = item.get("values")
        require(isinstance(values, dict) and values and all(map(label, values)),
                f"{name} 缺少有效属性")
        return values

    for i, step in enumerate(steps):
        require(isinstance(step, dict), "步骤需要 JSON 对象")
        batch, stage, want = step.get("id"), step.get("stage"), step.get("want")
        require(label(batch) and batch not in seen_ids, "批号缺失或重复")
        seen_ids.add(batch)
        require(stage in (("local", "main") if i == 0 else ("detail",)), "主体验看后才能补层")
        require(isinstance(want, dict) and want and all(map(label, want)), "want 需要目标属性和值")
        require(not settled.intersection(want), "目标与保护项或已确认的改动重复")
        if stage == "local":
            require(len(steps) == 1 and len(want) == 1, "局部通道仅处理单批单项")
        if i:
            require(label(steps[i-1].get("accepted_at")), "补层前缺少上一批画面确认位置 accepted_at")
        before, after, again = [snapshot(step, p) for p in ("before", "after", "reopened")]
        require(set(want).union(keep) <= set(before), "基线缺少目标或保护项")
        changed = diff(before, after)
        issues = {
            "between_batches": diff(previous, before) if i else [],
            "unplanned": sorted(set(changed).difference(want)),
            "unchanged": sorted(set(want).difference(changed)),
            "wrong_result": [k for k in sorted(want) if k not in after or canonical(after[k]) != canonical(want[k])],
            "reopen_drift": diff(after, again),
        }
        issues = {name: keys for name, keys in issues.items() if keys}
        rows.append({"id": batch, "stage": stage, "changed": changed, "issues": issues})
        if issues:
            break
        settled.update(want)
        previous = again
    return {"target": target, "checked": rows, "consistent": not rows[-1]["issues"],
            "unchecked_steps": len(steps)-len(rows), "visual_quality": "not_assessed"}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("plan", type=Path)
    args = cli.parse_args()
    try:
        result = compare(args.plan.resolve())
        print(json.dumps(result, ensure_ascii=False, allow_nan=False))
        sys.exit(0 if result["consistent"] else 1)
    except (OSError, ValueError, RecursionError, RuntimeError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
