# Platform Export Optimization Reference

## Target Platform Specifications

| Platform | Format | Resolution | FPS | Codec | CRF / Bitrate | Pixel Format |
|----------|--------|------------|-----|-------|---------------|--------------|
| YouTube 1080p | MP4 | 1920x1080 | 30/60 | H.264 | CRF 18 | yuv420p (bt709) |
| YouTube 4K | MP4 | 3840x2160 | 60 | H.264/VP9 | CRF 18 | yuv420p (bt709) |
| TikTok / Shorts / Reels | MP4 | 1080x1920 (9:16) | 30 | H.264 | CRF 23 | yuv420p |
| Instagram Feed | MP4 | 1080x1080 (1:1) | 30 | H.264 | CRF 23 | yuv420p |
| Web / HTML5 Video | MP4 | 1920x1080 | 30 | H.264 (baseline) | CRF 23 | yuv420p (+faststart) |

## Golden Flags for Web Delivery
1. Always add `-movflags +faststart` to relocate MOOV atom to the beginning for immediate streaming playback.
2. Always force `-pix_fmt yuv420p` for broad browser/device compatibility.
3. Keep audio at 48kHz stereo (`-ar 48000 -c:a aac -b:a 192k`).
