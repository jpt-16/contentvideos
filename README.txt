groupprojecthell - "With vs without Carnile" - SHOTS ONLY (silent clips)
=======================================================================
8 silent 1080x1920 / 30 fps / H.264 yuv420p / crf 18 / no audio clips = 1200 frames = 40.0 s.
No voiceover, music, SFX, captions or CTA are in the clips. Captions are in overlay_text.json.

FILES
  shots/            the 8 clips (shot_01_hook ... shot_08_twist)
  stills/           middle frame of every clip (1080x1920 PNG)
  contact_sheet.png all 8 stills, 4x2, labeled
  shotlist.csv      shot, filename, start_time_in_final (0,3,8,14,19,24,30,35), duration, frames, fps, resolution, description
  overlay_text.json captions + timings (final-video seconds) + animation hints
  src/              all sources: src/shot_0X_*.html (one self-contained, frame-addressable page per shot),
                    src/shared/ (easing.js, style.css, shared3d.js = characters/props/camera, carnile_chat_mock.js,
                    vendor/ = three.js r170)
  tools/            render.js (Playwright -> PNG frames -> ffmpeg), render_all.sh, preview/sheet helpers
  references/       STYLE_SPEC.md (written from your style-reference zip) + the Carnile screenshot used for the chat UI

HOW IT WAS BUILT
  Each shot is a Three.js scene that exposes window.renderFrame(n). No real-time animation: every pose, camera move and
  texture is a pure function of the frame number. tools/render.js serves src/ on localhost, opens each page in headless
  Chromium (1080x1920, DPR 1, software WebGL), screenshots every frame to build/<shot>/frame_XXXX.png, then runs
  ffmpeg -framerate 30 -i frame_%04d.png -an -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p.
  Re-render everything:  npm i three@0.170.0 playwright   then   tools/render_all.sh      (about 2 minutes on 4 cores)
  Tools: node 22, Playwright + Chromium, ffmpeg 6.1, three.js 0.170. Font: Inter (installed system font; nothing loads
  from the internet at render time).

CHOICES AND DEVIATIONS FROM THE BRIEF (please read)
  1. 3D, not flat 2D. You asked for 3D animation mid-build, so the characters and rooms are real 3D, blocky low-poly
     figures in flat colours (the semigenius look in your references) instead of the brief's 6 px outlined 2D style.
     Palette hexes from the brief are kept for skin, clothes, rooms and accents. No outlines, 15% vignette, no film grain.
     Character detail pass (v2): rounded skull + jaw, big eyes with iris/pupil/glint, lashes, blush, nose, teeth and tongue
     when talking, ears, layered hair, hoodie drawstrings/pocket, striped sweater, cardigan with lapels/buttons/lanyard
     badge, glasses, floral dress and bun, cuffs, hands with fingers/fists, belts, trouser cuffs, shoes with soles, plus
     key/fill/rim lighting.
  2. Carnile UI = the real carnile.com "Ask Carnile" panel, copied from the screenshot you sent
     (references/carnile_panel_reference.jpg): blue orb, "Ask Carnile / Find your way in", "Carnile asked" label, grey
     question text, the two quick-reply pills ("I don't know yet", "Show me what you mean") and the "Answer, or ask anything
     about the page" input bar. I could not open carnile.com from this session (network blocked), so nothing beyond that
     screenshot is copied. Because the real UI shows ONE question at a time with answers typed into the bar, Jason's answer
     is typed into the input bar in shot 5 and then listed as "You answered" (instead of a right-aligned teal bubble).
     Carnile never writes essay text anywhere. The component is isolated in src/shared/carnile_chat_mock.js (marked
     MOCK UI) so it can be swapped for a real screenshot texture.
  3. Laptops face the camera (screen visible) with the character behind them, a common cartoon convention. Shot 1 shows
     the laptop backs.
  4. Shot 3: the brief's typing rates (20 cps type, 25 cps delete) cannot fit two full type/delete cycles in 1.5 s, so the
     sequence is type (0-1.4 s) -> delete (during the whip-pan away) -> type again (finishes at 3.9 s) and stays. The
     second delete is omitted. "word count" ticks up to 12 as written.
  5. Shot 6: "0:09 -> 0:00 at 1 per second" would take 9 s but the segment is 2-3 s, so the countdown runs from 0:09 at
     t=1.0 to 0:00 at t=3.0 and hits zero right at the SUBMIT click.
  6. Shot 5 final beat: the brief says "she/her hands on the keys". I read it as Jason typing his next answer (Carnile
     shows its three typing dots again). To fit the 22 cps typing rate in 1.4 s, the reply is already 8 characters in at
     t=0 (it finishes exactly at t=1.4 s).
  7. Shots 4/5: the "face in the corner" reaction inset is a live second render of Jason drawn inside the laptop screen.
     In shot 2 Dylan's face is simply visible above the laptop.
  8. Shot 1: the foot tap is a leg swing under the desk; the 4 Hz bounce is 0.03 world units (about 6 px).
  9. Holds: all animation (incl. blinks) is frozen for the hold frames (shot 7 last 10 frames, shot 8 last 18); only
     shot 8's vignette keeps closing in.
 10. Tab titles in shot 2 are tiny by design; they are legible only in the closest frames.

QUALITY CHECKS (run before zipping)
  1. ffprobe: all 8 clips are h264, yuv420p, 1080x1920, 30 fps, 0 audio streams, frame counts 90/150/180/150/150/180/150/150
     (durations 3/5/6/5/5/6/5/5 s). PASS
  2. First/middle/last frame of every clip inspected with safe-area guides (150 px top, 380 px bottom). Faces, chat panel
     and key props are inside the safe area in all final frames after one fix pass (shots 4, 5, 6 end-framing). The first
     0.5 s of shot 1 is an intentional 1.35x zoom, so the desks sit low there. No missing-glyph boxes. PASS (with that note)
  3. Character consistency: same rigs and colours in every shot (Dylan navy hoodie + messy hair, Jason mustard sweater +
     neat hair, counselor glasses + green cardigan). PASS
  4. Carnile never writes essay text or gives Jason sentences; only two questions appear, plus the generic quick-reply
     pills from the real UI. PASS
  5. No readable essay paragraphs (only the one-line "Soccer taught me resilience." header and scribble lines), no logos
     except the Carnile orb/wordmark from your screenshot, no real people or existing characters. PASS
  6. Determinism: shot_01 frames 0 and 45 rendered twice and compared with sha256: byte-identical. PASS
  7. zip tested with unzip -t (result in the final summary); well under 100 MB, so no crf 21 re-encode.
