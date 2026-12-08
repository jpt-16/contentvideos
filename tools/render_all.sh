#!/bin/bash
# Renders every shot (4 in parallel). usage: tools/render_all.sh [crf]
cd /home/user/contentvideos; CRF=${1:-18}
S=(shot_01_hook shot_02_setup shot_03_dylan-spirals shot_04_jason-meets-carnile shot_05_jason-answers shot_06_dylan-3am shot_07_counselor-desk shot_08_twist)
printf '%s\n' "${S[@]}" | xargs -P 4 -I{} node tools/render.js {} --crf $CRF
