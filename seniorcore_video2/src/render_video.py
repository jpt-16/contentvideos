"""[AI-assisted] REFERENCE renderer: timeline.json + stills + master_voiceover.mp3 -> preview.mp4 (1080x1920, 30fps, H.264, captions burned in).
Any other tool/agent can do the same by reading timeline.json (crop = 1080/z x 1920/z around centre c, eased; dissolve into the next still).
Usage: python3 src/render_video.py [--captions] [--out preview.mp4]"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
R = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
TL = json.load(open(os.path.join(R, "timeline.json"))); W, H = TL["resolution"]; FPS = TL["fps"]
CAPS = "--no-captions" not in sys.argv; OUT = sys.argv[sys.argv.index("--out") + 1] if "--out" in sys.argv else os.path.join(R, "out", "preview.mp4")
FONT = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
imgs = {s["still"]: Image.open(os.path.join(R, "out", s["still"])).convert("RGB") for s in TL["segments"]}
def ease(x): x = min(max(x, 0), 1); return x * x * (3 - 2 * x)
def view(s, t):
    k = ease((t - s["start"]) / max(s["end"] - s["start"], 1e-6)); z = s["z0"] + (s["z1"] - s["z0"]) * k
    cx = s["c0"][0] + (s["c1"][0] - s["c0"][0]) * k; cy = s["c0"][1] + (s["c1"][1] - s["c0"][1]) * k
    cw, ch = W / z, H / z; x0 = min(max(cx * W - cw / 2, 0), W - cw); y0 = min(max(cy * H - ch / 2, 0), H - ch)
    return imgs[s["still"]].resize((W, H), Image.BILINEAR, box=(x0, y0, x0 + cw, y0 + ch))
def caption(im, text):
    d = ImageDraw.Draw(im)
    for size in range(84, 50, -4):
        f = ImageFont.truetype(FONT, size); lines, cur = [], ""
        for w in text.split():
            tt = (cur + " " + w).strip()
            if d.textlength(tt, font=f) > 900 and cur: lines.append(cur); cur = w
            else: cur = tt
        lines.append(cur)
        if len(lines) <= 4: break
    lh = int(size * 1.18); y = 1495 - lh * len(lines)
    for i, l in enumerate(lines): d.text((W // 2, y + i * lh), l, font=f, fill="white", anchor="ma", stroke_width=max(8, size // 8), stroke_fill="black")
n = int(TL["total_seconds"] * FPS)
ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", os.path.join(R, TL["voiceover"]),
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT], stdin=subprocess.PIPE)
segs = TL["segments"]
for f in range(n):
    t = f / FPS; act = [s for s in segs if s["start"] <= t < s["end"]] or [segs[-1]]
    cur = act[-1]; fr = view(cur, t)
    if len(act) > 1 and cur["xfade"] > 0:
        a = min((t - cur["start"]) / cur["xfade"], 1.0); fr = Image.blend(view(act[-2], t), fr, a); cap = cur["caption"] if a > 0.5 else act[-2]["caption"]
    else: cap = cur["caption"]
    if CAPS: caption(fr, cap)
    ff.stdin.write(fr.tobytes())
ff.stdin.close(); ff.wait(); print("wrote", OUT)
