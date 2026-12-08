#!/bin/bash
# sheet.sh out.png file1 file2 ... -> side-by-side small montage
out=$1; shift
ffmpeg -y -loglevel error $(for f in "$@"; do echo -i $f; done) -filter_complex "$(i=0; for f in "$@"; do echo -n "[$i:v]scale=360:-1[s$i];"; i=$((i+1)); done)$(i=0; for f in "$@"; do echo -n "[s$i]"; i=$((i+1)); done)hstack=inputs=$#" $out
