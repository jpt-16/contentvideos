# STYLE SPEC — "Mama can't find out" (Blender build)
Written after viewing every reference: carnile_real_ui.jpg (the real Carnile panel) and the four blocky-character references
(avatar-style figure renders, blocky bedrooms, low-poly hoodie figures, and the student.core01 reel frame = target look).
References are style input only. Nothing was traced or recreated; no brand names/logos appear in the video; references are not in the output zip.

## Figures (original design)
- Proportions: big cube head (0.44), box torso, box arms/legs, stiff pivots (rotate whole blocks, no bending). Dima 1.55 units tall, Mama 1.1x taller.
- Faces: simple dot eyes (Dima: black ovals with a white highlight; Mama: white discs + dark pupils + small oval glasses with an emissive glint), tiny block nose, a mouth block that scales shut/open at 6 Hz only while that character's own line plays.
- DIMA: skin #c68a5e, five spiky black hair blocks, gray hoodie-torso with a yellow star decal, dark-blue legs, white sneakers.
- MAMA: skin #d99a73, hair bun ball with two hairpins, coral cardigan #e4605a over a white shirt, dark skirt, one brow always arched.
- Soft look from the student.core01 frame: heavy bevel on every block (rounded edges catch light), matte plastic, soft shadows, shallow bounce light.

## Rooms
- Boxy furniture with chunky bevels; pastel lavender walls #d9d2f0, warm floor #e9dcc3, big window with moon at night.
- Palette: laptop glow #bfe4ff, hallway light #fbe9a8, alarm red #e5484d, Carnile teal placeholder.
- Light: key / fill / rim — cool key from the window side, warm fill, warm lamp rim; laptop point light for glow; hall light through doorways.

## Camera
- Real camera, 28-66 mm, Track-To target, at least two moves per shot (push-in, whip pan, orbit, parallax), cuts hidden by whip pans / iris wipe.
- Damped 3 px-class shake (8 frames) on impacts (door slam, box thud, bun slip, zoom snap).

## UI inside the scene
- All screens/panels are emission-texture planes (Pillow-drawn): laptop doc, Carnile chat (mock), "Your draft" card, originality checker, phone call screen, aisle sign.

## Captions (post layer, not in shots)
- Inter 900, white fill, 8 px black stroke, y=1250, max 900 px wide, 78-96 px, key words yellow #FFD400, 3-frame yellow flash on impact SFX. Safe area: top 150 px / bottom 380 px empty.
