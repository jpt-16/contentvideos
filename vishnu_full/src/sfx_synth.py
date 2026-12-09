"""Locally synthesised placeholder SFX (numpy). Writes audio/sfx/*.wav, 48k mono 16-bit. Deterministic (seeded)."""
import numpy as np, wave, os
SR = 48000; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "audio", "sfx")
rng = np.random.default_rng(7)
def t_(d): return np.arange(int(SR * d)) / SR
def env(x, a=0.005, r=0.1):
    n = len(x); e = np.ones(n); na = max(1, int(a * SR)); nr = max(1, int(r * SR)); e[:na] = np.linspace(0, 1, na); e[-nr:] *= np.linspace(1, 0, nr); return x * e
def noise(d): return rng.standard_normal(int(SR * d))
def lp(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.zeros_like(x); s = 0.0
    for i in range(len(x)): s = (1 - a) * x[i] + a * s; y[i] = s
    return y
def lpf(x, fc):   # fast FFT lowpass
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[f > fc] = 0; return np.fft.irfft(X, len(x))
def hpf(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[f < fc] = 0; return np.fft.irfft(X, len(x))
def bpf(x, a, b):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < a) | (f > b)] = 0; return np.fft.irfft(X, len(x))
def save(name, x, g=0.8):
    x = x / (np.max(np.abs(x)) + 1e-9) * g
    os.makedirs(OUT, exist_ok=True)
    with wave.open(os.path.join(OUT, name + ".wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype("<i2").tobytes())
def pop_(f0=300, f1=900, d=0.14): t = t_(d); return env(np.sin(2 * np.pi * (f0 + (f1 - f0) * t / d) * t), 0.002, d * 0.7)

S = {}
# curry bubble loop (2 s)
b = np.zeros(int(SR * 2.0))
for _ in range(34):
    p = pop_(rng.uniform(180, 420), rng.uniform(500, 1100), rng.uniform(0.05, 0.11)) * rng.uniform(0.3, 1); i = int(rng.uniform(0, 1.9) * SR); b[i:i + len(p)] += p[:len(b) - i]
b += lpf(noise(2.0), 600) * 0.15; S["curry_bubble_loop"] = b
S["steam_hiss"] = env(hpf(noise(1.5), 3000) * (0.4 + 0.6 * np.sin(np.pi * t_(1.5) / 1.5)), 0.2, 0.5)
t = t_(0.35); S["thud"] = env(np.sin(2 * np.pi * (90 - 50 * t / 0.35) * t) * 1.0 + lpf(noise(0.35), 300) * 0.4, 0.001, 0.3)
c = np.zeros(int(SR * 1.2))
for k in range(12):
    n = bpf(noise(0.06), 2000, 6000) * rng.uniform(0.4, 1); i = int(k * 0.09 * SR + rng.uniform(0, 0.02) * SR); c[i:i + len(n)] += env(n, 0.002, 0.04)
S["chalk_write"] = c
S["trash_rustle"] = env(bpf(noise(1.0), 800, 7000) * (0.5 + 0.5 * np.abs(np.sin(30 * t_(1.0)) * rng.uniform(0.6, 1))), 0.01, 0.4)
t = t_(0.4); S["gulp"] = env(np.sin(2 * np.pi * (300 - 160 * t / 0.4 + 40 * np.sin(18 * t)) * t) * 0.8, 0.01, 0.15) + lpf(noise(0.4), 500) * 0.15
t = t_(1.3); S["stomach_growl"] = env(lpf(np.sign(np.sin(2 * np.pi * (60 + 30 * np.sin(5 * t)) * t)) * 0.6 + noise(1.3) * 0.3, 280) * (0.6 + 0.4 * np.sin(14 * t)), 0.1, 0.5)
S["naan_puff_pop"] = np.concatenate([env(lpf(noise(0.25), 1200), 0.1, 0.12), pop_(250, 700, 0.12) * 1.2])
S["samosa_sizzle"] = env(hpf(noise(1.4), 2500) * (0.6 + 0.4 * rng.random(int(SR * 1.4))), 0.05, 0.4)
S["rice_steam"] = env(hpf(lpf(noise(1.2), 7000), 1800) * 0.7, 0.3, 0.5)
t = t_(0.6); S["sad_poof"] = env(np.sin(2 * np.pi * (400 - 280 * t / 0.6) * t) * 0.5 + lpf(noise(0.6), 900) * 0.3, 0.005, 0.35)
t = t_(0.18); S["marker_squeak"] = env(np.sin(2 * np.pi * (2200 + 900 * np.sin(40 * t)) * t) * 0.4 + bpf(noise(0.18), 3000, 6000) * 0.2, 0.01, 0.08)
S["bouncy_pop"] = np.concatenate([pop_(200, 800, 0.16), 0.5 * pop_(300, 1000, 0.1)])
k = np.zeros(int(SR * 1.2))
for i in range(10):
    n = env(bpf(noise(0.03), 1500, 5000), 0.001, 0.02) * rng.uniform(0.5, 1); j = int((0.1 * i + rng.uniform(0, 0.04)) * SR); k[j:j + len(n)] += n
S["typing"] = k
S["mouse_click"] = np.concatenate([env(bpf(noise(0.012), 1500, 6000), 0.0005, 0.008), np.zeros(int(0.05 * SR)), env(bpf(noise(0.01), 1000, 5000), 0.0005, 0.007) * 0.6])
for i in range(1, 4):
    t = t_(0.7); S["whoosh_%d" % i] = env(bpf(noise(0.7), 300 + 150 * i, 5000 + 1500 * i) * np.sin(np.pi * t / 0.7) ** 2, 0.1, 0.3)
t = t_(0.9); S["ding_sparkle"] = env(np.sin(2 * np.pi * 1318 * t) * np.exp(-4 * t) + 0.5 * np.sin(2 * np.pi * 1976 * t) * np.exp(-5 * t), 0.002, 0.3) + env(sum(np.sin(2 * np.pi * f * t_(0.9)) * (t_(0.9) > 0.1 * j) * np.exp(-8 * np.clip(t_(0.9) - 0.1 * j, 0, None)) for j, f in enumerate((2093, 2637, 3136, 3520, 4186))) * 0.25, 0.002, 0.3)
S["spoon_scoop"] = env(lpf(noise(0.5), 3000) * np.abs(np.sin(9 * t_(0.5))), 0.02, 0.2) + np.pad(env(bpf(noise(0.04), 2500, 7000), 0.001, 0.03), (int(0.4 * SR), int(0.5 * SR) - int(0.4 * SR) - int(0.04 * SR)))
t = t_(0.5); S["plate_set_down"] = env(np.sin(2 * np.pi * 1200 * t) * np.exp(-12 * t) * 0.4 + np.sin(2 * np.pi * 2900 * t) * np.exp(-18 * t) * 0.25 + lpf(noise(0.5), 400) * np.exp(-30 * t) * 0.6, 0.001, 0.1)
for n, x in S.items():
    if isinstance(x, np.ndarray): save(n, x)
# lo-fi bed: 90 s, soft chord loop
d = 90; t = t_(d); bed = np.zeros_like(t)
for ci, ch in enumerate(((220, 277.2, 329.6), (196, 246.9, 293.7), (174.6, 220, 261.6), (196, 246.9, 293.7))):
    seg = (t % 16 >= ci * 4) & (t % 16 < ci * 4 + 4)
    for f in ch: bed += np.sin(2 * np.pi * f * t) * seg * 0.08 * (1 + 0.1 * np.sin(2 * np.pi * 0.2 * t))
bed *= 0.7 + 0.3 * np.sin(2 * np.pi * 2 * t) ** 2; bed = lpf(bed, 1800); save("lofi_bed", bed, 0.3)
print(len(os.listdir(OUT)), "sfx written")
