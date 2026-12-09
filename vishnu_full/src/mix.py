"""Build audio/final_mix.wav: voices (atempo 1.05, lead-in trimmed) + SFX (ducked 6 dB under voice by sidechain) + lo-fi bed, loudnorm -14 LUFS / -1 dBTP."""
import json, os, subprocess, wave, numpy as np
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); SR = 48000
A = lambda *p: os.path.join(ROOT, "audio", *p)
tl = json.load(open(os.path.join(ROOT, "timeline.json"))); vt = json.load(open(A("voice_timings.json")))["lines"]
st = {s["shot"]: s["start"] for s in tl["shots"]}; total = tl["total"] + 0.3
N = int(total * SR)
def rd(p):
    r = wave.open(p); x = np.frombuffer(r.readframes(r.getnframes()), "<i2").astype(np.float32) / 32768; return x
def put(bus, x, t0, g=1.0):
    i = int(t0 * SR); 
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(bus) - i)
    if n > 0: bus[i:i + n] += x[:n] * g
def wr(p, x):
    x = np.clip(x, -1, 1)
    with wave.open(p, "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
voice = np.zeros(N, np.float32)
for l in vt.values():
    cmd = ["ffmpeg", "-v", "error", "-ss", str(l["trim"]), "-i", os.path.join(ROOT, l["file"]), "-af", "atempo=1.05", "-ar", str(SR), "-ac", "1", "-f", "f32le", "-"]
    x = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32)
    put(voice, x, st[l["shot"]] + l["start"], 1.0)
sfx = np.zeros(N, np.float32)
def S(name, shot, t, g=0.7): put(sfx, rd(A("sfx", name + ".wav")), st[shot] + t, g)
def loop(name, shot, g=0.25):
    x = rd(A("sfx", name + ".wav")); L = [s for s in tl["shots"] if s["shot"] == shot][0]; t = 0
    while t < L["length"]: put(sfx, x, st[shot] + t, g); t += len(x) / SR
for i, s in enumerate(tl["shots"]):
    if s["shot"] > 1: S("whoosh_%d" % (1 + i % 3), s["shot"], -0.15, 0.8)
for sh in (1, 4, 11, 12): loop("curry_bubble_loop", sh, 0.35)
S("steam_hiss", 1, 0.2, 0.3); S("thud", 1, 3.3, 1.0); S("trash_rustle", 1, 5.2, 0.7)
S("chalk_write", 2, 1.2, 0.5); S("chalk_write", 2, 2.6, 0.5); S("chalk_write", 2, 3.8, 0.5)
S("thud", 3, 3.1, 1.0); S("trash_rustle", 3, 5.4, 0.7); S("gulp", 3, 3.6, 0.5)
S("thud", 4, 2.2, 1.0); S("trash_rustle", 4, 5.6, 0.8)
for i, (n, g) in enumerate((("naan_puff_pop", .8), ("rice_steam", .5), ("samosa_sizzle", .5), ("steam_hiss", .4))): S(n, 5, 0.1 + i * 0.1, g); S("sad_poof", 5, 0.6 + i * 0.6, 0.8)
S("stomach_growl", 6, 4.2, 0.9); S("gulp", 6, 5.2, 0.5); S("naan_puff_pop", 6, 3.4, 0.7)
for i in range(3): S("bouncy_pop", 7, 0.8 + i * 0.7, 0.8)
S("marker_squeak", 7, 0.4, 0.6); S("naan_puff_pop", 7, 0.9, 0.5); S("samosa_sizzle", 7, 2.2, 0.35)
S("mouse_click", 8, 3.0, 0.7); S("mouse_click", 9, 1.0, 0.7); S("typing", 9, 3.4, 0.6); S("typing", 9, 4.6, 0.6); S("typing", 9, 5.8, 0.6); S("mouse_click", 9, 7.4, 0.6)
S("thud", 10, 2.0, 1.0); S("ding_sparkle", 10, 2.05, 0.8)
S("plate_set_down", 12, 6.8, 0.8); S("plate_set_down", 12, 7.4, 0.8); S("spoon_scoop", 12, 8.4, 0.7); S("steam_hiss", 12, 7.0, 0.3)
bed = np.zeros(N, np.float32); b = rd(A("sfx", "lofi_bed.wav")); put(bed, b[:N] if len(b) > N else b, 0, 0.5)
wr(A("voice_bus.wav"), voice); wr(A("sfx_bus.wav"), sfx * 0.6); wr(A("bed_bus.wav"), bed)
fc = ("[1:a]asplit[sa][sb];[0:a]asplit[v1][v2];[sa][v1]sidechaincompress=threshold=0.02:ratio=2.1:attack=5:release=200:makeup=1[sd];"
      "[2:a]volume=-10dB[bd];[sd][bd]amix=inputs=2:normalize=0:duration=longest[bus];[v2][bus]amix=inputs=2:normalize=0:duration=longest[m];"
      "[m]loudnorm=I=-14:TP=-1:LRA=11,aformat=sample_rates=48000:channel_layouts=stereo[o]")
r = subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", A("voice_bus.wav"), "-i", A("sfx_bus.wav"), "-i", A("bed_bus.wav"), "-filter_complex", fc.replace("[1:a]asplit[sa][sb];", "[1:a]anull[sa];"), "-map", "[o]", "-c:a", "pcm_s16le", A("final_mix.wav")], capture_output=True, text=True)
print(r.stderr[-800:] or "pass1 ok")
# second pass: linear loudnorm with measured values for an accurate -14 LUFS / -1 dBTP
m = subprocess.run(["ffmpeg", "-v", "info", "-i", A("final_mix.wav"), "-af", "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
os.rename(A("final_mix.wav"), A("pass1.wav"))
f2 = "loudnorm=I=-14:TP=-1:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true,aformat=sample_rates=48000:channel_layouts=stereo" % (j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"])
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", A("pass1.wav"), "-af", f2, "-c:a", "pcm_s16le", A("final_mix.wav")]); os.remove(A("pass1.wav"))
for f in ("voice_bus", "sfx_bus", "bed_bus"): os.remove(A(f + ".wav"))
