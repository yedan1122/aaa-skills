"""Summarize de-identified cue trials from a UTF-8 CSV, retaining missed opportunities."""

import argparse
from collections import Counter, defaultdict
import csv
import json
import sys


HEADER = ["trial_id", "variant", "context", "truth", "status", "answer"]
RESPONSES = ("on_time", "late")
OTHER = ("no_answer", "missing", "no_opportunity", "unknown_opportunity")
OUTCOMES = ("on_time_correct", "on_time_wrong", "late_correct", "late_wrong") + OTHER


def valid(value):
    return bool(value) and value != "?" and value == value.strip() and value.isprintable()


def bounds(n, correct, unknown):
    return {
        "n": n,
        "lower": correct / n if n else None,
        "upper": (correct + unknown) / n if n else None,
    }


def summary(counts):
    n = sum(counts.values())
    eligible = n - counts["no_opportunity"] - counts["unknown_opportunity"]
    correct = counts["on_time_correct"]
    missing = counts["missing"]
    return {
        "counts": {key: counts[key] for key in OUTCOMES},
        "end_to_end": bounds(n, correct, missing + counts["unknown_opportunity"]),
        "with_opportunity": bounds(eligible, correct, missing),
    }


def audit(path, labels):
    allowed = set(labels)
    if not allowed or len(allowed) != len(labels) or not all(map(valid, labels)):
        raise ValueError("expected distinct, valid --labels")
    seen = set()
    totals = defaultdict(Counter)
    cells = defaultdict(Counter)
    confusions = defaultdict(Counter)
    with open(path, encoding="utf-8-sig", newline="") as source:
        rows = csv.reader(source, strict=True)
        if next(rows, None) != HEADER:
            raise ValueError("expected CSV header " + ",".join(HEADER))
        for row in rows:
            line = f"line {rows.line_num}: "
            if len(row) != len(HEADER):
                raise ValueError(line + "wrong field count")
            trial, variant, context, truth, status, answer = row
            if not all(map(valid, (trial, variant, context))):
                raise ValueError(line + "invalid trial_id, variant or context")
            if trial in seen:
                raise ValueError(line + "duplicate trial_id")
            seen.add(trial)
            if truth not in allowed:
                raise ValueError(line + "invalid truth")
            cell = (variant, context, truth)
            if status in RESPONSES:
                if answer not in allowed:
                    raise ValueError(line + "invalid answer")
                outcome = status + ("_correct" if answer == truth else "_wrong")
                if answer != truth:
                    confusions[cell, status][answer] += 1
            elif status in OTHER and answer == "":
                outcome = status
            else:
                raise ValueError(line + "invalid status or unexpected answer")
            totals[variant][outcome] += 1
            cells[cell][outcome] += 1
    if not seen:
        raise ValueError("expected at least one trial")
    variants = {v: {"overall": summary(counts), "by_context": {}} for v, counts in totals.items()}
    for cell, counts in cells.items():
        variant, context, truth = cell
        by_truth = variants[variant]["by_context"].setdefault(context, {})
        by_truth[truth] = {
            **summary(counts),
            "confused_as": {time: confusions[cell, time] for time in RESPONSES},
        }
    return {"by_variant": variants}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("trials", help="one CSV row per assigned trial")
    parser.add_argument("--labels", nargs="+", required=True, help="allowed truth and answer labels")
    args = parser.parse_args()
    try:
        output = json.dumps(audit(args.trials, args.labels), ensure_ascii=False, allow_nan=False)
    except (OSError, UnicodeError, csv.Error):
        parser.error("cannot read UTF-8 CSV or malformed CSV")
    except ValueError as exc:
        parser.error(str(exc))
    sys.stdout.buffer.write((output + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
