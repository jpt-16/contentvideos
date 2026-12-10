#!/bin/sh
# Re-render all 30 keyframe stills (1080x1920). Needs Blender 4.x+ (or `pip install bpy`).
# ~50 s per frame on CPU. Usage: sh render_all.sh [outdir] [scale]
OUT=${1:-keyframes}; SCALE=${2:-1.0}
blender -b -P src/kf.py -- all "$OUT" "$SCALE"
