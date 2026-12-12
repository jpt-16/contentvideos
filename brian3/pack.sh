set -e
cd /home/user/contentvideos/brian3
N=/tmp/claude-0/s/005381133462/scratchpad/new3/barelypassingbrian_3videos
OUT=/home/user/contentvideos/2026-12-11_barelypassingbrian_3videos_keyframes.zip
W=/tmp/claude-0/s/005381133462/scratchpad/packdir; rm -rf $W; mkdir -p $W/pack/scripts; P=$W/pack
cp README.txt AGENT_INSTRUCTIONS.md voice_map.json $P/
cp $N/scripts/*.md $N/*.md $P/scripts/
cp -r keyframes captions $P/
mkdir -p $P/audio; cp -r audio/sfx $P/audio/
for v in v01 v02 v03; do mkdir -p $P/audio/$v; cp audio/$v/voice_$v.wav audio/$v/voice_$v.mp3 audio/$v/voice_timings.json audio/$v/sfx_cues.json audio/$v/sfx_track_$v.wav $P/audio/$v/; cp -r audio/$v/voice $P/audio/$v/; done
mkdir -p $P/src; cp -r src/*.py src/shared src/tex $P/src/; rm -rf $P/src/shared/__pycache__ $P/src/__pycache__
rm -f $OUT; (cd $W && zip -qr $OUT pack); unzip -tq $OUT | tail -1; ls -la $OUT
