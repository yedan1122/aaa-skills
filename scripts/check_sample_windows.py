"""Exercise the QA sampling helper with synthetic times only. No game data."""
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from tempfile import TemporaryDirectory
import sys

sys.dont_write_bytecode = True
root = Path(__file__).resolve().parents[1]
[helper] = (root / "skills").glob("aaa-game-qa-release-review-*/scripts/sample_windows.py")
spec = spec_from_file_location("sample_windows", helper)
module = module_from_spec(spec)
spec.loader.exec_module(module)
describe = module.describe


def reject(*args, **options):
    try:
        describe(*args, **options)
    except ValueError:
        return
    raise AssertionError("accepted invalid input")


def check():
    for rate, low, high in [(60, 4, 5), (30, 2, 3), (15, 1, 2), (125, 8, 9)]:
        r = describe(0, 68, fps=rate)
        assert (r["minimum"], r["maximum"]) == (low, high)
    cases = [(0, 68, 15, 50, 1), (0, 32, 15, 50, 0), (0, 32, 15, 16, 1),
             (0, 100, 30, 0, 3), (-100, 0, 30, 0, 3), ("0.1", "0.2", 10000, 0, 1),
             (40, 80, 25, 0, 1), (12, 52, 25, 12, 1), (0, 1000, "29.97", 0, 30)]
    for start, end, fps, offset, expected in cases:
        r = describe(start, end, fps=fps, phase_ms=offset)
        assert r["count"] == expected and r["minimum"] <= expected <= r["maximum"]
    invalid = [(0, 0, 20, 0), (1, 0, 20, 0), (0, 1, 0, 0),
               (0, 1, 25, 40), (0, 1, 15, -1), (0, 1, "nan", 0), ("inf", 5, 1, 0)]
    for start, end, fps, offset in invalid:
        reject(start, end, fps=fps, phase_ms=offset)
    reject(0, 1)
    with TemporaryDirectory() as temp:
        f = Path(temp) / "times.csv"
        for times, count, bounded in [("-10\n0\n34\n68\n90\n", 2, True),
                                      ("-2\n70\n", 0, True), ("34\n67\n", 2, False)]:
            f.write_text("time_ms\n" + times, encoding="utf-8")
            r = describe(0, 68, trace=f)
            assert r["count"] == count and r["bounds_bracketed"] is bounded
        for data in ["wrong\n0", "time_ms\n", "time_ms\n2\n1", "time_ms\n1\n1",
                     "time_ms\nNaN", "time_ms\n0,2", "time_ms\n\n"]:
            f.write_text(data, encoding="utf-8")
            reject(0, 68, trace=f)
        reject(0, 68, trace=f, fps=25)
        reject(0, 68, trace=f, phase_ms=0)
    print("4 ranges, 9 fixed phases, 3 sample logs and 17 invalid inputs passed")


if __name__ == "__main__":
    check()
