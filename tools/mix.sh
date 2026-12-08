#!/bin/bash
# Builds the finished video: silent shots + ElevenLabs voices + synthesized SFX/music + captions.
set -e
cd "$(dirname "$0")/.."
A=audio; M=build/mix; mkdir -p $M
FONT=/usr/share/fonts/opentype/inter/Inter-Black.otf
[ -f $FONT ] || FONT=$(ls /usr/share/fonts/opentype/inter/Inter-Bold.otf)
EXT=6.5   # extra hold on the last frame of shot 8 so the dialogue fits
TOTAL=46.5
# ---- voice prep: trim silences, light speed-up where a slot is tight
trim(){ ffmpeg -y -v error -i "$1" -af "silenceremove=start_periods=1:start_threshold=-45dB:stop_periods=-1:stop_duration=0.35:stop_threshold=-45dB:stop_silence=0.15,atempo=$3" "$2"; }
trim $A/vo1.mp3 $M/v1.wav 1.15; trim $A/vo2.mp3 $M/v2.wav 1.15
for i in 3 4 5 6 7; do trim $A/vo$i.mp3 $M/v$i.wav 1.0; done
trim $A/vo8_counselor.mp3 $M/v8a.wav 1.15; trim $A/vo8_dylan.mp3 $M/v8b.wav 1.0; trim $A/vo8_jason.mp3 $M/v8c.wav 1.0
# ---- synthesized SFX (no external assets)
ffmpeg -y -v error -f lavfi -i "sine=f=60:d=0.6" -af "afade=t=out:st=0:d=0.6,volume=2" $M/boom.wav
ffmpeg -y -v error -f lavfi -i "anoisesrc=d=0.08:c=white:a=0.8" -af "highpass=f=1800,afade=t=out:st=0:d=0.08" $M/crack.wav
ffmpeg -y -v error -f lavfi -i "sine=f=880:d=0.12" -af "afade=t=out:st=0:d=0.12" $M/pop.wav
ffmpeg -y -v error -f lavfi -i "sine=f=1200:d=0.05" -af "afade=t=out:st=0:d=0.05" $M/tick.wav
ffmpeg -y -v error -f lavfi -i "anoisesrc=d=0.5:c=pink:a=0.9" -af "lowpass=f=300,afade=t=out:st=0:d=0.5,volume=2.5" $M/thud.wav
ffmpeg -y -v error -f lavfi -i "anoisesrc=d=0.4:c=white:a=0.7" -af "afade=t=out:st=0:d=0.4,volume=1.2" $M/slam.wav
ffmpeg -y -v error -f lavfi -i "sine=f=55:d=$TOTAL" -f lavfi -i "sine=f=82.5:d=$TOTAL" -filter_complex "[0][1]amix=inputs=2,tremolo=f=0.25:d=0.5,volume=0.06,afade=t=in:d=2,afade=t=out:st=$(echo "$TOTAL-3"|bc):d=3" $M/music.wav
# ---- timeline: file:start_seconds:volume
ev=( "$M/v1.wav:0.1:1" "$M/v2.wav:3.7:1" "$M/v3.wav:8.2:1" "$M/v4.wav:14.3:1" "$M/v5.wav:19.3:1" "$M/v6.wav:24.6:1" "$M/v7.wav:30.3:1"
     "$M/v8a.wav:35.2:1" "$M/v8b.wav:41.8:1" "$M/v8c.wav:43.6:1"
     "$M/boom.wav:0.0:0.8" "$M/crack.wav:5.05:0.9" "$M/pop.wav:16.0:0.4" "$M/pop.wav:21.2:0.4" "$M/thud.wav:30.3:0.9" "$M/slam.wav:27.3:0.7" "$M/boom.wav:27.3:0.9" "$M/music.wav:0:1" )
for s in 25.0 25.4 25.8 26.2 26.6 27.0; do ev+=("$M/tick.wav:$s:0.5"); done
args=(); fc=""; n=0
for e in "${ev[@]}"; do IFS=: read f st vol <<<"$e"; args+=(-i "$f"); ms=$(echo "$st*1000/1"|bc); fc+="[$((n+1)):a]adelay=${ms}|${ms},volume=$vol[a$n];"; n=$((n+1)); done
mix=""; for ((i=0;i<n;i++)); do mix+="[a$i]"; done
fc+="${mix}amix=inputs=$n:normalize=0,alimiter=limit=0.95,atrim=0:$TOTAL[aout]"
# ---- captions
cap(){ printf '%b' "$2" > $M/cap_$1.txt; }
cap 1 "2 WEEKS LEFT"; cap 2 "DYLAN: PANIC / JASON: ???"; cap 3 "SOCCER TAUGHT ME RESILIENCE"; cap 4 "CARNILE:\nWhat's a story you keep telling your friends?"
cap 5 "CARNILE:\nWhat did that moment change for you?"; cap 6 "3:00 AM"; cap 7 "ESSAY #6: SOCCER"
cap 8 "Dylan, this is the sixth\nsoccer-resilience essay today..."; cap 9 "Jason, this sounds exactly like you."; cap 10 "What did you use?"; cap 11 "It just asked me questions."
dt(){ echo -n "drawtext=fontfile=$FONT:textfile=$M/cap_$1.txt:fontsize=${4:-58}:fontcolor=${5:-white}:borderw=6:bordercolor=black:x=(w-text_w)/2:y=1330:enable='between(t,$2,$3)',"; }
vf="$(dt 1 0 3 90 '#ff3b30')$(dt 2 3 8 56)$(dt 3 8 14 52)$(dt 4 14 19 46)$(dt 5 19 24 46)$(dt 6 24 30 90 '#ffffff')$(dt 7 30 35 70)$(dt 8 35.2 40.8 48)$(dt 9 40.8 41.8 40)$(dt 10 41.8 43.5 56)$(dt 11 43.6 46.5 56)"
vf="${vf%,}"
# ---- video: concat shots, hold shot 8
ls out/shot_0*.mp4 | sed "s|^|file '$PWD/|;s|$|'|" > $M/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $M/list.txt -vf "tpad=stop_mode=clone:stop_duration=$EXT,$vf" -an -c:v libx264 -crf 18 -pix_fmt yuv420p -r 30 $M/video.mp4
ffmpeg -y -v error -i $M/video.mp4 "${args[@]}" -filter_complex "$fc" -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k -shortest out/groupprojecthell_with-vs-without-carnile_FINAL.mp4
ffprobe -v error -show_entries format=duration:stream=codec_name,width,height -of default=nw=1 out/groupprojecthell_with-vs-without-carnile_FINAL.mp4
