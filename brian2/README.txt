[AI-assisted] barelypassingbrian Video 1 "3 percent" - now 36 s (fast voice; was 45 s) - KEYFRAME PACK (stills, not the rendered video)

WHAT THIS IS
 30 vertical 1080x1920 keyframe stills (keyframes/k01a ... k11b; contact sheet in keyframes/), plus everything a
 friend needs to animate/render the video: voice, captions, SFX, shot list, textures and the Blender scripts.
 NO video was rendered (per request).

NOTES / HONESTY
 - SCRIPT.md was not in the original upload; it is RECONSTRUCTED word for word from the shot table.
 - Voice: ElevenLabs "Tom T" (deeper adult, eleven_v4; the first Carter version is kept in audio/voice_carter + voice_track_carter.wav), sped up (~1.33x, gaps cut) to exactly 36.000 s for a fast semigenius pace; the slower 45 s cut is audio/voice_track_tomt_45s.wav, first word at 0.000 s.
 - SFX in audio/sfx are simple procedural placeholders (src/build_sfx.py), not studio sounds. Replace freely.
 - Captions: captions/captions.ass (burn in with ffmpeg) + .srt + .json. Comic words (BOOM, CHOMP...) and the end tag
   "BARELY PASSING" are listed in audio/sfx_cues.json; they are NOT drawn on the stills.
 - Stills are Blender/Cycles renders (low-poly look); the poses are static, so the animation is up to the renderer.

FOLDERS
 keyframes/  stills          audio/voice, voice_track.wav, voice_timings.json   audio/sfx + sfx_cues.json
 captions/   ass, srt, json  src/  kf.py (Blender), shared/, textures.py, build_*.py   textures/  generated PNGs
 SCRIPT.md, shot_list.csv, render_all.sh, AGENT_INSTRUCTIONS.md (paste to the rendering agent)

RE-RENDER STILLS
 sh render_all.sh          (Blender in PATH, or: pip install bpy and run src/kf.py with that python: python src/kf.py -- all out 1.0)
 Single frame: python src/kf.py -- k08a out 1.0

MAKE A QUICK ANIMATIC (optional): hold each still for its shot duration (shot_list.csv), burn captions.ass, add voice_track.wav
 and sfx at the cues.
No ElevenLabs key, reference video or reference images are included.
