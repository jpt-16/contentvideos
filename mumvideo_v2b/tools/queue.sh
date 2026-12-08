#!/bin/bash
# sequential background renders: waits for earlier ones
cd /home/user/contentvideos/mumvideo_v2b
while pgrep -f "src/shot_01_hook.py" >/dev/null; do sleep 5; done
for s in "$@"; do
  n=$(basename $s .py)
  [ -f build/$n/.done ] && continue
  python3 $s -- --out build/$n/ --scale 50 --samples 8 > build/logs/$n.log 2>&1 && touch build/$n/.done
done
