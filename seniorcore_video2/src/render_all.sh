#!/bin/bash
# [AI-assisted] Re-render all 13 clean stills. Usage: PY=python3 bash src/render_all.sh   (PY may also be "blender -b -P" style: see README)
cd "$(dirname "$0")/.."; PY=${PY:-python3}
python3 src/make_textures.py
for f in src/shot_*.py; do $PY $f --out out/clean/ || exit 1; done
