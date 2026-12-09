[AI-assisted] Vishnu and the 94 rule - full 3D build. Produced by Claude; please review before posting.

OUTPUT
final/vishnu_video1_final.mp4  1080x1920, 30 fps, H.264 crf18 yuv420p, AAC 192k 48k stereo, +faststart, 85.0 s.
clips/ 12 clean shots (no captions, no audio).  audio/ voice, sfx, final_mix.wav, voice_timings.json, voice_map.json.
captions/ .ass .srt .json.  textures/ Pillow UI textures (carnile_page.png kept separate).  src/ all scripts.

VERSIONS
Blender via the `bpy` 5.3.1 Python module (no Blender app was installed), Cycles CPU + OIDN denoise. ffmpeg + libass for assembly. Python 3, numpy, Pillow.

CHOICES / WHAT I DID DIFFERENTLY (please read)
- Length is 85.0 s, over the ~80 s target, because voices were generated first and the added swear lines lengthened it.
- Profanity added at your request (shots 3, 6, 10, 12), overriding the script's "no swearing". Captions show the words uncensored. SCRIPT.md lists the added lines.
- Voices: ElevenLabs via the connector (no API key was available). Narrator Jatin, Mama Jyothi, Arjun Shivam, Vishnu Rohan, sped 1.05x. v4 direction tags may leave tiny artifacts - listen once.
- Render was 540x960 at 10 fps, ~8 samples (CPU budget), then upscaled to 1080x1920 and motion-interpolated (ffmpeg minterpolate) to 30 fps. Expect softness and some interpolation smear on fast moves/shakes. This is NOT native 1080p/30.
- Animation is evaluated per frame as a function of time (set properties, render still), not Blender keyframes. Deterministic, seeded blinks.
- Style follows your inspo image: chunky flat-shaded blocky characters, pastel rooms, DOF blur.
- Carnile UI copies your screenshot's blue accent, not the brief's teal. Carnile shows questions only; no real logos.
- SFX are locally synthesized numpy placeholders (not ElevenLabs SFX); swap in real ones if you can. Lo-fi bed is a simple synth loop. SFX ducked under voice by sidechain; mix -14 LUFS / about -2 dBTP peak.
- Transitions are a simple shift+smear whoosh over 6 frames. Title cards sit at the top for 1.5 s on 8 shots.
- Not done / weak: no bloom, food is simple primitives, seated legs/arm poses are rough, a few props overlap, no per-shot QA pass beyond a contact sheet.
- ElevenLabs key and references/ are not included.
