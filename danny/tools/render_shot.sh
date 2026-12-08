#!/bin/bash
# usage: tools/render_shot.sh shot_01_hook  (renders PNG frames with Blender-as-python, then encodes the silent clip)
set -e
cd "$(dirname "$0")/.."
PY=${BLENDER_PY:-/tmp/claude-0/s/615279808969/scratchpad/venv/bin/python}
S=$1; N=${S:0:7}
$PY src/$S.py --out build/$N/ --scale ${SCALE:-50} --samples ${SAMPLES:-8}
ffmpeg -v error -y -framerate 30 -i build/$N/frame_%04d.png -vf "scale=1080:1920:flags=lanczos" -an -c:v libx264 -preset veryfast -crf ${CRF:-18} -pix_fmt yuv420p out/$S.mp4
echo ENCODED $S
