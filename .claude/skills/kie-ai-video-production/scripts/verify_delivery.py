#!/usr/bin/env python3
"""Read-only technical checks for a KIE video task and local media."""

import argparse
from fractions import Fraction
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys


def number(value):
    try:
        result = float(value)
        return result if math.isfinite(result) else None
    except (ValueError, TypeError):
        return None


def verify(brief, task, probe):
    required = ("model", "task_id", "duration_seconds", "width", "height")
    if any(key not in brief for key in required):
        raise ValueError("Brief requires model, task_id, duration_seconds, width and height")
    duration = number(brief["duration_seconds"])
    width, height = number(brief["width"]), number(brief["height"])
    if (not isinstance(brief["model"], str) or not brief["model"]
            or not isinstance(brief["task_id"], str) or not brief["task_id"]
            or duration is None or duration <= 0
            or width is None or height is None or min(width, height) <= 0
            or not width.is_integer() or not height.is_integer()):
        raise ValueError("Brief identifiers and positive numeric media dimensions must be valid")
    checks = []

    def check(name, passed, expected=None, actual=None):
        checks.append({"name": name, "passed": bool(passed),
                       "expected": expected, "actual": actual})

    data = task.get("data") if isinstance(task.get("data"), dict) else {}
    check("api_code", task.get("code") == 200, 200, task.get("code"))
    check("task_id", data.get("taskId") == brief["task_id"], brief["task_id"], data.get("taskId"))
    check("model", data.get("model") == brief["model"], brief["model"], data.get("model"))
    check("state", data.get("state") == "success", "success", data.get("state"))
    response = data.get("response")
    if not isinstance(response, dict):
        try:
            response = json.loads(data.get("resultJson") or "{}")
        except (TypeError, ValueError):
            response = {}
    urls = response.get("resultUrls") if isinstance(response, dict) else None
    valid_urls = isinstance(urls, list) and any(isinstance(url, str) and url for url in urls)
    check("result_urls_present", valid_urls, "Nonempty resultUrls", urls)

    streams = probe.get("streams") if isinstance(probe.get("streams"), list) else []
    videos = [s for s in streams if isinstance(s, dict) and s.get("codec_type") == "video"
              and not s.get("disposition", {}).get("attached_pic")]
    video = videos[0] if videos else {}
    media_format = probe.get("format") if isinstance(probe.get("format"), dict) else {}
    containers = set((media_format.get("format_name") or "").split(","))
    accepted = {"mov", "mp4", "matroska", "webm", "avi", "mpegts", "mpeg", "mxf", "ogg"}
    check("video_container", bool(containers & accepted), "Video container", sorted(containers))
    check("video_stream", bool(videos), "Video stream", len(videos))
    check("width", video.get("width") == width, int(width), video.get("width"))
    check("height", video.get("height") == height, int(height), video.get("height"))

    try:
        fps = float(Fraction(video.get("avg_frame_rate") or "0/1"))
        fps = fps if math.isfinite(fps) and fps > 0 else None
    except (ValueError, ZeroDivisionError, TypeError):
        fps = None
    tolerance = number(brief.get("duration_tolerance_seconds"))
    if tolerance is None:
        tolerance = 1 / fps if fps else 0.05
    if tolerance < 0:
        raise ValueError("Duration tolerance cannot be negative")
    actual_duration = number(video.get("duration"))
    if actual_duration is None:
        actual_duration = number(media_format.get("duration"))
    check("duration", actual_duration is not None and abs(actual_duration - duration) <= tolerance + 1e-6,
          {"seconds": duration, "tolerance_seconds": tolerance}, actual_duration)
    return {"passed": all(c["passed"] for c in checks), "checks": checks,
            "credits_consumed": number(data.get("creditsConsumed")),
            "fps": fps, "result_urls": urls if valid_urls else [],
            "scope": "Technical metadata only; identity, source mapping, motion, audio and approval require separate QA"}


def read_json(path):
    value = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(value, dict):
        raise ValueError(f"Expected JSON object: {path}")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--brief", required=True, type=Path, help="Approved output contract JSON")
    parser.add_argument("--task", required=True, type=Path, help="Saved KIE recordInfo response JSON")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--video", type=Path, help="Local video; uses ffprobe and computes SHA-256")
    source.add_argument("--probe", type=Path, help="Saved ffprobe JSON; does not verify local bytes")
    args = parser.parse_args()
    try:
        if args.video:
            if not args.video.is_file() or args.video.stat().st_size == 0:
                raise ValueError("Video must be an existing nonempty local file")
            result = subprocess.run(["ffprobe", "-v", "error", "-show_format", "-show_streams",
                                     "-of", "json", str(args.video.resolve())],
                                    capture_output=True, text=True, check=True, timeout=60)
            probe = json.loads(result.stdout)
        else:
            probe = read_json(args.probe)
        report = verify(read_json(args.brief), read_json(args.task), probe)
        if args.video:
            digest = hashlib.sha256()
            with args.video.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                    digest.update(chunk)
            report["file"] = str(args.video.resolve())
            report["sha256"] = digest.hexdigest()
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0 if report["passed"] else 1
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps({"error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
