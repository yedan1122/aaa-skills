#!/usr/bin/env python3
"""Read a few source frames. Report colour-mask bounds in screen space only."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys

RULE = re.compile(r"([RGB])(?:-([RGB]))?:(-?\d{1,3})$")
INFO = re.compile(r"Parsed_showinfo.*?\bn:\s*\d+.*?\bpts_time:\s*(\S+).*?\bs:(\d+)x(\d+)")

def integers(raw):
    result = [int(s) for s in raw.split(",")]
    if not result or min(result) < 0:
        raise ValueError("Use comma-separated nonnegative integers.")
    return result

def read_args():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video", type=Path)
    p.add_argument("--frames", required=True, type=integers, help="0-based frame numbers, comma-separated")
    p.add_argument("--roi", required=True, type=integers, help="left,top,width,height in displayed pixels")
    p.add_argument("--rule", required=True, action="append", help="strict > threshold, e.g. R-B:30 or G:125. Repeat for AND.")
    return p.parse_args()

def trace(args):
    if not args.video.is_file():
        raise ValueError("Expected a local video file.")
    frames = sorted(set(args.frames))
    if len(frames) > 64 or len(args.roi) != 4:
        raise ValueError("Use 1-64 frames and an x,y,w,h rectangle.")
    x, y, w, h = args.roi
    if w < 1 or h < 1 or len(frames)*w*h*3 > 100_000_000:
        raise ValueError("Use a smaller positive crop or fewer frames (raw RGB <= 100 MB).")
    rules = []
    for rule in args.rule:
        match = RULE.fullmatch(rule.upper())
        if not match:
            raise ValueError("Invalid rule. Example: --rule R-G:40 --rule R-B:30")
        a, b, threshold = match.groups()
        if a == b or not -255 <= int(threshold) <= 255:
            raise ValueError("Use different channels and a threshold from -255 to 255.")
        rules.append((a, b, int(threshold)))
    import numpy as np
    select = "+".join(f"eq(n\\,{n})" for n in frames)
    filt = f"select={select},showinfo,format=rgb24,crop={w}:{h}:{x}:{y}:exact=1"
    cmd = ["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-loglevel", "info",
           "-xerror", "-protocol_whitelist", "file,pipe", "-i", str(args.video.resolve()),
           "-map", "0:v:0", "-an", "-sn", "-dn", "-vf", filt, "-fps_mode", "passthrough",
           "-frames:v", str(len(frames)), "-pix_fmt", "rgb24", "-f", "rawvideo", "pipe:1"]
    cp = subprocess.run(cmd, capture_output=True, timeout=150)
    err = cp.stderr.decode("utf-8", "replace")
    if cp.returncode:
        raise ValueError("FFmpeg could not decode the requested region. " + err[-430:])
    stamps = INFO.findall(err)
    if len(stamps) != len(frames) or len(cp.stdout) != len(frames)*w*h*3:
        raise ValueError("Missing source frames or timestamps. Check the frame list and FFmpeg version.")
    if any(x+w > int(sw) or y+h > int(sh) for _,sw,sh in stamps):
        raise ValueError("ROI extends beyond the displayed image.")
    samples = np.frombuffer(cp.stdout, dtype=np.uint8).reshape(len(frames),h,w,3)
    rows = []
    prev = None
    for n, im, (stamp, _, _) in zip(frames, samples, stamps):
        rgb = dict(zip("RGB", im.astype(np.int16).transpose(2,0,1)))
        mask = np.ones((h,w), dtype=bool)
        for a, b, threshold in rules:
            mask &= (rgb[a] - (rgb[b] if b else 0) > threshold)
        stamp = float(stamp)
        if not np.isfinite(stamp):
            raise ValueError("Non-finite timestamp.")
        row = dict(frame=n, pts_s=stamp, pixels=int(mask.sum()), box_xywh=None,
                   center_px=None, touches_edge=None, delta_xy_px=None, dt_s=None)
        if row["pixels"]:
            xs = np.flatnonzero(mask.any(axis=0))
            ys = np.flatnonzero(mask.any(axis=1))
            l,r,t,d = map(int,(xs[0],xs[-1],ys[0],ys[-1]))
            center = (x+(l+r)/2, y+(t+d)/2)
            row.update(box_xywh=[x+l,y+t,r-l+1,d-t+1], center_px=center,
                       touches_edge=l==0 or t==0 or r==w-1 or d==h-1)
            if prev and not row["touches_edge"] and stamp > prev[0]:
                row.update(delta_xy_px=[v-u for u,v in zip(prev[1],center)],dt_s=round(stamp-prev[0],9))
            prev = None if row["touches_edge"] else (stamp,center)
        else:
            prev = None
        rows.append(row)
    return dict(measure="colour mask bounding box, not gameplay motion",roi=args.roi,
                rules=args.rule,samples=rows)

if __name__ == "__main__":
    try:
        print(json.dumps(trace(read_args()),ensure_ascii=False,allow_nan=False))
    except (ValueError, OSError, ImportError, subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
