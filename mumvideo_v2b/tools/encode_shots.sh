#!/bin/bash
# PNG sequences (540x960 Cycles renders) -> 1080x1920 silent clips. Shot 7: frames 109-120 are a freeze of frame 108.
cd "$(dirname "$0")/.."; mkdir -p shots
for i in $(seq 109 120); do cp build/shot_07_twist/frame_0108.png build/shot_07_twist/frame_$(printf %04d $i).png; done
for s in shot_01_hook shot_02_cutout shot_03_aisle6-box shot_04_leo-opens-carnile shot_05_leo-answers shot_06_midnight-check shot_07_twist; do
 ffmpeg -y -loglevel error -framerate 30 -i build/$s/frame_%04d.png -vf "scale=1080:1920:flags=lanczos" -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 shots/$s.mp4
 echo $s $(ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames,width,height,r_frame_rate -of csv=p=0 shots/$s.mp4)
done
