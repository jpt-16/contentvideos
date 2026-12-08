Mum can't find out (@mumalwaysfindsout) - FULL VIDEO, 35 s, 1080x1920, 30 fps

FINAL: final/2026-12-07_mumalwaysfindsout_mum-cant-find-out_FINAL.mp4 (captions burned in)
       final/final_captionless_audio.mp4 (no captions, same audio)
Shots: shots/ (7 silent clean clips, h264 crf18, yuv420p). stills/ middle frame per shot, contact_sheet.png, shotlist.csv.
Audio: audio/ (voice, sfx, music(empty), voice_timings.json, AUDIO_PLAN.md, mixed_master.wav).
Source: src/ (HTML + custom WebGL toon renderer), tools/ (render + mix scripts), references/STYLE_SPEC.md.

VOICES (ElevenLabs eleven_v4): Narrator George JBFqnCBsd6RMkjVDRZzb; Leo Harry SOYHLrjzK2X1ezoPC6cr;
Mum Freya oVXQ3H21hRI9OtM4YH5K (Swedish accent). Keep these IDs for the whole series.

CHOICES
- Style switched to 3D toon on user request, with a renderer written from scratch (no libraries / no internet assets).
- Captions are generated from overlay_text.json and voice_timings.json; shot 7 has no overlay caption.

QC RESULTS
- All 7 clips: h264 1080x1920 30 fps yuv420p, no audio, frames 90/150/180/150/150/180/150.
- FINAL: 35.000 s, h264 + AAC 192k 48 kHz stereo, +faststart. Loudness -14.6 LUFS, true peak -2.0 dBTP.
- Longest silence 1.22 s; last 0.3 s silent. Voice windows do not overlap.
- shot_01 render determinism: frame 0 and frame 45 byte-identical across two renders.
- Frames at t=1,4,7,10,16,21,27,29.5,32,34.5 inspected; captions inside the safe area.

NOT DONE / KNOWN LIMITS
- Reference screenshots unavailable; style spec derived from the prompt text only.
- No music, no ducking.
- Visual compromises: Leo's hand is large in screen close-ups; Mum's window silhouette is a simple flat shape;
  Leo's face inset framing is approximate. Carnile panel was first invented, then redrawn from the user's real Carnile screenshot (references/carnile_real_ui.jpg): white side panel, blue orb, 'Ask Carnile / Find your way in', 'Carnile asked' question, two chips, answer input. Only Leo's reply pill is assumed (not visible in the screenshot).
- Nothing was published or uploaded. The ElevenLabs key was never written to any file.
