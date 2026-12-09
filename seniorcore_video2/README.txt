[AI-assisted] senior.core01 Video 2 - keyframe stills (Common App essay). Drafted by Claude from Jacob's script (SCRIPT.md, unchanged).
STILLS ONLY: 13 keyframes x (clean + captioned), 1080x1920 PNG. No animation/audio. Jacob cuts + zooms in his editor.

VERSIONS
  Blender: bpy 5.3.1 (Blender 5.3 as the pip Python module; no blender binary existed on this machine)
  Python 3.13, Pillow 13.0.0, ffmpeg present (not needed). Engine: CYCLES (CPU, 56 samples, OpenImageDenoise). EEVEE needs a GPU/OpenGL; not available headless here.

RE-RENDER
  pip install bpy pillow      (Python 3.13)   or use a Blender binary: blender -b -P src/shot_XX.py -- --out out/clean/
  PY=python3 bash src/render_all.sh      # textures + all 13 clean stills -> out/clean/
  python3 src/build.py                   # captions, contact sheet, shot_list.csv, zip
  Quick preview: QUICK=1 QPCT=40 python3 src/shot_XX.py --out /tmp/q
  Screens are flat PNGs in textures/. SWAP textures/carnile_page.png for a real Carnile screenshot (1600x1000) and re-render shot_04c.

CHOICES / NOTES
  * Character = faceted low-poly rounded-block figure (gray hoodie, hood, headphones, dot eyes) built in Blender to match the student.core frame. Friend = mustard #e0a73a hoodie, no headphones, short dark hair.
  * Layout cheat (like the student.core frame): he sits behind the desk facing camera, laptop screen angled toward camera so it is readable.
  * Long script captions were split/shortened per shot; every change is recorded in shot_list.csv. 03a-c use a shortened caption.
  * Phone-screen/search/doc UI is generic invented UI; the only brand text is "Carnile". Carnile only shows QUESTIONS; document text is blurred doodle lines.
  * references/ is not included. No game-company names/logos anywhere.


--- UPDATE (final) ---
- Voice: Ronan (ElevenLabs eleven_v4), flat monotone storytime. Audio in audio/, master_voiceover.mp3.
- Profanity is kept in voiceover and captions (per Jacob). Clean audio for beats 2-4: audio/clean_no_profanity/.
- Camera moves: timeline.json / timeline.csv (+ src/moves.py, make_timeline.py, render_video.py). See EDIT_BRIEF.md.
- Carnile screen follows the blue real-UI style. Stills rendered with pip bpy 5.3.1 (Cycles CPU).
