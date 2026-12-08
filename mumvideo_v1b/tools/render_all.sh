#!/bin/bash
cd /home/user/contentvideos/mumvideo_v1b
declare -A FR=([shot_01_hook]=90 [shot_02_cutout]=150 [shot_03_aisle6-box]=180 [shot_04_leo-opens-carnile]=180 [shot_05_leo-answers]=150 [shot_06_midnight-check]=180 [shot_07_twist]=120)
for s in "$@"; do node tools/render.js $s ${FR[$s]} > build/log_$s.txt 2>&1 & done; wait
