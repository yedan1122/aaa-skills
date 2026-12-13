import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "cue_audit.py"
HEADER = "trial_id,variant,context,truth,status,answer\n"
OPTIONS = ("--labels", "左", "右", "中")


class CueAuditTests(unittest.TestCase):
    def invoke(self, data, options=OPTIONS):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "trials.csv"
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
        return json.loads(result.stdout)["by_variant"]

    def reject(self, data, options=OPTIONS):
        result = self.invoke(data, options)
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertEqual(result.stdout, "")

    def test_all_outcomes_and_directional_errors(self):
        result = self.report(
            "\ufeff" + HEADER +
            "secret-42,A,静音,左,on_time,左\n2,A,静音,左,on_time,右\n"
            "3,A,静音,左,late,左\n4,A,静音,左,late,中\n"
            "5,A,静音,左,no_answer,\n6,A,静音,左,missing,\n"
            "7,A,静音,左,no_opportunity,\n8,A,静音,左,unknown_opportunity,\n"
        )["A"]
        cell = result["by_context"]["静音"]["左"]
        self.assertEqual(cell["counts"], {
            "on_time_correct": 1, "on_time_wrong": 1, "late_correct": 1, "late_wrong": 1,
            "no_answer": 1, "missing": 1, "no_opportunity": 1, "unknown_opportunity": 1,
        })
        self.assertEqual(cell["confused_as"], {"on_time": {"右": 1}, "late": {"中": 1}})
        self.assertEqual(cell["end_to_end"], {"n": 8, "lower": 1/8, "upper": 3/8})
        self.assertEqual(cell["with_opportunity"], {"n": 6, "lower": 1/6, "upper": 2/6})
        self.assertEqual(result["overall"]["counts"], cell["counts"])

    def test_variants_contexts_and_truths_do_not_share_denominators(self):
        result = self.report(
            HEADER + '1,A,"静音,低档",左,on_time,右\n2,A,"静音,低档",右,on_time,左\n'
            '3,A,"静音,低档",左,on_time,右\n4,A,耳机,左,on_time,左\n'
            '5,B,耳机,左,on_time,左\n6,B,耳机,左,no_opportunity,\n'
        )
        cells = result["A"]["by_context"]["静音,低档"]
        self.assertEqual(cells["左"]["confused_as"]["on_time"], {"右": 2})
        self.assertEqual(cells["右"]["confused_as"]["on_time"], {"左": 1})
        self.assertEqual(cells["左"]["with_opportunity"]["n"], 2)
        self.assertEqual(cells["右"]["with_opportunity"]["n"], 1)
        a = result["A"]["overall"]
        self.assertEqual(a["end_to_end"], {"n": 4, "lower": .25, "upper": .25})
        b = result["B"]["overall"]
        self.assertEqual(b["end_to_end"], {"n": 2, "lower": .5, "upper": .5})
        self.assertEqual(b["with_opportunity"], {"n": 1, "lower": 1, "upper": 1})

    def test_no_opportunity_denominator_and_unknown_outcomes(self):
        result = self.report(
            HEADER + "1,A,静音,左,no_opportunity,\n2,A,静音,左,unknown_opportunity,\n"
            "3,B,静音,左,missing,\n"
        )
        a = result["A"]["overall"]
        self.assertEqual(a["with_opportunity"], {"n": 0, "lower": None, "upper": None})
        self.assertEqual(a["end_to_end"], {"n": 2, "lower": 0, "upper": .5})
        b = result["B"]["overall"]
        self.assertEqual(b["with_opportunity"], {"n": 1, "lower": 0, "upper": 1})

    def test_bad_header_or_labels(self):
        row = "secret-42,A,静音,左,on_time,左\n"
        for header in ("", HEADER.replace("truth", "context"), HEADER.replace("answer", "extra"),
                       HEADER.replace("truth,status", "status,truth"), HEADER.rstrip() + ",extra\n"):
            self.reject(header + row)
        self.reject("")
        self.reject(HEADER)
        for options in ((), ("--labels", "左", "左"), ("--labels", "左", "?"),
                        ("--labels", "左", " 右"), ("--labels", "左", "")):
            self.reject(HEADER + row, options)

    def test_bad_row_rejects_entire_file_without_echo(self):
        good = HEADER + "secret-42,A,耳机,右,on_time,右\n"
        for bad in ("", "secret-42,B,静音,左,no_answer,", ",A,静音,左,no_answer,",
                    "2,A,静音,左,no_answer", "2,A,静音,左,no_answer,,",
                    "2,?,静音,左,no_answer,", "2,A,,左,no_answer,", "2,A,静音,上,on_time,左",
                    "2,A,静音,左,on_time,上", "2,A,静音,左,on_time,", "2,A,静音,左,late,",
                    "2,A,静音,左,typo,", "2,A,静音,左,missing,左", "2,A,静音,左,no_answer,左",
                    "2,A,静音,左,no_opportunity,左", "2,A,静音,左,unknown_opportunity,左",
                    '2,A,"静音,左,on_time,左'):
            with self.subTest(bad=bad):
                self.reject(good + bad + "\n")
        self.reject(good.encode() + b"\xff")


if __name__ == "__main__":
    unittest.main()
