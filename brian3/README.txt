[AI-assisted] barelypassingbrian - 3 NEW videos - KEYFRAME PACK (stills only, no video rendered)
=================================================================================================
V01 "The Locked Stall"  (bathroom exam)      45 s
V02 "The Robot Substitute"                   45 s
V03 "The Group Project Flight"               45 s
Format: vertical 1080x1920, 30 fps. Your friend/agent renders the actual videos from this pack.

WHAT IS IN HERE
- keyframes/v01|v02|v03/   3D stills, 1080x1920. Name = video_shot+letter, e.g. v2_04a, v2_04b = the two sub-cuts of shot 4.
                           v1_tag / v2_tag / v3_tag = the end card "BARELY PASSING". 20 stills per video (2 per shot + tag) = 63 total.
- scripts/                 Your original scripts + master prompt, unchanged (the source of truth for wording).
- audio/vNN/voice_vNN.wav|mp3   Narration, exactly 45.0 s, first word at 0.000 s, no pauses.
- audio/vNN/voice_timings.json  Line start/end are exact; per-word times are ESTIMATED (spread proportionally inside each line).
- audio/vNN/sfx_cues.json  Which SFX + comic word goes on which shot, suggested time in seconds (+ a whoosh on every cut).
- audio/vNN/sfx_track_vNN.wav   A rough pre-mixed SFX stem built from those cues (45.0 s) - nudge the cues to the animation.
- audio/sfx/*.mp3          The 46 individual ElevenLabs sound effects.
- audio/vNN/voice/NN.mp3   Raw, untouched ElevenLabs line takes (before trimming/speed-up).
- captions/vNN/captions.ass|srt|json + shot_list.csv   Burn-in captions and the master timeline (shot start/end/frames).
- voice_map.json           Voice used (Tom T, reused from Video 1 to save credits).
- AGENT_INSTRUCTIONS.md    Paste this to the rendering agent.
- src/                     Blender (bpy) scene code that produced every still + audio build scripts. python src/kf.py -- v2_04b out 1.0

THINGS I DID / DID NOT DO (honest list)
- STILLS ONLY. No video was rendered, no clip was animated, nothing is a finished video.
- Brian is brown-haired with the approved low-poly look (not the "blond bowl-cut" in the master prompt) - you approved that earlier.
- Word timings inside each line are estimates, not ElevenLabs per-word data (the lines were re-cut and sped up).
  Line boundaries / shot boundaries are exact.
- The comic SFX words ([ZZZAP], [BOOM]...) are NOT drawn in the stills. They are in sfx_cues.json; pop them in the 3D animation on the cue.
  Only the scripted in-scene text props exist in the art: phone chat "lol u got this bro", chest screens, grade papers, grade board, detention slip, end tag.
- Some props are simple stand-ins (airplane, robot, soup pot are low-poly). Cast other than Brian: lunch lady, janitor (12 ft), Ms. Reyes,
  Kevin, Chad, Madison, Tyler, Priya, pilot, 9-ft chrome robot. No accent jokes / caricature. No Carnile anywhere.
- Safe area: keep top 150 px and bottom 380 px of the frame free of anything important (captions sit around y=1450 from the top).
  The stills were framed centered, but check the bottom 380 px when you animate.
- No reference videos and no API keys are included.

ELEVENLABS CREDITS (shown with the 50% MCP discount): 30 voice lines about 1,300 credits, 46 SFX about 383 credits.
