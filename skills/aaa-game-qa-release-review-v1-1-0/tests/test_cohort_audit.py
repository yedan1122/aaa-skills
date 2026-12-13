import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "cohort_audit.py"
HEADER = "player_id,active_days,first_branch,completed,spend_a\n"
OPTIONS = ("--active-days", "5", "--window-days", "30")


class CohortAuditTests(unittest.TestCase):
    def invoke(self, data, options=OPTIONS):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "players.csv"
            path.write_bytes(data if isinstance(data, bytes) else data.encode())
            result = subprocess.run(
                [sys.executable, "-B", str(SCRIPT), str(path), *options],
                capture_output=True, text=True, encoding="utf-8",
            )
        self.assertNotIn("secret-42", result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def report(self, data):
        result = self.invoke(data)
        self.assertEqual(result.returncode, 0, result.stderr)
        return json.loads(result.stdout)

    def reject(self, data, options=OPTIONS):
        result = self.invoke(data, options)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")

    def test_threshold_boundaries_unknowns_and_nonpayers(self):
        result = self.report(HEADER + "secret-42,5,A,1,120\nb,30,A,?,0\nc,4,B,0,40\nd,0,?,?,0\n")
        self.assertEqual(result["active_days_threshold"], 5)
        self.assertEqual(result["window_days"], 30)
        self.assertNotIn("by_segment", result)
        group = result["overall"]
        self.assertEqual(group["players"], 4)
        self.assertEqual(group["completion"], {
            "independent": 1, "not_independent": 1, "unknown": 2,
            "known_rate": 0.5, "lower": 0.25, "upper": 0.75,
        })
        self.assertEqual(group["engagement"], {
            "high_paying": 1, "high_zero": 1, "low_paying": 1, "low_zero": 1,
        })
        self.assertEqual(group["net_cents"], 160)
        self.assertEqual(group["payers"], 2)
        self.assertEqual(group["payer_rate"], 0.5)
        self.assertEqual(group["arpu_cents"], 40)
        self.assertEqual(group["arppu_cents"], 80)
        self.assertEqual(group["systems"]["spend_a"], {
            "net_cents": 160, "buyers": 2, "buyer_rate": 0.5,
            "per_player_cents": 40, "per_buyer_cents": 80,
        })
        self.assertEqual(group["breadth_counts"], [2, 2])
        self.assertEqual(group["all_systems_rate"], 0.5)
        branches = result["by_first_branch"]
        self.assertEqual({k: v["players"] for k, v in branches.items()}, {"A": 2, "B": 1, "?": 1})
        self.assertEqual(branches["A"]["completion"]["known_rate"], 1)
        self.assertEqual(branches["A"]["completion"]["lower"], 0.5)
        self.assertEqual(branches["B"]["completion"]["known_rate"], 0)

    def test_equal_averages_and_system_buyers_different_breadth(self):
        header = HEADER.rstrip() + ",spend_b,spend_c\n"
        common = "p3,2,A,0,0,100,0\np4,2,A,1,0,0,0\n"
        a = self.report(header + "p1,2,A,1,100,100,100\np2,2,A,0,100,0,0\n" + common)["overall"]
        b = self.report(header + "p1,2,A,1,100,100,0\np2,2,A,0,100,0,100\n" + common)["overall"]
        for key in ("systems", "arpu_cents", "arppu_cents", "payer_rate"):
            self.assertEqual(a[key], b[key])
        self.assertEqual(a["arpu_cents"], 125)
        self.assertEqual(a["arppu_cents"], 500 / 3)
        self.assertEqual(a["systems"]["spend_c"]["per_player_cents"], 25)
        self.assertEqual(a["systems"]["spend_c"]["per_buyer_cents"], 100)
        self.assertEqual(a["breadth_counts"], [1, 2, 0, 1])
        self.assertEqual(b["breadth_counts"], [1, 1, 2, 0])
        self.assertEqual(a["all_systems_rate"], 0.25)
        self.assertEqual(b["all_systems_rate"], 0)

    def test_undefined_rates_are_null(self):
        group = self.report(HEADER + "p1,0,?,?,0\n")["overall"]
        self.assertIsNone(group["completion"]["known_rate"])
        self.assertEqual(group["completion"]["lower"], 0)
        self.assertEqual(group["completion"]["upper"], 1)
        self.assertEqual(group["arpu_cents"], 0)
        self.assertIsNone(group["arppu_cents"])
        self.assertIsNone(group["systems"]["spend_a"]["per_buyer_cents"])

    def test_segments_keep_separate_branch_denominators(self):
        result = self.report(
            '\ufeffsegment,first_branch,completed,spend_装饰,active_days,player_id\n'
            'A,"入口,左",1,110,5,secret-42\nB,"入口,左",0,0,6,p2\nB,?,1,20,2,p3\n'
        )
        self.assertEqual(result["by_first_branch"]["入口,左"]["players"], 2)
        segments = result["by_segment"]
        self.assertEqual(segments["A"]["overall"]["payer_rate"], 1)
        self.assertEqual(segments["B"]["overall"]["payer_rate"], 0.5)
        self.assertEqual(segments["B"]["by_first_branch"]["入口,左"]["payers"], 0)
        self.assertEqual(segments["B"]["by_first_branch"]["?"]["net_cents"], 20)

    def test_positive_spend_ranks_and_tail(self):
        rows = ["zero,1,A,0,0"] + [f"p{i},2,A,1,{i}" for i in range(1, 102)]
        r = self.report(HEADER + "\n".join(rows))["overall"]
        self.assertEqual(r["positive_spend"], {
            "p50_cents": 51, "p90_cents": 91, "p99_cents": 100,
            "top_1pct_count": 2, "top_1pct_share": 201 / 5151,
        })
        self.assertEqual(r["all_systems_rate"], 101/102)
        self.assertEqual(r["all_systems_payer_rate"], 1.0)
        empty = self.report(HEADER + "p,1,?,0,0")["overall"]
        self.assertIsNone(empty["positive_spend"]["top_1pct_share"])
        self.assertIsNone(empty["positive_spend"]["p50_cents"])
        self.assertIsNone(empty["all_systems_payer_rate"])

    def test_five_systems_same_total_different_cross_buy(self):
        hdr = HEADER.rstrip() + ",spend_b,spend_c,spend_d,spend_e\n"
        zero = "".join(f"z{i},0,?,0,0,0,0,0,0\n" for i in range(900))
        mix = "".join(f"p{i},5,start,1,2000,2000,2000,2000,2000\n" for i in range(100))
        solo = "".join(f"p{i},5,start,1," + ",".join("10000" if j == i % 5 else "0"
                      for j in range(5)) + "\n" for i in range(100))
        a,b = [self.report(hdr + zero + rows)["overall"] for rows in (mix,solo)]
        for g in (a,b):
            self.assertEqual(g["arpu_cents"], 1000)
            self.assertEqual(g["arppu_cents"], 10000)
            self.assertTrue(all(s["net_cents"] == 200000 for s in g["systems"].values()))
        self.assertEqual((a["all_systems_payer_rate"],b["all_systems_payer_rate"]), (1,0))
        self.assertEqual(a["all_systems_rate"], .1)
        self.assertEqual(b["systems"]["spend_d"]["per_buyer_cents"], 10000)

    def test_bad_headers_or_empty_input(self):
        self.reject("")
        self.reject(HEADER)
        self.reject(HEADER.replace(",spend_a", "") + "secret-42,1,A,1\n")
        for header in (HEADER.replace("player_id", "id"), HEADER.replace("spend_a", "spend_")):
            self.reject(header + "secret-42,1,A,1,1\n")
        for key in ("completed", "spend_a", "spend_A", "spend_total", "extra"):
            with self.subTest(key=key):
                self.reject(HEADER.rstrip() + "," + key + "\nsecret-42,1,A,1,1,1\n")

    def test_any_bad_row_rejects_entire_input_without_echo(self):
        good = HEADER + "secret-42,1,A,1,7\n"
        for bad in ("", "secret-42,1,A,1,7", "p2,1,A,1", "p2,1,A,1,1,1", ",1,A,1,2",
                    "?,1,A,1,2", "p2,-1,A,1,2", "p2,31,A,1,2", "p2,0.5,A,1,2",
                    "p2,1,,1,2", "p2,1,A,,1", "p2,1,A,yes,1", 'p2,1,"bad,1,2',
                    "p2,1,A,1,-1", "p2,1,A,1,", "p2,1,A,1,0.1", "p2,1,A,1,nan"):
            with self.subTest(bad=bad):
                self.reject(good + bad + "\n")
        self.reject(good.encode() + b"\xff")
        self.reject(HEADER.rstrip() + ",segment\nsecret-42,1,A,1,1,?\n")
        self.reject(HEADER.rstrip() + ",segment\nsecret-42,1,A,1,1,A\nsecret-42,1,B,0,0,B\n")

    def test_require_explicit_consistent_window_and_threshold(self):
        data = HEADER + "secret-42,0,A,1,0\n"
        self.reject(data, ())
        for high, window in (("0", "30"), ("31", "30"), ("5", "0"), ("3.5", "30"), ("1", "x")):
            with self.subTest(high=high, window=window):
                self.reject(data, ("--active-days", high, "--window-days", window))


if __name__ == "__main__":
    unittest.main()
