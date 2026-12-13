#!/usr/bin/env python3
"""Read two UTF-8 JSON records. Compare batch medians, never run project code."""
import argparse
import json
import math
import random
import sys
from pathlib import Path
from statistics import median

CONTEXT = ("case", "input", "environment", "conditions", "boundary", "metric", "unit", "better")
CHECKS = ("output", "regression", "limits")
MIN_N, MAX_N, RESAMPLES, SEED = 12, 1000, 5000, 4801


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique_dict(items):
    out = {}
    for key, value in items:
        require(key not in out, "duplicate field: " + key)
        out[key] = value
    return out


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def label(value):
    return isinstance(value, str) and bool(value.strip())


def load(path):
    rec = json.loads(Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_dict)
    require(isinstance(rec, dict), "expected a JSON object")
    allowed = set(CONTEXT) | {"version", "samples", "pairs", "failures", "checks",
                               "caps", "observed", "notes"}
    extra = set(rec) - allowed
    require(not extra, "unknown fields: " + ", ".join(sorted(extra)))
    for key in CONTEXT + ("version",):
        require(label(rec.get(key)), f"missing or invalid {key}")
    require(rec["better"] in ("lower", "higher"), "better must be lower or higher")
    xs = rec.get("samples")
    require(isinstance(xs, list) and xs and all(number(x) and x > 0 for x in xs),
            "samples must be a nonempty list of positive finite batch values")
    if "pairs" in rec:
        pairs = rec["pairs"]
        require(isinstance(pairs, list) and len(pairs) == len(xs) and
                all(label(p) for p in pairs) and len(set(pairs)) == len(xs),
                "pairs must contain one unique string ID per sample")
    require(type(rec.get("failures")) is int and rec["failures"] >= 0,
            "failures must be a nonnegative count")
    checks = rec.get("checks")
    require(isinstance(checks, dict) and set(checks) == set(CHECKS)
            and all(v is None or type(v) is bool for v in checks.values()),
            "checks must contain output, regression, limits, each true/false/null")
    caps, actual = rec.get("caps", {}), rec.get("observed", {})
    require(isinstance(caps, dict) and isinstance(actual, dict) and set(actual) == set(caps),
            "caps and observed must have identical metric keys")
    for k, cap in caps.items():
        require(label(k) and number(cap) and cap >= 0 and number(actual[k]) and actual[k] >= 0,
                "invalid cap or observation for " + k)
    return rec


def guard(rec):
    bad = [key for key in CHECKS if rec["checks"][key] is False]
    unknown = [key for key in CHECKS if rec["checks"][key] is None]
    if rec["failures"]:
        bad.append("failed runs: %d" % rec["failures"])
    for key, cap in rec.get("caps", {}).items():
        if rec["observed"][key] > cap:
            bad.append(f"{key}: {rec['observed'][key]} > {cap}")
    return {"failed": bad, "unknown": unknown}


def gain(before, after, sign):
    value = sign * ((before - after) / before) * 100
    require(math.isfinite(value), "out-of-range result; rescale both inputs")
    return value


def interval(a, b, sign, paired):
    """Percentile bootstrap of relative median change over independent batches."""
    rng = random.Random(SEED)
    values = []
    for _ in range(RESAMPLES):
        if paired:
            ids = rng.choices(range(len(a)), k=len(a))
            x = median(a[i] for i in ids)
            y = median(b[i] for i in ids)
        else:
            x = median(rng.choices(a, k=len(a)))
            y = median(rng.choices(b, k=len(b)))
        values.append(gain(x, y, sign))
    values.sort()
    return [values[RESAMPLES // 40 - 1], values[-(RESAMPLES // 40)]]


def summary(rec):
    xs = rec["samples"]
    center = median(xs)
    require(math.isfinite(center), "out-of-range median; rescale both inputs")
    return dict(version=rec["version"], n=len(xs), median=center, min=min(xs), max=max(xs),
                failures=rec["failures"], observed=rec.get("observed", {}), checks=guard(rec))


def compare(old, new, target=None, confirm=False):
    mismatch = [k for k in CONTEXT + ("caps",) if old.get(k) != new.get(k)]
    require(not mismatch, "incomparable: " + ", ".join(mismatch))
    sign = 1 if old["better"] == "lower" else -1
    if target is not None:
        require(number(target) and target > 0 and (sign == -1 or target < 100),
                "target must be positive and below 100 for lower-is-better metrics")
    a, b = old["samples"], new["samples"]
    paired = "pairs" in old or "pairs" in new
    if paired:
        require(set(old.get("pairs", [])) == set(new.get("pairs", [])), "pair IDs do not match")
        by_id = dict(zip(new["pairs"], b))
        b = [by_id[p] for p in old["pairs"]]
    base, test = summary(old), summary(new)
    result = dict(case=old["case"], metric=old["metric"], unit=old["unit"],
                  better=old["better"], baseline=base, candidate=test, paired=paired,
                  caps=old.get("caps", {}), target_pct=target, ci95_pct=None,
                  change="unverified", goal="unset" if target is None else "inconclusive")
    checks = [base["checks"], test["checks"]]
    if any(c["failed"] for c in checks):
        result.update(state="blocked", reason="failed checks or runs", gain_pct=None)
        return result
    result["gain_pct"] = gain(base["median"], test["median"], sign)
    if any(c["unknown"] for c in checks):
        result.update(state="unverified", reason="required checks are incomplete")
    elif not confirm:
        result.update(state="observed", reason="exploratory samples only")
    elif not (MIN_N <= min(len(a), len(b)) and max(len(a), len(b)) <= MAX_N):
        result.update(state="unverified", reason=f"confirmation expects {MIN_N}..{MAX_N} independent batches per version")
    else:
        lo, hi = interval(a, b, sign, paired)
        if hi <= lo:
            result.update(state="unverified", reason="degenerate interval; check resolution and independent batches")
            return result
        result.update(state="compared", ci95_pct=[lo, hi], bootstrap_draws=RESAMPLES, seed=SEED,
                      change="improved" if lo > 0 else "regressed" if hi < 0 else "uncertain")
        if target is not None:
            result["goal"] = "met" if lo >= target else "below" if hi < target else "inconclusive"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline")
    parser.add_argument("candidate")
    parser.add_argument("--target", type=float, help="relative improvement in percent, e.g. 50")
    parser.add_argument("--confirm", action="store_true",
                        help="assert fresh, independent confirmation batches with the same protocol")
    args = parser.parse_args()
    try:
        result = compare(load(args.baseline), load(args.candidate), args.target, args.confirm)
        print(json.dumps(result, ensure_ascii=True, allow_nan=False, indent=2))
        return 1 if result["state"] == "blocked" else 0
    except (ValueError, OSError, OverflowError, RecursionError) as ex:
        print(json.dumps({"state": "invalid", "reason": str(ex)}, ensure_ascii=True))
        return 2


if __name__ == "__main__":
    sys.exit(main())
