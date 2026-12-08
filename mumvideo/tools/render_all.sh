#!/bin/bash
cd /home/user/contentvideos/mumvideo
declare -A FR=([shot_01_hook]=90 [shot_02_hiding]=150 [shot_03_mum-finds-out]=180 [shot_04_leo-opens-carnile]=150 [shot_05_leo-answers]=150 [shot_06_midnight-check]=180 [shot_07_twist]=150)
for s in "$@"; do node tools/render.js $s ${FR[$s]} > build/log_$s.txt 2>&1 & done; wait
