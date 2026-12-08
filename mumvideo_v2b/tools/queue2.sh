#!/bin/bash
cd /home/user/contentvideos/mumvideo_v2b
exec 9>/tmp/render.lock; flock 9
while pgrep -f "python3 src/shot_" >/dev/null; do sleep 5; done
for s in "$@"; do
  n=$(basename $s .py)
  [ -f build/$n/.done ] && continue
  python3 $s -- --out build/$n/ --scale 50 --samples 8 > build/logs/$n.log 2>&1 && touch build/$n/.done
done
