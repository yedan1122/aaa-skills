"""Regression checks for the animation skill's optional CSV inspector, using only synthetic inputs."""

import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
PROBE = ROOT / "skills/aaa-motion-design-animation-direction-v1-0-0/scripts/motion_probe.py"
DATA = """clip,time_s,ax,ay,bx,by
test,0,0,0,3,4
test,0.5,0,0,0,5
test,1,0,0,3,4
"""


def run(mode, options="", expected=0, data=DATA, point="ax,ay"):
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / "points.csv"
        path.write_text(data, encoding="utf-8")
        cmd = [sys.executable, str(PROBE), mode, str(path), "--point", point, *options.split()]
        result = subprocess.run(cmd, capture_output=True, encoding="utf-8", timeout=20)
    if result.returncode != expected or "Traceback" in result.stderr:
        raise AssertionError((mode, result.returncode, result.stdout, result.stderr))
    if expected != 2:
        return json.loads(result.stdout)["tracks"]


def main():
    if not __debug__:
        raise SystemExit("Run without -O so assertions are enabled.")
    assert run("hold", "--tol 0.01")[0]["within_position_tolerance"]
    drift = DATA.replace("0.5,0,", "0.5,0.1,")
    assert run("hold", "--tol 0.01", 1, drift)[0]["first_over_at_s"] == 0.5
    stats = run("stats", "--group clip", point="bx,by")[0]
    assert math.isclose(stats["path_length"], 2 * math.sqrt(10))
    loop = run("loop", "--max-gap 0.51 --tol 0.01", point="bx,by")[0]
    assert loop["within_position_tolerance"] and loop["approx_seam_velocity_difference"] > 12
    broken = DATA.replace("1,0,0,3", "1,0.5,0,3")
    assert run("loop", "--tol 0.01", 1, broken)[0]["max_position_error"] == 0.5
    link = "--other bx,by --length 5 --tol 0.01"
    assert run("link", link)[0]["within_position_tolerance"]
    assert run("link", link, 1, DATA.replace(",0,5\n", ",0,6\n"))[0]["error_at_s"] == 0.5
    xyz = "time_s,a,b,c,p,q,r\n0,0,0,0,1,2,2\n1,0,0,0,2,2,1\n"
    assert run("link", "--other p,q,r --length 3 --tol 0", 0, xyz, "a,b,c")[0]["max_position_error"] == 0
    grouped = DATA + DATA.split("\n", 1)[1].replace("test", "other")
    assert len(run("hold", "--group clip", data=grouped)) == 2

    for bad in ["0", "1.5", "NaN", "inf", ""]:
        run("hold", expected=2, data=DATA.replace("0.5", bad))
    for bad in [DATA.replace("ax", "ay"), DATA.replace("ax", "apple"), DATA.replace("0.5,", "0.5,,")]:
        run("hold", expected=2, data=bad)
    run("hold", "--max-gap 0.3", 2)
    run("hold", "--tol -1", 2)
    run("loop", expected=2, data=DATA.split("test,1")[0])
    run("link", "--length 3 --other bx,by,clip", 2)
    run("link", "--other bx,by", 2)
    run("stats", "--tol 0", 2)
    print("OK: 9 numerical and 14 input-validation cases passed.")


if __name__ == "__main__":
    main()
