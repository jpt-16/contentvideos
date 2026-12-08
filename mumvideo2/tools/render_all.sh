#!/bin/bash
cd /home/user/contentvideos/mumvideo2
declare -A FR=([shot_01_bad-grade]=90 [shot_02_the-talk]=150 [shot_03_punishments]=180 [shot_04_leo-opens-carnile]=150 [shot_05_leo-answers]=150 [shot_06_midnight-check]=180 [shot_07_twist]=150)
for s in "$@"; do node tools/render.js $s ${FR[$s]} > build/log_$s.txt 2>&1 & done; wait
