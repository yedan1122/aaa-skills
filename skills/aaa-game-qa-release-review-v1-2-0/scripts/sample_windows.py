"""Count sample timestamps in a half-open interval. No inference about visibility."""
import argparse
import csv
import json
import math
import re
from fractions import Fraction


def number(value):
    text = str(value).strip()
    if not re.fullmatch(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)", text):
        raise ValueError("expected a finite decimal number")
    return Fraction(text)


def describe(start_ms, end_ms, *, fps=None, phase_ms=None, trace=None):
    start, end = number(start_ms), number(end_ms)
    if start >= end:
        raise ValueError("expected start_ms < end_ms")
    if (fps is None) == (trace is None):
        raise ValueError("choose exactly one of fps or trace")
    result = {"interval": "[start_ms,end_ms)", "unit": "timestamp_count"}
    if fps is not None:
        rate = number(fps)
        if rate <= 0:
            raise ValueError("fps must be positive")
        step = 1000 / rate
        width = (end - start) / step
        result.update(source="uniform_model", minimum=math.floor(width), maximum=math.ceil(width))
        if phase_ms is not None:
            phase = number(phase_ms)
            if not 0 <= phase < step:
                raise ValueError("phase_ms must be in [0,1000/fps)")
            result["count"] = math.ceil((end - phase) / step) - math.ceil((start - phase) / step)
        return result
    if phase_ms is not None:
        raise ValueError("phase_ms only applies to uniform sampling")
    first = last = None
    count = rows = 0
    with open(trace, newline="", encoding="utf-8-sig") as handle:
        reader = csv.reader(handle, strict=True)
        if next(reader, None) != ["time_ms"]:
            raise ValueError("expected one column named time_ms")
        for row in reader:
            if len(row) != 1:
                raise ValueError("expected a single timestamp per row")
            t = number(row[0])
            if last is not None and t <= last:
                raise ValueError("timestamps must strictly increase")
            if first is None:
                first = t
            last = t
            rows += 1
            if start <= t < end:
                count += 1
    if first is None:
        raise ValueError("no timestamps")
    result.update(source="timestamp_log", count=count, rows=rows,
                  bounds_bracketed=first <= start and last >= end)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("start_ms")
    parser.add_argument("end_ms")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--fps")
    source.add_argument("--trace", help="single-column CSV with header time_ms")
    parser.add_argument("--phase-ms", help="offset from clock zero in [0, one period)")
    args = parser.parse_args()
    try:
        print(json.dumps(describe(**vars(args)), sort_keys=True))
    except (ValueError, OSError, csv.Error) as err:
        parser.error(str(err))


if __name__ == "__main__":
    main()
