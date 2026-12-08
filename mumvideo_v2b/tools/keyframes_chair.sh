#!/bin/bash
cd /home/user/contentvideos/mumvideo_v2b
r(){ n=$1; shift; python3 src/$n.py -- --out build/kf2/$n/ --scale 50 --samples 8 --only $1 > build/logs/kf2_$n.log 2>&1; }
r shot_01_hook 10,40,70,85
r shot_02_cutout 10,50,120,145
r shot_04_leo-opens-carnile 10,40,70,100,130,175
r shot_05_leo-answers 12,40,66,85,125,145
r shot_06_midnight-check 14,35,60,90,125,160
r shot_07_twist 5,20,40,70,85,105
echo done > build/kf2/.done
