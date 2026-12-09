# Edit brief: senior.core01 Video 2 (for the rendering agent)

The 13 PNGs are KEYFRAMES (1080x1920). Zooms/pans are NOT baked in; you apply them.

## Files
- `clean/` stills with no text; `captioned/` same with burned-in captions (bold white uppercase, black outline, above bottom 380px).
- `master_voiceover.mp3`: full narration (voice Ronan, ElevenLabs eleven_v4), already timed to the timeline. Individual beats: `audio/beat_1..7.mp3`. Word timestamps: `audio/words.json`. Profanity is intentional (kept per Jacob); a clean take of beats 2-4 is in `audio/clean_no_profanity/`.
- `timeline.json` / `timeline.csv`: one row per still: start/end seconds, zoom_from/zoom_to (1.0 = full frame), center_from/center_to (fractions of the frame, x,y), dissolve_in (seconds crossfade from previous still), caption text, note.
- `SCRIPT.md`: the script. `shot_list.csv`: shot descriptions.

## How to render
For each row, show the still from `start` to `end`. At time t, progress p = smoothstep((t-start)/(end-start)); zoom = lerp(zoom_from, zoom_to, p); centre = lerp(center_from, center_to, p); crop a (1080/zoom x 1920/zoom) window at that centre, scale back to 1080x1920. Crossfade for `dissolve_in` seconds at the start of a row; no dissolve = hard cut. Burn in the caption text (or use captioned/ stills at zoom 1 if you prefer). Mix `master_voiceover.mp3` as the audio. Total about 46 s (narration is shorter than the 60 s script; add holds/pauses if you need 60 s).
Reference implementation: `src/render_video.py` (python+numpy+ffmpeg) reads timeline.json.

## Notes
- Carnile only ever asks questions (04c screen). Friend's twist: "two months. of thinking about starting." over 07a then 07b (blank laptop).
- Stills built in Blender (bpy) via `src/`; all UI is generic/invented.
