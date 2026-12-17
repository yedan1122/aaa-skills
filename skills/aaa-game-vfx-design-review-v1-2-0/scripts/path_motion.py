#!/usr/bin/env python3
"""Compare distance along a changing UV strip with movement in its coordinate frame."""
import argparse
import json
import math
from pathlib import Path
import sys


def number(value):
    if type(value) not in (float, int) or not math.isfinite(value):
        raise ValueError("坐标、时间和 UV 必须是有限数值")
    return value


def locate(strip, u):
    if not isinstance(strip, list) or len(strip) < 2:
        raise ValueError("每条路径至少需要两个点")
    if any(not isinstance(k, list) or len(k) not in (3, 4) for k in strip):
        raise ValueError("路径点需要 [u,x,y] 或 [u,x,y,z]")
    dim = len(strip[0])
    if any(len(k) != dim for k in strip):
        raise ValueError("坐标维度不一致")
    for row in strip:
        for value in row:
            number(value)
    direction = 1 if strip[-1][0] > strip[0][0] else -1
    total, pos, distance = 0.0, None, None
    for a, b in zip(strip, strip[1:]):
        du = b[0] - a[0]
        if number(du) * direction <= 0:
            raise ValueError("沿路径的 U 必须严格单调，接缝处分段")
        length = number(math.dist(a[1:], b[1:]))
        if length == 0:
            raise ValueError("路径含零长段，请核实重合点或分段")
        if min(a[0], b[0]) <= u <= max(a[0], b[0]):
            t = (u - a[0]) / du
            pos = [number(x + (y-x)*t) for x, y in zip(a[1:], b[1:])]
            distance = total + t * length
        total = number(total + length)
    if pos is None:
        raise ValueError("标记 U 在本次路径之外")
    return total, distance, pos


def analyze(data):
    if not isinstance(data, dict) or not isinstance(data.get("samples"), list) or len(data["samples"]) < 2:
        raise ValueError("至少需要两次 samples 观测")
    if not isinstance(data.get("unit"), str) or not data["unit"].strip():
        raise ValueError("请声明统一长度单位 unit")
    rows = []
    for sample in data["samples"]:
        if not isinstance(sample, dict):
            raise ValueError("采样行需要 JSON 对象")
        t, u = number(sample.get("t")), number(sample.get("u"))
        length, s, point = locate(sample.get("strip", data.get("strip")), u)
        row = {"t": t, "u": u, "length": length, "s": s, "point": point}
        if rows:
            prev = rows[-1]
            dt = number(t-prev["t"])
            if dt <= 0 or len(prev["point"]) != len(point):
                raise ValueError("时间须严格递增，全段维度须一致")
            row["ds_per_second"] = number((s-prev["s"])/dt)
            row["chord_per_second"] = number(math.dist(point, prev["point"])/dt)
        rows.append(row)
    return {"unit": data["unit"], "samples": rows}


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("input", help="UTF-8 JSON or - for stdin")
    args = cli.parse_args()
    try:
        raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8-sig")
        print(json.dumps(analyze(json.loads(raw)), ensure_ascii=False, allow_nan=False))
    except (OSError, OverflowError, ValueError, RecursionError) as exc:
        sys.exit(str(exc))
