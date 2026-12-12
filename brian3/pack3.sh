set -e
cd /home/user/contentvideos/brian3
N=/tmp/claude-0/s/005381133462/scratchpad/new3/barelypassingbrian_3videos
SP=/tmp/claude-0/s/005381133462/scratchpad
names=(x bathroom robot flight)
for i in 1 2 3; do
 v=v0$i; W=$SP/pk$i; rm -rf $W; P=$W/barelypassingbrian_video${i}_${names[$i]}; mkdir -p $P/scripts $P/audio/sfx $P/src
 cp README.txt AGENT_INSTRUCTIONS.md voice_map.json $P/
 cp $N/scripts/SCRIPT_0${i}_*.md $N/*.md $P/scripts/
 cp -r keyframes/$v $P/keyframes_$v 2>/dev/null; mkdir -p $P/keyframes; mv $P/keyframes_$v $P/keyframes/$v
 mkdir -p $P/captions; cp -r captions/$v $P/captions/
 cp audio/$v/voice_$v.wav audio/$v/voice_$v.mp3 audio/$v/voice_timings.json audio/$v/sfx_cues.json audio/$v/sfx_track_$v.wav $P/audio/; cp -r audio/$v/voice $P/audio/voice_raw
 for f in $(grep -o 'audio/sfx/[a-z_]*\.mp3' audio/$v/sfx_cues.json | sort -u); do cp $f $P/audio/sfx/; done
 cp -r src/*.py src/shared src/tex $P/src/; rm -rf $P/src/shared/__pycache__ $P/src/__pycache__
 # paths in docs: this pack holds ONE video
 sed -i "s#audio/vNN/#audio/#g; s#keyframes/vNN/#keyframes/$v/#g; s#captions/vNN/#captions/$v/#g; s#vNN#$v#g" $P/AGENT_INSTRUCTIONS.md
 sed -i "1a NOTE: this pack contains ONLY video $i of 3 ($v). Ignore mentions of the other videos." $P/AGENT_INSTRUCTIONS.md
 sed -i "1a NOTE: this pack contains ONLY video $i of 3 ($v); audio/ and keyframes/ paths are flattened to this video." $P/README.txt
 O=/home/user/contentvideos/2026-12-11_barelypassingbrian_video${i}_${names[$i]}_keyframes.zip; rm -f $O; (cd $W && zip -qr $O .); unzip -tq $O | tail -1; ls -la $O
done
