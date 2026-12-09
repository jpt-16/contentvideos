"""frames -> clips/shot_XX.mp4 (1080x1920, 30fps, no audio, no captions) -> final/vishnu_video1_final.mp4 (transitions, ass captions, final_mix.wav)"""
import json, os, subprocess, sys, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W, H, FPS = 1080, 1920, 30
tl = json.load(open(os.path.join(ROOT, "timeline.json")))
SRCFPS = 10
def clip(s):
    d = os.path.join(ROOT, "build", "shot_%02d" % s["shot"]); out = os.path.join(ROOT, "clips", "shot_%02d_%s.mp4" % (s["shot"], s["name"].split("_", 1)[1] if False else s["name"][len("shot_%02d_" % s["shot"]):]))
    out = os.path.join(ROOT, "clips", s["name"] + ".mp4"); os.makedirs(os.path.dirname(out), exist_ok=True)
    n = s["frames30"]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-framerate", str(SRCFPS), "-i", os.path.join(d, "frame_%04d.png"),
                    "-vf", "scale=%d:%d:flags=lanczos,minterpolate=fps=%d:mi_mode=mci:mc_mode=aobmc:vsbmc=1,tpad=stop_mode=clone:stop=30,trim=end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p" % (W, H, FPS, n),
                    "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-an", "-movflags", "+faststart", out], check=True)
    return out
def frames(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    sz = W * H * 3
    while True:
        b = p.stdout.read(sz)
        if len(b) < sz: break
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)
def smear(img, dx, k):
    out = np.roll(img, int(dx), axis=1).astype(np.float32)
    if k > 1:
        acc = np.zeros_like(out)
        for j in range(k): acc += np.roll(out, -j * 14 * (1 if dx > 0 else -1), axis=1)
        out = acc / k
    return out
def main():
    clips = [clip(s) for s in tl["shots"]]
    os.makedirs(os.path.join(ROOT, "final"), exist_ok=True)
    final = os.path.join(ROOT, "final", "vishnu_video1_final.mp4")
    ass = os.path.join(ROOT, "captions", "captions.ass").replace(":", "\\:")
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H), "-r", str(FPS), "-i", "-",
                            "-i", os.path.join(ROOT, "audio", "final_mix.wav"), "-vf", "ass=%s:fontsdir=/usr/share/fonts/opentype/inter,format=yuv420p" % ass,
                            "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", final],
                           stdin=subprocess.PIPE)
    last = None
    for si, c in enumerate(clips):
        raw = None
        for i, f in enumerate(frames(c)):
            raw = f
            if si > 0 and i < 6 and last is not None:
                u = (i + 1) / 6; e = 1 - (1 - u) ** 2
                a_ = smear(f, (1 - e) * 260, 5 if i < 4 else 1); b_ = smear(last, -e * 260, 5)
                f = np.clip(a_ * e + b_ * (1 - e), 0, 255).astype(np.uint8)
            enc.stdin.write(np.ascontiguousarray(f).tobytes())
        last = raw.copy()
    enc.stdin.close(); enc.wait()
    print(final)
if __name__ == "__main__": main()
