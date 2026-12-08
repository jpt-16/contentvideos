// Deterministic helpers: easing, seeded random, shake, blink. No real-time clocks.
const FPS = 30;
const E = {
  clamp: (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)),
  lerp: (a, b, t) => a + (b - a) * t,
  rm: (t, a, b) => E.clamp((t - a) / (b - a)),            // remap t in [a,b] -> 0..1
  outCubic: t => 1 - Math.pow(1 - t, 3),
  inOut: t => (t < 0.5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2),
  outBack: t => { const c1 = 1.70158, c3 = c1 + 1; return 1 + c3 * Math.pow(t - 1, 3) + c1 * Math.pow(t - 1, 2); },
  // eased progress between times a..b
  seg: (t, a, b, f) => (f || E.outCubic)(E.rm(t, a, b)),
  // bouncy pop 0 -> 1.15 -> 1 over dur seconds starting at t0
  pop: (t, t0, dur = 0.2) => {
    const k = (t - t0) / dur; if (k <= 0) return 0; if (k >= 1) return 1;
    return k < 0.6 ? E.lerp(0, 1.15, E.outCubic(k / 0.6)) : E.lerp(1.15, 1, E.outCubic((k - 0.6) / 0.4));
  },
  // damped camera shake over 8 frames
  shake: (t, t0, amp = 3, dur = 8 / FPS) => {
    if (t < t0 - 1e-6 || t > t0 + dur) return [0, 0];
    const k = 1 - (t - t0) / dur;
    return [amp * k * Math.sin((t - t0) * 190 + 1), amp * k * Math.cos((t - t0) * 157)];
  },
  rng(seed) { let a = seed >>> 0; return () => { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; },
  _blinkCache: {},
  blinkTimes(seed) {
    if (E._blinkCache[seed]) return E._blinkCache[seed];
    const r = E.rng(seed * 977 + 13); const a = []; let t = 0.6 + r() * 1.2;
    while (t < 90) { a.push(t); t += 2 + r(); }
    return (E._blinkCache[seed] = a);
  },
  // 0 open .. 1 closed, blink every 2-3 s (seeded)
  blink(t, seed) {
    for (const b of E.blinkTimes(seed)) { const k = (t - b) / 0.16; if (k >= 0 && k <= 1) return Math.sin(k * Math.PI); if (b > t + 1) break; }
    return 0;
  },
  // mouth open/close loop at hz while t in [a,b]
  talk: (t, a, b, hz = 6) => (t >= a && t <= b ? 0.25 + 0.75 * (0.5 + 0.5 * Math.sin((t - a) * hz * Math.PI * 2)) : 0),
  // piecewise-linear through keys [[t,v],...] with optional ease
  keys(t, ks, f) {
    if (t <= ks[0][0]) return ks[0][1];
    for (let i = 1; i < ks.length; i++) if (t <= ks[i][0]) { const k = (t - ks[i - 1][0]) / (ks[i][0] - ks[i - 1][0]); return E.lerp(ks[i - 1][1], ks[i][1], (f || E.inOut)(k)); }
    return ks[ks.length - 1][1];
  },
  typed: (t, t0, cps, n) => Math.max(0, Math.min(n, Math.floor((t - t0) * cps + 1e-6))),
};
// Shared stage runtime: a shot defines scene(t, f) -> svg string for the world and overlay(t,f) for screen-space.
const Stage = {
  W: 1080, H: 1920, FX: 540, FY: 845,
  // camera: z zoom, (x,y) world point shown at the frame's visual center, shake [dx,dy]
  camT(z, x, y, sh) { sh = sh || [0, 0]; return `translate(${Stage.FX + sh[0]} ${Stage.FY + sh[1]}) scale(${z}) translate(${-x} ${-y})`; },
  mount(frames, build) {
    const root = document.getElementById('stage');
    window.__frames = frames;
    window.renderFrame = function (f) { f = Math.max(0, Math.min(frames - 1, f)); root.innerHTML = build(f / FPS, f); };
    window.renderFrame(0);
  },
};
let __uid = 0;
