import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "frame_stats.py"


class FrameStatsTests(unittest.TestCase):
    def invoke(self, trace, *args):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "trace.csv"
            path.write_bytes(trace.encode("utf-8") if isinstance(trace, str) else trace)
            return subprocess.run(
                [sys.executable, "-B", str(SCRIPT), str(path), *args],
                capture_output=True, text=True,
            )

    def stats(self, *args):
        result = self.invoke(*args)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def assert_rejected(self, error, *args):
        result = self.invoke(*args)
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")
        self.assertIn(error, result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_nearest_rank_and_no_implicit_budget(self):
        trace = "frame_ms\n" + "\n".join(map(str, range(100, 0, -1)))
        self.assertEqual(self.stats(trace), {
            "sample_count": 100, "duration_ms": 5050,
            "p50_ms": 50, "p95_ms": 95, "p99_ms": 99,
            "max_frame": {"index": 1, "frame_ms": 100, "event": None},
        })

    def test_fractional_ranks_round_up(self):
        trace = "frame_ms\n" + "\n".join(map(str, range(1, 102)))
        result = self.stats(trace)
        self.assertEqual([result[f"p{p}_ms"] for p in (50, 95, 99)], [51, 96, 100])

    def test_single_frame_exactly_on_budget(self):
        result = self.stats("frame_ms,event\n16.7,\n", "--budget-ms", "16.7")
        for key in ("p50_ms", "p95_ms", "p99_ms", "duration_ms", "budget_ms"):
            self.assertEqual(result[key], 16.7)
        self.assertIsNone(result["max_frame"]["event"])
        self.assertEqual(result["over_budget_count"], 0)
        self.assertEqual(result["over_budget_ratio"], 0)
        self.assertIsNone(result["longest_over_budget_run"])

    def test_run_to_last_frame_and_first_peak_with_event(self):
        trace = '\ufeffevent,frame_ms\n,10\n"火花,爆发",60\n,16.7\n,60\n,22.5\n,17\n'
        result = self.stats(trace, "--budget-ms", "16.7")
        self.assertEqual(result["max_frame"], {
            "index": 2, "frame_ms": 60, "event": "火花,爆发",
        })
        self.assertEqual(result["over_budget_count"], 4)
        self.assertAlmostEqual(result["over_budget_ratio"], 4 / 6)
        self.assertEqual(result["longest_over_budget_run"], {
            "start_index": 4, "end_index": 6, "frame_count": 3, "duration_ms": 99.5,
        })

    def test_first_longest_by_count_even_if_shorter_in_time(self):
        result = self.stats("frame_ms\n18\n19\n16\n200\n300\n", "--budget-ms", "16")
        self.assertEqual(result["longest_over_budget_run"], {
            "start_index": 1, "end_index": 2, "frame_count": 2, "duration_ms": 37,
        })

    def test_empty_invalid_or_ambiguous_csv(self):
        for trace, error in [
            ("", "header"), ("event\nready\n", "header"),
            ("frame_ms,session\n1,A\n2,B\n", "header"),
            ("frame_ms,frame_ms\n1,2\n", "header"),
            ("frame_ms\n", "at least one frame"),
            ("frame_ms\n5\n\n4\n", "line 3"),
            ("frame_ms,event\n2\n", "line 2"),
            ("frame_ms\n1,2\n", "line 2"),
            ('frame_ms,event\n1,"unclosed', "unexpected end"),
            (b"frame_ms\n\xff\n", "decode"),
            ("frame_ms\n1e308\n1e308\n", "overflow"),
        ]:
            with self.subTest(trace=trace):
                self.assert_rejected(error, trace)

    def test_bad_frame_or_budget_fails_whole_command(self):
        for raw in ("", " ", "wrong", "NaN", "inf", "-inf", "1e999", "0", "-0.1"):
            with self.subTest(raw=raw):
                trace = f"frame_ms,event\n7,start\n{raw},bad\n5,end\n"
                self.assert_rejected("line 3: frame_ms", trace)
                self.assert_rejected("--budget-ms must", "frame_ms\n5\n", f"--budget-ms={raw}")


if __name__ == "__main__":
    unittest.main()
