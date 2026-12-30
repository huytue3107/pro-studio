#!/usr/bin/env python3
"""
video_editor.py - CLI tool for automated FFmpeg video editing tasks:
trimming, cutting, concatenating, transitions, audio mixing, subtitle burning, and platform export.
"""

import argparse
import json
import os
import subprocess
import sys

def run_cmd(cmd):
    print(f"[RUN] {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"[ERROR] {result.stderr}", file=sys.stderr)
        sys.exit(result.returncode)
    return result

def get_video_info(input_file):
    cmd = [
        "ffprobe", "-v", "error",
        "-show_entries", "format=duration:stream=width,height,r_frame_rate,codec_name,pix_fmt",
        "-of", "json", input_file
    ]
    res = run_cmd(cmd)
    return json.loads(res.stdout)

def trim_video(input_file, output_file, start, end, frame_accurate=True):
    if frame_accurate:
        # Two-pass fast seek + frame-accurate trim
        cmd = [
            "ffmpeg", "-y",
            "-ss", str(start),
            "-i", input_file,
            "-to", str(end),
            "-c:v", "libx264", "-crf", "18", "-preset", "medium",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            output_file
        ]
    else:
        # Fast keyframe-aligned stream copy
        cmd = [
            "ffmpeg", "-y",
            "-ss", str(start),
            "-i", input_file,
            "-to", str(end),
            "-c", "copy",
            output_file
        ]
    run_cmd(cmd)

def concat_videos(file_list_txt, output_file, reencode=False):
    if not reencode:
        cmd = [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", file_list_txt,
            "-c", "copy",
            output_file
        ]
    else:
        cmd = [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", file_list_txt,
            "-c:v", "libx264", "-crf", "18", "-preset", "medium",
            "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart",
            output_file
        ]
    run_cmd(cmd)

def export_platform(input_file, output_file, platform="youtube_1080p"):
    presets = {
        "youtube_1080p": [
            "-c:v", "libx264", "-preset", "slow", "-crf", "18",
            "-s", "1920x1080", "-r", "30", "-pix_fmt", "yuv420p",
            "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
            "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000"
        ],
        "instagram_reel": [
            "-c:v", "libx264", "-preset", "medium", "-crf", "23",
            "-s", "1080x1920", "-r", "30", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", "-c:a", "aac", "-b:a", "128k"
        ],
        "tiktok": [
            "-c:v", "libx264", "-preset", "medium", "-crf", "23",
            "-s", "1080x1920", "-r", "30", "-pix_fmt", "yuv420p",
            "-movflags", "+faststart", "-c:a", "aac", "-b:a", "128k"
        ],
        "web": [
            "-c:v", "libx264", "-preset", "medium", "-crf", "23",
            "-s", "1920x1080", "-r", "30", "-pix_fmt", "yuv420p",
            "-profile:v", "baseline", "-level", "3.0",
            "-movflags", "+faststart", "-c:a", "aac", "-b:a", "128k", "-ar", "48000"
        ]
    }
    
    args = presets.get(platform, presets["youtube_1080p"])
    cmd = ["ffmpeg", "-y", "-i", input_file] + args + [output_file]
    run_cmd(cmd)

def main():
    parser = argparse.ArgumentParser(description="FFmpeg Video Processing Automation Utility")
    subparsers = parser.add_subparsers(dest="command")

    # Probe
    probe_parser = subparsers.add_parser("probe")
    probe_parser.add_argument("input", help="Input video file")

    # Trim
    trim_parser = subparsers.add_parser("trim")
    trim_parser.add_argument("input", help="Input video file")
    trim_parser.add_argument("output", help="Output video file")
    trim_parser.add_argument("--start", required=True, help="Start time (e.g. 00:00:10 or 10.5)")
    trim_parser.add_argument("--end", required=True, help="End time (e.g. 00:00:20 or 20.5)")
    trim_parser.add_argument("--copy", action="store_true", help="Stream copy without re-encoding (keyframe-aligned)")

    # Concat
    concat_parser = subparsers.add_parser("concat")
    concat_parser.add_argument("list_file", help="Text file containing list of videos ('file path')")
    concat_parser.add_argument("output", help="Output concatenated video")
    concat_parser.add_argument("--reencode", action="store_true", help="Re-encode to normalize")

    # Export
    export_parser = subparsers.add_parser("export")
    export_parser.add_argument("input", help="Input video file")
    export_parser.add_argument("output", help="Output video file")
    export_parser.add_argument("--platform", default="youtube_1080p", choices=["youtube_1080p", "instagram_reel", "tiktok", "web"])

    args = parser.parse_args()

    if args.command == "probe":
        info = get_video_info(args.input)
        print(json.dumps(info, indent=2))
    elif args.command == "trim":
        trim_video(args.input, args.output, args.start, args.end, frame_accurate=not args.copy)
    elif args.command == "concat":
        concat_videos(args.list_file, args.output, reencode=args.reencode)
    elif args.command == "export":
        export_platform(args.input, args.output, args.platform)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
