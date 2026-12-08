#!/bin/bash
# concat shots -> caption overlay -> mux audio. Usage: tools/build_final.sh <final_name>
cd "$(dirname "$0")/.."
N=${1:-2026-12-08_mumalwaysfindsout_mum-cant-be-honest_FINAL}
: > build/list.txt
for s in shot_01_bad-grade shot_02_the-talk shot_03_punishments shot_04_leo-opens-carnile shot_05_leo-answers shot_06_midnight-check shot_07_twist; do echo "file '$PWD/shots/$s.mp4'" >> build/list.txt; done
ffmpeg -y -loglevel error -f concat -safe 0 -i build/list.txt -c copy build/picture.mp4
AF="volume=-0.8dB,afade=t=out:st=34.55:d=0.15,volume=enable='gte(t,34.7)':volume=0"
ffmpeg -y -loglevel error -i build/picture.mp4 -framerate 30 -i build/caps/cap_%04d.png -i audio/mixed_master.wav -filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset veryfast -crf 18 -af "$AF" -c:a aac -b:a 192k -ar 48000 -ac 2 -t 35 -movflags +faststart final/$N.mp4
ffmpeg -y -loglevel error -i build/picture.mp4 -i audio/mixed_master.wav -map 0:v -map 1:a -c:v copy -af "$AF" -c:a aac -b:a 192k -ar 48000 -ac 2 -t 35 -movflags +faststart final/final_captionless_audio.mp4
ffprobe -v error -show_entries format=duration,size -of compact final/$N.mp4
