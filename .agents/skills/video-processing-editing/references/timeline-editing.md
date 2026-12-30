# Timeline Editing & Filter Graphs

## Complex Filter Graph Recipes

### Crossfade Transition Between Two Videos
```bash
ffmpeg -i clip1.mp4 -i clip2.mp4 -filter_complex \
  "[0:v][1:v]xfade=transition=fade:duration=1:offset=4[v]; \
   [0:a][1:a]acrossfade=d=1[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -crf 18 output.mp4
```

### Picture-in-Picture (PiP) Overlay
```bash
ffmpeg -i main.mp4 -i pip.mp4 -filter_complex \
  "[1:v]scale=480:-1[pip]; \
   [0:v][pip]overlay=W-w-20:H-h-20[out]" \
  -map "[out]" -map 0:a -c:v libx264 -crf 18 output.mp4
```

### Multi-track Audio Mixing (Dialogue + Ducked Music + SFX)
```bash
ffmpeg -i video.mp4 -i dialogue.wav -i bgm.mp3 \
  -filter_complex "
    [2:a]volume=0.25[bgm_low];
    [1:a][bgm_low]amix=inputs=2:duration=first[aout]
  " \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k output.mp4
```
