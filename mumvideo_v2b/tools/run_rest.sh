#!/bin/bash
cd /home/user/contentvideos/mumvideo_v2b
for n in shot_03_aisle6-box shot_04_leo-opens-carnile shot_05_leo-answers shot_06_midnight-check shot_07_twist; do
  [ -f build/$n/.done ] && continue
  python3 src/$n.py -- --out build/$n/ --scale 50 --samples 8 > build/logs/$n.log 2>&1 && touch build/$n/.done
done
tools/encode_shots.sh > build/logs/encode.log 2>&1
cd /home/user/contentvideos && rm -f mama_shots.zip && cd mumvideo_v2b && zip -qr ../mama_shots.zip shots src/shot_0*.py && echo zipped >> build/logs/encode.log
