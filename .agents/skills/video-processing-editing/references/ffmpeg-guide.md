# FFmpeg Quick Reference Guide

## Basic Video Manipulation

### Fast Probe
```bash
ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate,duration,pix_fmt -of json input.mp4
```

### Frame-accurate Trimming
```bash
ffmpeg -ss 00:01:20.000 -i input.mp4 -ss 00:00:03.456 -to 00:01:25.678 \
  -c:v libx264 -crf 18 -preset medium -c:a aac -b:a 192k output.mp4
```

### Lossless Stream Copy (Keyframe Seek)
```bash
ffmpeg -ss 00:01:22.000 -to 00:02:46.000 -i input.mp4 -c copy output.mp4
```

### Concatenation without Re-encoding (Same Codec/Resolution/Framerate)
```bash
ffmpeg -f concat -safe 0 -i list.txt -c copy output.mp4
```
Where `list.txt` contains:
```
file 'clip1.mp4'
file 'clip2.mp4'
```

### Video + Audio Replacement with Auto-Cut
```bash
ffmpeg -i video.mp4 -i audio.mp3 -map 0:v -map 1:a -c:v copy -c:a aac -shortest output.mp4
```

### Burn Subtitles (SRT/ASS)
```bash
ffmpeg -i input.mp4 -vf "subtitles=subtitles.srt" -c:v libx264 -crf 18 -preset medium -c:a copy output.mp4
```

### Hardware Acceleration on Apple Silicon (macOS)
```bash
# Uses VideoToolbox H.264 hardware encoder:
ffmpeg -i input.mp4 -c:v h264_videotoolbox -b:v 6000k -c:a aac output.mp4
```
