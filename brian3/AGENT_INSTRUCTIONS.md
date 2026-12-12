# Instructions for the rendering agent (paste this whole file to your AI agent)

[AI-assisted] Goal: turn this keyframe pack into THREE finished vertical videos for **@barelypassingbrian**:
V01 "The Locked Stall", V02 "The Robot Substitute", V03 "The Group Project Flight".
Each: 1080x1920, 30 fps, **45.0 s**, MP4 (H.264 + AAC). Nothing in this pack is a finished video - you animate and render.

## What you have (per video, NN = 01/02/03)
- `keyframes/vNN/vN_SSx.png` - 3D stills, SS = shot number (01-10), x = sub-cut letter (a, b). `vN_tag.png` = end card "BARELY PASSING" (last frame of shot 10).
- `captions/vNN/shot_list.csv` - **master timeline**: shot, start_s, end_s, duration, frames@30fps, the narration line, its keyframes, its SFX.
- `audio/vNN/voice_vNN.wav` - narration, exactly 45.0 s, first word at 0.000 s. `voice_timings.json`: line times exact, word times estimated.
- `audio/vNN/sfx_cues.json` + `audio/sfx/*.mp3` - sound effects with the on-screen comic word and a suggested time. `sfx_trackNN` is a rough premix of them.
- `captions/vNN/captions.ass|srt|json` - burned-in captions (the only on-screen text).
- `scripts/` - the original scripts and master prompt. If anything here disagrees with the script wording, the script wins.
- `src/kf.py` + `src/kf_v1.py|kf_v2.py|kf_v3.py` + `src/shared/` - Blender (bpy 5.x) scene code, one function per still. `python src/kf.py -- v2_04b out 1.0`.
  Reuse it to build animated versions of each scene (rig is pose-able through pivot empties). Cycles CPU ~50 s/frame; use low samples or EEVEE for animation.

## Hard rules
1. Exactly 45.0 s per video. Cut to the audio, not the other way round.
2. Hard cuts only, no fades, no black frames, no pauses. A new frame about every 1.5-2.5 s: each shot's stills are its sub-cuts (split the shot's duration over its letters; add camera pushes / moves inside them).
3. First word AND first caption at 0.000 s. Captions are the only on-screen text. Keep top 150 px and bottom 380 px free of key content.
4. Comic SFX words ([ZZZAP], [BOOM]...) pop up in the 3D scene on the cue, not as captions. Only scripted in-scene text may appear: phone chat "lol u got this bro", chest screen, grade papers, grade board, detention slip, and the end tag.
5. Swearing exactly as scripted. NO Carnile. No accent jokes or caricature. No call to action. Brian stays brown-haired (approved).
6. Do not add API keys or any reference footage to anything you deliver.

## Steps
1. Read `captions/vNN/shot_list.csv`. For each shot, animate the listed keyframes for equal slices of its duration (the stills are static poses).
2. Render frames per shot, then assemble: `ffmpeg -framerate 30 -i clips/shot_01/%04d.png -c:v libx264 -pix_fmt yuv420p shot_01.mp4`, concat all shots.
3. Audio: use `voice_vNN.wav` at 0 dB, SFX around -10 dB at the cue times in `sfx_cues.json` (nudge them onto the actual hits); `sfx_track_vNN.wav` is a ready rough stem you can start from.
4. Burn captions: `ffmpeg -i mixed.mp4 -vf "ass=captions/vNN/captions.ass" -c:a copy final.mp4` (Inter ExtraBold or any bold font; edit the Style line if missing).
5. QA: 45.0 s, 1080x1920, audio present, caption on frame 0, no black frames, tag on the last frame, no Carnile.

## Deliver
`YYYY-MM-DD_barelypassingbrian_videoN_final.mp4` x3. Report anything you changed or skipped.
