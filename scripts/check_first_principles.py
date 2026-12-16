"""Reproduce the 2026-12-16 synthetic comparisons. Uses no player or project files."""

import csv
import importlib.util
import json
import math
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
SKILLS = Path(__file__).resolve().parents[1] / "skills"


def load_helper(name, prefix):
    candidates = list(SKILLS.glob(f"{prefix}*/scripts/{name}.py"))
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one {name}.py, found {len(candidates)}")
    spec = importlib.util.spec_from_file_location(name, candidates[0])
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check_cohorts(directory):
    audit = load_helper("cohort_audit", "aaa-game-qa-release-review-").audit
    cases = []
    for shared in [True, False]:
        path = directory / ("shared.csv" if shared else "disjoint.csv")
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["player_id", "active_days", "first_branch", "completed"]
                            + [f"spend_{j}" for j in range(5)])
            for i in range(100):
                spends = [10000 if (i < 20 if shared else i // 20 == j) else 0
                          for j in range(5)]
                writer.writerow([f"p{i}", 5, "example", 1, *spends])
        data = audit(path, 5, 30)["overall"]
        assert data["net_cents"] == 1_000_000 and data["arpu_cents"] == 10000
        assert all(x["buyers"] == 20 and x["net_cents"] == 200000
                   for x in data["systems"].values())
        cases.append(data)
    assert len(cases[0]["systems"]) == 5
    assert cases[0]["systems"] == cases[1]["systems"]
    assert [x["payers"] for x in cases] == [20, 100]
    assert [x["arppu_cents"] for x in cases] == [50000, 10000]
    print("Cohorts: identical system totals, payers 20 vs 100, ARPPU 500 vs 100")


def check_cost(directory):
    perf = load_helper("compare_runs", "aaa-autonomous-performance-optimization-")

    def run(boundary, samples, variant):
        record = dict(case="two paths", input="fixed synthetic trace",
                      environment="model", conditions="no extra overhead",
                      boundary=boundary, metric="wait", unit="ms", better="lower",
                      version=variant, samples=samples, failures=0,
                      checks=dict(output=True, regression=True, limits=True),
                      caps=dict(memory=250), observed=dict(memory=200))
        path = directory / f"{boundary}-{variant}.json"
        path.write_text(json.dumps(record), encoding="utf-8")
        return perf.load(path)

    other = [22, 23, 24]
    for label, merge, expected in [
        ("local", lambda a, b: a, 700 / 18),
        ("parallel", max, 0),
        ("serial", lambda a, b: a + b, 700 / 41),
    ]:
        before = [merge(a, b) for a, b in zip([17, 18, 19], other)]
        after = [merge(a, b) for a, b in zip([10, 11, 12], other)]
        report = perf.compare(run(label, before, "base"), run(label, after, "change"))
        assert math.isclose(report["gain_pct"], expected)
        print(f"{label}: {before[1]} -> {after[1]} ms, {expected:.2f}%")


def check_models():
    # A circular point test, excluding colliders, obstacles and elevation.
    radius = 3
    assert math.isclose((2 * radius) ** 2 / radius ** 2, 4)
    assert math.isclose((math.sqrt(2) * radius) ** 2 / radius ** 2, 2)
    assert [d * d <= (2 * radius) ** 2 for d in [5, 6, 7]] == [True, True, False]
    # Same-phase transfer only if corresponding cycles really share a marker.
    assert math.isclose((1.6 / 2) * 1.2, 0.96)
    assert not math.isclose((1.6 % 1.2) / 1.2, 1.6 / 2)
    # Reversal and phase shifts do not change a planar circular locus.
    for omega in [-3, 1, 4]:
        for frame in range(120):
            angle = omega * frame / 60 + 0.3
            distance = math.hypot(radius * math.cos(angle), radius * math.sin(angle))
            assert math.isclose(distance, radius)
    print("Models: radius, normalized phase and planar orbit assertions passed")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so checks are enabled.")
    with tempfile.TemporaryDirectory() as work:
        check_cohorts(Path(work))
        check_cost(Path(work))
        check_models()
