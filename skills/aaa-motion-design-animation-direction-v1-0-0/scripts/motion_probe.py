#!/usr/bin/env python3
"""Inspect time-stamped point samples. No external packages. See references/verification.md."""
import argparse
import csv
import json
import math
import sys


def finite(value):
    value = float(value)
    if not math.isfinite(value):
        raise ValueError("expected a finite number")
    return value


def nonnegative(value):
    value = finite(value)
    if value < 0:
        raise ValueError("expected a nonnegative number")
    return value


def axes(value):
    names = [s.strip() for s in value.split(",")]
    if len(names) not in (2, 3) or len(set(names)) != len(names) or not all(names):
        raise ValueError("expected 2 or 3 distinct CSV column names")
    return names


def read_tracks(args):
    fields = [args.time] + args.point + (args.other or []) + ([args.group] if args.group else [])
    if len(set(fields)) != len(fields):
        raise ValueError("each time, group and point column must be distinct")
    groups = {}
    with open(args.file, encoding="utf-8-sig", newline="") as f:
        rows = csv.DictReader(f, strict=True)
        hdr = rows.fieldnames or []
        if len(set(hdr)) != len(hdr) or not all(hdr):
            raise ValueError("empty or duplicate header")
        missing = [key for key in fields if key not in hdr]
        if missing:
            raise ValueError("missing columns: " + ", ".join(missing))
        for row in rows:
            if None in row or any(x is None for x in row.values()):
                raise ValueError(f"line {rows.line_num}: wrong column count")
            key = row[args.group].strip() if args.group else "all"
            if not key:
                raise ValueError(f"line {rows.line_num}: empty group")
            track = groups.setdefault(key, [])
            try:
                t = finite(row[args.time])
                a = tuple(finite(row[k]) for k in args.point)
                b = tuple(finite(row[k]) for k in (args.other or []))
                if track and t <= track[-1][0]:
                    raise ValueError("timestamps must increase within a group")
                track.append((t, a, b))
            except ValueError as e:
                raise ValueError(f"line {rows.line_num}: {e}") from e
    if not groups:
        raise ValueError("no samples")
    return groups


def delta(t0, a0, t1, a1):
    return [(y - x) / (t1 - t0) for x, y in zip(a0, a1)]


def inspect(key, rows, args):
    if len(rows) < (3 if args.mode == "loop" else 2):
        raise ValueError(f"{key}: insufficient samples")
    t0, a0, _ = rows[0]
    t1, a1, _ = rows[-1]
    gap, distance, speed, speed_end = 0.0, 0.0, -1.0, None
    for (s, p, _), (t, q, _) in zip(rows, rows[1:]):
        dt = finite(t - s)
        step = finite(math.dist(p, q))
        gap = max(gap, dt)
        distance += step
        if step / dt > speed:
            speed, speed_end = step / dt, t
    if args.max_gap is not None and gap > args.max_gap + 1e-12:
        raise ValueError(f"{key}: largest time gap {gap:g}s exceeds requested limit")
    result = dict(group=key, samples=len(rows), start_s=t0, end_s=t1, largest_gap_s=gap,
                  path_length=distance, peak_interval_speed=speed, peak_interval_end_s=speed_end)
    if args.mode == "stats":
        return result
    if args.mode == "link":
        errors = [(abs(math.dist(a, b) - args.length), t) for t, a, b in rows]
        result["target_length"] = args.length
    elif args.mode == "hold":
        errors = [(math.dist(a, a0), t) for t, a, _ in rows]
    else:
        errors = [(math.dist(a0, a1), t1)]
        u, p, _ = rows[1]
        v, q, _ = rows[-2]
        result["approx_seam_velocity_difference"] = math.dist(
            delta(t0, a0, u, p), delta(v, q, t1, a1))
    error, when = max(errors, key=lambda pair: pair[0])
    result.update(max_position_error=error, error_at_s=when)
    if args.tol is not None:
        result["first_over_at_s"] = next((t for e, t in errors if e > args.tol), None)
        result["within_position_tolerance"] = error <= args.tol
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=["stats", "hold", "link", "loop"])
    parser.add_argument("file", help="UTF-8 CSV with a header, ordered by time within group")
    parser.add_argument("--point", type=axes, required=True, help="x,y or x,y,z column names")
    parser.add_argument("--other", type=axes, help="second point for link")
    parser.add_argument("--length", type=nonnegative, help="known link length in coordinate units")
    parser.add_argument("--time", default="time_s", help="column in seconds")
    parser.add_argument("--group", help="optional column separating independent clips")
    parser.add_argument("--max-gap", type=nonnegative, help="reject gaps larger than this many seconds")
    parser.add_argument("--tol", type=nonnegative, help="position tolerance in coordinate units")
    args = parser.parse_args()
    if args.mode == "link":
        if args.length is None or args.length <= 0 or len(args.other or []) != len(args.point):
            parser.error("link needs --length > 0 and --other with the same dimensions as --point")
    elif args.other is not None or args.length is not None:
        parser.error("--other and --length apply only to link")
    if args.mode == "stats" and args.tol is not None:
        parser.error("stats does not evaluate tolerances")
    try:
        results = [inspect(k, v, args) for k, v in read_tracks(args).items()]
        report = dict(mode=args.mode, position_tolerance=args.tol, tracks=results)
        print(json.dumps(report, ensure_ascii=False, allow_nan=False, indent=2))
        return int(any(r.get("within_position_tolerance") is False for r in results))
    except (OSError, csv.Error, ValueError, OverflowError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    sys.exit(main())
