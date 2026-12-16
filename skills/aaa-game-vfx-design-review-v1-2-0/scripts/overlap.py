#!/usr/bin/env python3
"""Count simultaneous visual instances from an annotated interval list, not pixels."""
import argparse
from collections import defaultdict
import json
from pathlib import Path
import sys

def span(s):
    if (not isinstance(s, list) or len(s) != 2 or
            any(type(t) is not int for t in s) or s[1] <= s[0]):
        raise ValueError("All intervals must be [start_ms,end_ms] with integer start < end.")
    return tuple(s)

def stats(entries, a, b):
    changes = defaultdict(int, {a:0,b:0})
    for left,right in entries:
        changes[left] += 1
        changes[right] -= 1
    count = integral = peak = any_ms = peak_ms = 0
    first = None
    last = a
    for time, net in sorted(changes.items()):
        dt = time-last
        integral += count*dt
        if count:
            any_ms += dt
            if count > peak:
                first,peak,peak_ms = last,count,dt
            elif count == peak:
                peak_ms += dt
        count += net
        last = time
    return dict(instances=len(entries),mean_active=integral/(b-a),peak=peak,
                first_peak_ms=first,peak_total_ms=peak_ms,any_visible_ms=any_ms)

def analyze(data):
    if not isinstance(data,dict) or set(data)!={"window_ms","layers"} or not isinstance(data["layers"],list):
        raise ValueError("Expected window_ms and a list of layers.")
    a,b=span(data["window_ms"])
    seen=set()
    groups=defaultdict(list)
    visible=[]
    for row in data["layers"]:
        if not isinstance(row,dict) or set(row)!={"id","group","visible_ms"}:
            raise ValueError("Each layer needs id, group and visible_ms.")
        if not all(isinstance(row[k],str) and row[k].strip() for k in ("id","group")):
            raise ValueError("Expected nonempty string identifiers and groups.")
        key=row["id"].strip()
        if key in seen:
            raise ValueError("Duplicate instance id: "+key)
        seen.add(key)
        lo,hi=span(row["visible_ms"])
        pair=max(lo,a),min(hi,b)
        if pair[1]>pair[0]:
            groups[row["group"].strip()].append(pair)
            visible.append(pair)
    return dict(window_ms=[a,b],outside_window=len(seen)-len(visible),total=stats(visible,a,b),
                groups={k:stats(v,a,b) for k,v in sorted(groups.items())},
                measure="time overlap of labelled intervals only")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("json_file",help="UTF-8 local JSON file, or - for standard input")
    args=parser.parse_args()
    try:
        data=json.load(sys.stdin) if args.json_file=="-" else json.loads(Path(args.json_file).read_text(encoding="utf-8-sig"))
        print(json.dumps(analyze(data),ensure_ascii=False,allow_nan=False))
    except (ValueError, OSError, OverflowError) as exc:
        sys.exit(str(exc))
