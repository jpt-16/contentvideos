# Instructions for the rendering agent (paste this whole file to your AI agent)

[AI-assisted] Goal: turn this keyframe pack into the finished vertical video **barelypassingbrian Video 1 "3 percent"**
(1080x1920, 30 fps, **36.0 s**, MP4, H.264 + AAC). Do the animation/render yourself; nothing here is a finished video.

## What you have
- `keyframes/k01a.png ... k11b.png` - 30 stills (1080x1920). Name = shot number + letter (shot 2 = k02a, k02b, k02c = its sub-cuts, in order).
- `src/kf.py` + `src/shared/` - the Blender (bpy) scene code that produced each still. One function per keyframe (`k02b` etc).
  Reuse it to build the animated scenes: `python src/kf.py -- k02b out 1.0` (needs `pip install bpy`, Blender 5.x). Cycles CPU ~50 s/frame at 1080x1920,
  so render animation at lower samples (e.g. 16) or use EEVEE if you have a GPU.
- `shot_list.csv` - shot, start_s, end_s, duration, frames @30 fps, the narration line. **This is the master timeline.**
- `audio/voice_track.wav` - narration, 36.0 s, first word at 0.000 s. `audio/voice_timings.json` has per-word times.
- `audio/sfx/*.wav` + `audio/sfx_cues.json` - sound effects and which shot each belongs to (placeholders, procedurally generated; swap if you have better).
- `captions/captions.ass` (burned-in captions), `.srt`, `.json`.
- `SCRIPT.md` (reconstructed script), `textures/` (screens/paper images used by the scenes).

## Hard rules
1. Total length 36.0 s. Cut to the audio, not the other way round.
2. Hard cuts only. No fades, no black frames, no pauses. A new frame about every 1.5-2.5 s: each still is a sub-cut inside its shot (split the shot duration evenly over its letters).
3. Word and caption at 0.000 s. Captions are the only on-screen text (the in-scene screens/papers are part of the art).
4. Swearing in voice and captions is intentional. Carnile (the app) stays clean. **No call to action.**
5. Do not add any API keys or reference material to anything you deliver.

## Steps
1. Read `shot_list.csv`. For each shot, hold/animate its keyframes (a, b, c...) for equal slices of the shot duration. Add small camera pushes or character moves (the stills are static poses); the scene code in `src/kf.py` shows how each pose is built.
2. Render frames to `clips/shot_XX/%04d.png` at 1080x1920, 30 fps, then assemble:
   `ffmpeg -framerate 30 -i clips/shot_01/%04d.png -c:v libx264 -pix_fmt yuv420p shot_01.mp4` (and concat all shots).
3. Mix audio: voice at 0 dB, SFX about -10 dB, placed at the start of the shot named in `sfx_cues.json` (plus 3 quick `whoosh_*` on cuts). Example:
   `ffmpeg -i video_silent.mp4 -i audio/voice_track.wav -i audio/sfx/boom.wav -filter_complex "[2:a]adelay=2309|2309,volume=0.3[s];[1:a][s]amix=inputs=2:normalize=0[a]" -map 0:v -map "[a]" -t 36 out.mp4`
   (build one `adelay` per cue; times = `start_s` x 1000 from shot_list.csv).
4. Burn captions: `ffmpeg -i mixed.mp4 -vf "ass=captions/captions.ass:fontsdir=/usr/share/fonts/opentype/inter" -c:a copy final.mp4`
   (any bold font such as Inter ExtraBold works; if missing, install it or edit the Style line in the .ass).
5. Comic words in `sfx_cues.json` (BOOM, CHOMP, ...) are optional pop-up text on those hits; end tag "BARELY PASSING" on the last frame.
6. Check: duration 36.0 s, 1080x1920, audio present, first frame already has a caption, no frame is black.

## Deliver
`2026-12-10_barelypassingbrian_video1_final.mp4`. Report anything you changed or skipped.
