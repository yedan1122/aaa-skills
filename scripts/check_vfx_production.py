"""Offline CLI checks using synthetic values and optional local image/video tools."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

try:
    from PIL import Image
except ImportError:
    Image = None
try:
    import numpy
except ImportError:
    numpy = None

SCRIPTS = Path(__file__).resolve().parents[1] / "skills/aaa-game-vfx-design-review-v1-2-0/scripts"


class ProductionChecks(unittest.TestCase):
    def setUp(self):
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.steps = []
        self.plan = dict(target="band", keep=["anchor"], steps=self.steps)

    def invoke(self, name, *args, data=None, code=0):
        cmd = [sys.executable, "-B", str(SCRIPTS / (name + ".py")), *args]
        result = subprocess.run(cmd, input=json.dumps(data) if data is not None else "",
                                cwd=self.root, capture_output=True, encoding="utf-8", timeout=30)
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return json.loads(result.stdout) if result.stdout else None

    def store(self, name, data):
        (self.root / name).write_text(json.dumps(data), encoding="utf8")

    def batch(self, stage="local", key="width", old=1, new=3):
        uid = "take" + str(len(self.steps))
        step = dict(id=uid, stage=stage, want={key: new})
        self.steps.append(step)
        for phase in ["before", "after", "reopened"]:
            name = uid + "-" + phase + ".json"
            step[phase] = name
            values = dict(anchor="tip", width=3, glow=0)
            values[key] = old if phase == "before" else new
            self.store(name, dict(target="band", batch=uid, phase=phase, values=values))
        return step

    def modify(self, phase, **changes):
        path = self.steps[-1][phase]
        item = json.loads((self.root / path).read_text())
        item["values"].update(changes.pop("values", {}))
        self.store(path, dict(item, **changes))

    def verify(self, code=0):
        self.store("plan.json", self.plan)
        return self.invoke("check_revision", "plan.json", code=code)

    def test_local_is_technical_only(self):
        self.batch()
        result = self.verify()
        self.assertTrue(result["consistent"])
        self.assertEqual(result["visual_quality"], "not_assessed")

    def test_check_reopen(self):
        self.batch()
        self.modify("reopened", values={"width":1})
        self.assertEqual(self.verify(1)["checked"][0]["issues"], {"reopen_drift":["width"]})

    def test_changed_unplanned_or_wrong_type(self):
        self.batch(new=True)
        self.modify("after", values={"anchor":"base", "width":1})
        errors = self.verify(1)["checked"][0]["issues"]
        self.assertEqual(errors["unplanned"], ["anchor"])
        self.assertEqual(errors["wrong_result"], ["width"])

    def test_foreign_or_missing(self):
        self.batch()
        self.modify("after", batch="older")
        self.verify(2)
        self.modify("after", batch="take0", target="unrelated")
        self.verify(2)
        self.steps[0]["after"] = "missing.json"
        self.verify(2)

    def test_duplicate_key_and_reused_file(self):
        s = self.batch()
        s["reopened"] = s["after"]
        self.verify(2)
        (self.root / "plan.json").write_text('{"target":"x","target":"y"}')
        self.invoke("check_revision", "plan.json", code=2)

    def test_detail_requires_primary_observation(self):
        first = self.batch("main")
        self.batch("detail", key="glow", old=0, new=2)
        self.verify(2)
        first["accepted_at"] = "edge remains attached on turn"
        self.assertEqual(len(self.verify()["checked"]), 2)
        self.modify("before", values={"width":1})
        self.assertEqual(self.verify(1)["checked"][1]["issues"]["between_batches"], ["width"])

    def test_scope(self):
        first = self.batch("detail")
        self.verify(2)
        first.update(stage="local", want={"width":3, "glow":2})
        self.verify(2)
        first["want"] = {"anchor":"base"}
        self.verify(2)
        first.update(stage="main", want={"width":3}, accepted_at="frame 12")
        self.batch("detail", key="width", old=3, new=6)
        self.verify(2)

    def test_uv_nonuniform(self):
        d = dict(unit="m", strip=[[0,0,0],[0.5,1,0],[1,1,3]],
                 samples=[{"t":0,"u":0},{"t":0.5,"u":0.5},{"t":1,"u":1}])
        rows = self.invoke("path_motion", "-", data=d)["samples"]
        self.assertEqual([r["ds_per_second"] for r in rows[1:]], [2,6])
        d["samples"] = [{"t":0,"u":0},{"t":1,"u":1}]
        last = self.invoke("path_motion", "-", data=d)["samples"][-1]
        self.assertAlmostEqual(last["chord_per_second"], 10**0.5)

    def test_translating_strip_reverse_uv(self):
        d = dict(unit="m", samples=[
            dict(t=0,u=0.25,strip=[[1,0,0,0],[0,4,0,0]]),
            dict(t=0.5,u=0.25,strip=[[1,0,1,0],[0,4,1,0]])])
        last = self.invoke("path_motion", "-", data=d)["samples"][-1]
        self.assertEqual((last["s"],last["ds_per_second"],last["chord_per_second"]), (3,0,2))

    def test_path_rejects_ambiguous_data(self):
        d = dict(unit="px", strip=[[0,1,0],[1,2,3]])
        for t,u in [(0,1),(1,2),(1,True),(1,float("inf"))]:
            self.invoke("path_motion", "-", data=dict(d,samples=[dict(t=0,u=0),dict(t=t,u=u)]), code=1)
        for strip in [[[0,0,0],[0,1,0]], [[0,0,0],[1,0,0]], [[0,0,0],[1,1,1],[0,2,3]]]:
            self.invoke("path_motion", "-", data=dict(d,strip=strip,samples=[dict(t=0,u=0),dict(t=1,u=1)]), code=1)

    @unittest.skipUnless(Image, "Pillow unavailable")
    def test_mask_edges_and_channel(self):
        img = Image.new("L", (4,1))
        img.putdata([255,0,128,255])
        img.save(self.root / "test.png")
        out = self.invoke("mask_coverage", "test.png", "--channel", "L", "--cutoffs", "0","128","255",
                          "--region", "1","0","4","1")["tests"]
        self.assertEqual([x["pixels"] for x in out], [2,1,0])
        self.assertEqual(out[1]["bbox"], [3,0,4,1])
        self.assertIsNone(out[2]["bbox"])
        self.invoke("mask_coverage", "test.png", "--channel","A","--cutoffs","0",code=1)
        self.invoke("mask_coverage", "test.png", "--channel","L","--cutoffs","256",code=1)

    def test_timing(self):
        for end,start,peak,duration in [(500,500,1,1000),(650,400,2,1000),(450,550,1,900)]:
            d = dict(window_ms=[0,1000],layers=[dict(id="a",group="g",visible_ms=[0,end]),
                                                dict(id="b",group="g",visible_ms=[start,1000])])
            stats = self.invoke("overlap","-",data=d)["total"]
            self.assertEqual((stats["peak"],stats["any_visible_ms"]), (peak,duration))

    @unittest.skipUnless(numpy is not None and shutil.which("ffmpeg"), "FFmpeg or NumPy unavailable")
    def test_trace(self):
        px = numpy.zeros((3,16,32,3), dtype=numpy.uint8)
        px[0,3:7,4:8,0] = 255
        px[1,3:7,8:12,0] = 255
        subprocess.run(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","32x16",
                        "-r","10","-i","pipe:0","-c:v","ffv1","-pix_fmt","bgr0","block.mkv"],
                       input=px.tobytes(), cwd=self.root, timeout=20, check=True)
        s = self.invoke("trace_motion","block.mkv","--roi","0,0,32,16","--frames","0,1,2",
                        "--rule","R-G:40")["samples"]
        self.assertEqual([r["pixels"] for r in s], [16,16,0])
        self.assertEqual(s[1]["delta_xy_px"], [4,0])
        self.assertIsNone(s[2]["delta_xy_px"])


if __name__ == "__main__":
    unittest.main()
