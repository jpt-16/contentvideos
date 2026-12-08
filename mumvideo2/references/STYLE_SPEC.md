# STYLE SPEC - @mumalwaysfindsout

NOTE: the style screenshots were not available in this session; the Carnile UI screenshot was supplied later and the panel is redrawn from it (references/carnile_real_ui.jpg). This spec is based on section 3 of the
master prompt only, plus the later instruction from the user to make everything 3D ("3d characters and video", "Not 2d").

## Look
Stylised 3D toon render (custom WebGL renderer, src/shared/gl3d.js): rounded primitive geometry, toon-banded lighting
(hemisphere ambient + key + rim), inverted-hull outline in #1d1d2b, flat unlit emissive UI screens.

## Palette
Night wall #7a73e6 / lavender, window night #15154a with cream moon #f3e3a0, desk wood #c98b5a,
Leo skin #c68a5e, Mum skin #d99a73, Leo t-shirt gray with yellow star, Mum coral cardigan,
Carnile blue orb #7db4ff to #2f6fe6, accent #3b82f6, outline #1d1d2b.

## Characters (identical across the series)
- Leo: big head, spiky black hair, wide eyes, gray star t-shirt, jeans.
- Mum: hair bun with two chopsticks, round glasses with glint, coral cardigan, one arched brow, Swedish-accented voice.
- Narrator: voice only (George).
Rigid-part rigs, 2-bone IK arms. Mouth moves (~6 Hz) only while that character's own line plays.

## Camera
Vertical 1080x1920, 30 fps. Keyframed camera moves (camKF), slight handheld shake, whip pans. Safe area: nothing important in
top 150 px or bottom 380 px. Captions: Inter 900, white, 8 px dark stroke, overlay at y~1250, narrator at y~1430.

## UI
All on-screen UI is in-scene. The Carnile chat is an isolated mock (src/shared/carnile_chat_mock.js,
`// MOCK UI - replace with real Carnile screenshot`). Carnile only asks questions; no CTA anywhere.
