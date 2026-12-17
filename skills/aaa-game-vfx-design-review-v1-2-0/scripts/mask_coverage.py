#!/usr/bin/env python3
"""Measure one stored 8-bit channel at multiple cutoffs over a local image region."""
import argparse
import json
from pathlib import Path
import sys


def measure(path, channel, cutoffs, region):
    try:
        from PIL import Image
    except ImportError:
        raise ValueError("需要 Pillow 才能读取图像") from None
    if not path.is_file():
        raise ValueError("请提供本地图像文件")
    if any(level < 0 or level > 255 for level in cutoffs):
        raise ValueError("阈值应在 0 至 255 之间")
    try:
        with Image.open(path) as img:
            if img.mode not in {"L", "LA", "RGB", "RGBA"} or channel not in img.getbands():
                raise ValueError(f"{img.mode} 不含可直接读取的 {channel} 通道")
            if getattr(img, "n_frames", 1) != 1:
                raise ValueError("请先选出指定帧")
            left, top, right, bottom = region or (0, 0, *img.size)
            if not (0 <= left < right <= img.width and 0 <= top < bottom <= img.height):
                raise ValueError("区域为空或超出图像")
            if (right-left)*(bottom-top) > 32_000_000:
                raise ValueError("请缩小测量区域")
            plane = img.crop((left, top, right, bottom)).getchannel(channel)
    except Image.DecompressionBombError as exc:
        raise ValueError("图像尺寸超出读取限制") from exc
    hist = plane.histogram()
    rows = []
    for level in sorted(set(cutoffs)):
        count = sum(hist[level+1:])
        rect = plane.point([255 if v > level else 0 for v in range(256)]).getbbox()
        if rect:
            rect = [rect[0]+left, rect[1]+top, rect[2]+left, rect[3]+top]
        rows.append(dict(above=level, pixels=count, coverage=count/sum(hist), bbox=rect))
    return dict(channel=channel, region=[left, top, right, bottom], tests=rows)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("image", type=Path)
    cli.add_argument("--channel", required=True, choices=list("RGBAL"))
    cli.add_argument("--cutoffs", required=True, type=int, nargs="+")
    cli.add_argument("--region", type=int, nargs=4, metavar=("X0", "Y0", "X1", "Y1"))
    args = cli.parse_args()
    try:
        print(json.dumps(measure(args.image, args.channel, args.cutoffs, args.region), allow_nan=False))
    except (OSError, ValueError, SyntaxError) as exc:
        sys.exit(str(exc))
