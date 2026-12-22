#!/bin/bash
cd "$(dirname "$0")"
N=$(python3 -c "import json;print(int(json.load(open('timeline.json'))['total']*30))"); H=$((N/2))
python3 render.py render 0 $H > r1.log 2>&1 & python3 render.py render $H $N > r2.log 2>&1 & wait
printf "file 'part_00000.mp4'\nfile 'part_%05d.mp4'\n" $H > list.txt
ffmpeg -loglevel error -y -f concat -safe 0 -i list.txt -c copy video.mp4
python3 audio.py
ffmpeg -loglevel error -y -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart ../../human-firewall-ep01-the-2am-call.mp4
echo BUILD_DONE > build.done
