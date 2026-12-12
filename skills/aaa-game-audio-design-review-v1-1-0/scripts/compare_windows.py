#!/usr/bin/env python3
"""Inspect one or two precisely specified decoded-audio windows. Python 3.9+ and ffmpeg."""
import argparse
from array import array
from fractions import Fraction
import json
import math
from pathlib import Path
import subprocess
import sys

def run(tool, args):
    # Only local files. No remote playlists or other protocols.
    result = subprocess.run([tool, "-v", "error", "-protocol_whitelist", "file"] + args,
                            capture_output=True, timeout=90)
    if result.returncode or result.stderr.strip():
        raise ValueError(result.stderr.decode(errors="replace").strip()[:400] or "decode failed")
    return result.stdout

def inspect(path, index, start, duration):
    path = Path(path).resolve(strict=True)
    if not path.is_file():
        raise ValueError("expected a local media file")
    streams = json.loads(run("ffprobe", ["-show_entries",
        "stream=index,codec_type,codec_name,sample_rate,channels,channel_layout,start_time",
        "-of","json",str(path)]))["streams"]
    audio = [s for s in streams if s["codec_type"] == "audio"]
    if not 0 <= index < len(audio):
        raise ValueError(f"requested audio stream a:{index} unavailable ({len(audio)} audio streams)")
    s = audio[index]
    hz, channels = int(s["sample_rate"]), int(s["channels"])
    first, n = round(start * hz), round(duration * hz)
    if first < 0 or n < 2 or n * channels > 12000000:
        raise ValueError("select a shorter window or at least two sample frames")
    pcm = array("f")
    pcm.frombytes(run("ffmpeg", ["-nostdin","-xerror","-i",str(path),"-map",f"0:a:{index}",
        "-af",f"atrim=start_sample={first}:end_sample={first+n}",
        "-f","f32le","-c:a","pcm_f32le","pipe:1"]))
    if sys.byteorder != "little":
        pcm.byteswap()
    if len(pcm) != n * channels:
        raise ValueError(f"window incomplete: requested {n}, decoded {len(pcm)//channels} sample frames")
    if not all(map(math.isfinite,pcm)):
        raise ValueError("non-finite sample")
    def db(amp):
        return None if amp == 0 else round(20 * math.log10(amp), 4)
    info = dict(file=path.name, stream=s, audio_stream_count=len(audio),
                video_start_times=[v.get("start_time") for v in streams if v["codec_type"]=="video"],
                start_sample=first, samples_per_channel=n, decoded_start_s=first/hz,
                window_s=n/hz, channel_stats=[])
    wave = []
    for i in range(channels):
        x = pcm[i::channels]
        peak = max(map(abs,x))
        info["channel_stats"].append(dict(channel_index=i, digital_silence=peak==0,
             sample_peak_dBFS=db(peak), rms_dBFS_full_scale_1=db(math.sqrt(math.fsum(a*a for a in x)/n))))
        wave.append(x)
    return info,wave

def corr(x,y):
    mx, my = math.fsum(x)/len(x), math.fsum(y)/len(y)
    xx = math.fsum((a-mx)**2 for a in x)
    yy = math.fsum((b-my)**2 for b in y)
    if xx == 0 or yy == 0:
        return None
    return round(math.fsum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(xx*yy),8)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--a",type=Fraction,default=Fraction(0),help="seconds from decoded audio start, decimal or fraction")
    p.add_argument("--b",type=Fraction,help="second offset in file (or --other)")
    p.add_argument("--other",help="optional second local file, requires --b")
    p.add_argument("--length",type=Fraction,required=True,help="window duration in seconds")
    p.add_argument("--stream",type=int,default=0,help="zero-based audio stream ordinal, applied to both files")
    a = p.parse_args()
    if a.a < 0 or (a.b is not None and a.b < 0) or a.length <= 0 or (a.other and a.b is None):
        p.error("offsets must be nonnegative, length positive; --other requires --b")
    try:
        out = {"basis":"Offsets count decoded samples from the selected audio stream start, not wall clock or video PTS. No level matching. Null dB = digital zero."}
        out["A"],x = inspect(a.file,a.stream,a.a,a.length)
        if a.b is not None:
            out["B"],y = inspect(a.other or a.file,a.stream,a.b,a.length)
            s,t = (out[k]["stream"] for k in "AB")
            if any(s.get(k)!=t.get(k) for k in ("sample_rate","channels","channel_layout")) or (
                    len(x)>1 and s.get("channel_layout") in (None,"unknown")):
                out["comparison_skipped"]="Different sample rates/channel layouts or unknown multichannel mapping."
            else:
                out["pearson_r_zero_lag_by_channel"] = [corr(i,j) for i,j in zip(x,y)]
                out["limits"]="Null for constant signals. Sensitive to alignment and mixtures. Does not establish asset identity, audibility, perceptual similarity or quality."
        print(json.dumps(out,ensure_ascii=False,indent=2,allow_nan=False))
    except (OSError,ValueError,KeyError,subprocess.TimeoutExpired) as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()
