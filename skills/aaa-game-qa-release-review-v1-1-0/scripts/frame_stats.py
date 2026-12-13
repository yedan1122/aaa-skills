"""Summarize one continuous, time-ordered frame trace. Frame indices start at 1."""

import argparse
import csv
import json
import math


def positive_ms(raw, label):
    try:
        value = float(raw)
    except ValueError:
        value = math.nan
    if not math.isfinite(value) or value <= 0:
        raise ValueError(f"{label} must be a finite positive number, got {raw!r}")
    return value


def read_trace(path):
    times = []
    peak = None
    with open(path, encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        header = next(rows, None)
        if header not in (["frame_ms"], ["frame_ms", "event"], ["event", "frame_ms"]):
            raise ValueError("expected header frame_ms with optional event only")
        time_col = header.index("frame_ms")
        event_col = header.index("event") if "event" in header else None
        for row in rows:
            if len(row) != len(header):
                raise ValueError(f"line {rows.line_num}: expected {len(header)} fields")
            ms = positive_ms(row[time_col], f"line {rows.line_num}: frame_ms")
            times.append(ms)
            if peak is None or ms > peak["frame_ms"]:
                event = row[event_col] if event_col is not None else None
                peak = {"index": len(times), "frame_ms": ms, "event": event or None}
    if not times:
        raise ValueError("expected at least one frame after the header")
    return times, peak


def budget_stats(times, budget):
    count = streak = longest = end = 0
    for index, ms in enumerate(times, 1):
        if ms > budget:
            count += 1
            streak += 1
            if streak > longest:
                longest, end = streak, index
        else:
            streak = 0
    run = None
    if longest:
        run = {
            "start_index": end - longest + 1,
            "end_index": end,
            "frame_count": longest,
            "duration_ms": math.fsum(times[end - longest:end]),
        }
    return {
        "budget_ms": budget,
        "over_budget_count": count,
        "over_budget_ratio": count / len(times),
        "longest_over_budget_run": run,
    }


def summarize(path, budget=None):
    times, peak = read_trace(path)
    ordered = sorted(times)
    n = len(times)
    result = {"sample_count": n, "duration_ms": math.fsum(times), "max_frame": peak}
    for p in (50, 95, 99):
        # Nearest rank: ceil(p * n / 100), converted to a zero-based index.
        result[f"p{p}_ms"] = ordered[(p * n - 1) // 100]
    if budget is not None:
        result.update(budget_stats(times, budget))
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("trace", help="UTF-8 CSV with frame_ms and optional event")
    parser.add_argument("--budget-ms", help="count intervals strictly above this value")
    args = parser.parse_args()
    try:
        budget = None if args.budget_ms is None else positive_ms(args.budget_ms, "--budget-ms")
        result = summarize(args.trace, budget)
    except (OSError, csv.Error, ValueError, OverflowError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, allow_nan=False))


if __name__ == "__main__":
    main()
