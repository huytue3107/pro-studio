#!/usr/bin/env python3
"""
batch_processor.py - Parallel batch processing for video files using FFmpeg and Python concurrent.futures
"""

import argparse
import concurrent.futures
import os
import subprocess
import sys
from pathlib import Path

def process_file(task):
    cmd, in_file, out_file = task
    print(f"[START] Processing {in_file} -> {out_file}")
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        print(f"[FAIL] {in_file}: {res.stderr}", file=sys.stderr)
        return False
    print(f"[DONE] Finished {out_file}")
    return True

def batch_convert(input_dir, output_dir, preset="web", workers=4, ext=".mp4"):
    in_path = Path(input_dir)
    out_path = Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    files = [f for f in in_path.glob(f"*{ext}") if f.is_file()]
    if not files:
        print(f"No files matching *{ext} in {input_dir}")
        return

    tasks = []
    for f in files:
        dest = out_path / f.name
        cmd = [
            "ffmpeg", "-y", "-i", str(f),
            "-c:v", "libx264", "-crf", "20", "-preset", "medium",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart",
            "-c:a", "aac", "-b:a", "192k",
            str(dest)
        ]
        tasks.append((cmd, str(f), str(dest)))

    print(f"Submitting {len(tasks)} tasks using {workers} workers...")
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(process_file, tasks))

    success = sum(1 for r in results if r)
    print(f"Batch processing completed: {success}/{len(tasks)} succeeded.")

def main():
    parser = argparse.ArgumentParser(description="Batch video processing with FFmpeg")
    parser.add_argument("input_dir", help="Directory containing source videos")
    parser.add_argument("output_dir", help="Directory to save output videos")
    parser.add_argument("--workers", type=int, default=4, help="Number of concurrent workers")
    parser.add_argument("--ext", default=".mp4", help="Video extension to look for")

    args = parser.parse_args()
    batch_convert(args.input_dir, args.output_dir, workers=args.workers, ext=args.ext)

if __name__ == "__main__":
    main()
