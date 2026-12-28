#!/usr/bin/env python3
"""Read-only, local media QC; findings are candidates, never a creative pass."""
import argparse
import json
import re
import shutil
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("file", type=Path)
args = parser.parse_args()
path = args.file.expanduser().resolve()
report = {"file": str(path), "status": "unverified", "notes": [
    "Thresholds are candidate flags, not faults. Inspect playback and audition separately.",
    "First video/audio stream only; no creative quality or sync claim."
]}
def finish(code=0):
    print(json.dumps(report, indent=2))
    raise SystemExit(code)
if not path.is_file():
    report["error"] = "Existing local input file required."
    finish(2)
if not all(shutil.which(x) for x in ("ffmpeg", "ffprobe")):
    report["error"] = "FFmpeg and ffprobe required; no tools installed."
    finish(2)

probe = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                        "-of", "json", str(path)], capture_output=True, text=True)
if probe.returncode:
    report["error"] = probe.stderr.strip()[-2000:]
    finish(2)
try:
    info = json.loads(probe.stdout)
except json.JSONDecodeError:
    report["error"] = "Invalid ffprobe response."
    finish(2)
streams = info.get("streams", [])
report["format"] = {k: info.get("format", {}).get(k) for k in
                    ("format_name", "duration", "size", "bit_rate")}
keys = ("index", "codec_type", "codec_name", "width", "height", "pix_fmt",
        "avg_frame_rate", "duration", "color_space", "color_transfer",
        "color_primaries", "sample_rate", "channels", "channel_layout")
report["streams"] = [{k: s[k] for k in keys if k in s} for s in streams]
video = any(s.get("codec_type") == "video" for s in streams)
audio = any(s.get("codec_type") == "audio" for s in streams)
if not video and not audio:
    report["error"] = "No video or audio stream."
    finish(2)
# A single decode to null, with video and audio filters on independent streams.
cmd = ["ffmpeg", "-hide_banner", "-nostdin", "-nostats", "-v", "info", "-xerror", "-i", str(path)]
if video:
    cmd += ["-map", "0:v:0", "-vf", "blackdetect=d=0.25:pix_th=0.10:pic_th=0.98,freezedetect=n=-60dB:d=1.0"]
if audio:
    cmd += ["-map", "0:a:0", "-af", "silencedetect=n=-50dB:d=0.5,ebur128=peak=true:framelog=verbose"]
cmd += ["-f", "null", "-"]
run = subprocess.run(cmd, capture_output=True, text=True)
log = run.stderr
report["decode_ok"] = run.returncode == 0
number = r"([-+]?\d+(?:\.\d+)?)"
def events(name):
    return [float(x) for x in re.findall(r"\b" + name + r":\s*" + number, log)]
report["candidates"] = {}
if video:
    report["candidates"]["black_start_s"] = events("black_start")
    report["candidates"]["black_end_s"] = events("black_end")
    report["candidates"]["freeze_start_s"] = events("freeze_start")
    report["candidates"]["freeze_end_s"] = events("freeze_end")
if audio:
    report["candidates"]["silence_start_s"] = events("silence_start")
    report["candidates"]["silence_end_s"] = events("silence_end")
    summary = log.rsplit("Summary:", 1)[-1] if "Summary:" in log else ""
    integrated = re.search(r"\bI:\s*([-+]?\d+(?:\.\d+)?)\s*LUFS", summary)
    peak = re.search(r"\bPeak:\s*([-+]?\d+(?:\.\d+)?|-inf)\s*dBFS", summary)
    report["meter"] = {"integrated_lufs": float(integrated[1]) if integrated else None,
                       "true_peak_dbtp": (float(peak[1]) if peak and peak[1] != "-inf" else None),
                       "true_peak_note": "digital silence" if peak and peak[1] == "-inf" else
                       ("measured with ebur128 peak=true" if peak else "unverified")}
    report["meter"]["above_provisional_minus_1_dbtp"] = (
        float(peak[1]) > -1 if peak and peak[1] != "-inf" else None)
if run.returncode:
    report["error"] = log[-2400:]
    report["status"] = "decode_or_filter_failed"
    finish(2)
report["status"] = "scan_complete_review_required"
finish()
