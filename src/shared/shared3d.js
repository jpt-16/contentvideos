// 3D engine helpers: stage, camera, blocky low-poly characters, props, canvas textures.
import * as THREE from './vendor/three.module.js';
import { RoundedBoxGeometry } from './vendor/RoundedBoxGeometry.js';
export { THREE };
// E and FPS come from shared/easing.js (global lexical scope)

export function createStage(frames, setup, opts = {}) {
  const el = document.getElementById('stage');
  const renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1); renderer.setSize(1080, 1920);
  renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  el.appendChild(renderer.domElement);
  const scene = new THREE.Scene(); scene.background = new THREE.Color(opts.bg || '#f6efe6');
  const camera = new THREE.PerspectiveCamera(35, 1080 / 1920, 0.05, 200);
  camera.setViewOffset(1080, 1920, 0, 115, 1080, 1920);   // keeps the subject centred in the safe area (y=845)
  const vig = document.createElement('div'), flash = document.createElement('div');
  vig.style.cssText = 'position:absolute;inset:0;background:radial-gradient(ellipse at 50% 46%,rgba(0,0,0,0) 55%,rgba(0,0,0,1) 100%);opacity:.15;pointer-events:none';
  flash.style.cssText = 'position:absolute;inset:0;background:#fff;opacity:0;pointer-events:none';
  el.append(vig, flash);
  const ctx = { THREE, scene, camera, renderer, vig, flash, blur: 0 };
  const update = setup(ctx);
  window.__frames = frames;
  window.renderFrame = f => {
    f = Math.max(0, Math.min(frames - 1, f));
    vig.style.opacity = '.15'; flash.style.opacity = '0'; renderer.domElement.style.filter = '';
    update(f / FPS, f, ctx);
    renderer.render(scene, camera);
  };
  window.renderFrame(0);
}
export function setCam(cam, o) {
  const s = o.shake || [0, 0];
  cam.position.set(o.pos[0] + s[0] * 0.012, o.pos[1] + s[1] * 0.012, o.pos[2]);
  cam.up.set(Math.sin(o.roll || 0), Math.cos(o.roll || 0), 0);
  cam.lookAt(o.look[0], o.look[1], o.look[2]);
  if (o.fov && Math.abs(cam.fov - o.fov) > 1e-4) { cam.fov = o.fov; }
  cam.updateProjectionMatrix();
}
export function lights(scene, o = {}) {
  scene.add(new THREE.HemisphereLight(o.sky || '#ffffff', o.ground || '#b9a98f', o.hemi ?? 1.15));
  const d = new THREE.DirectionalLight(o.sun || '#fff4e0', o.int ?? 2.0); d.position.set(...(o.pos || [3, 6, 5]));
  d.castShadow = true; d.shadow.mapSize.set(2048, 2048); const c = d.shadow.camera; c.left = -7; c.right = 7; c.top = 7; c.bottom = -7; c.near = 0.5; c.far = 25; d.shadow.bias = -0.0004;
  scene.add(d); return d;
}
export const mat = (c, o = {}) => new THREE.MeshStandardMaterial(Object.assign({ color: c, roughness: 0.85, metalness: 0 }, o));
export function box(w, h, d, m, r = 0.025) {
  const mesh = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 2, Math.min(r, w / 2.2, h / 2.2, d / 2.2)), typeof m === 'string' ? mat(m) : m);
  mesh.castShadow = mesh.receiveShadow = true; return mesh;
}
export function at(o, x, y, z) { o.position.set(x, y, z); return o; }
export function canvasTex(w, h) {
  const c = document.createElement('canvas'); c.width = w; c.height = h; const ctx = c.getContext('2d');
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
  return { c, ctx, tex, w, h, update() { tex.needsUpdate = true; } };
}
export function screenPlane(w, h, ct, emissive = true) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: ct.tex, toneMapped: false }));
  return m;
}

// ---------------- characters ----------------
const SPEC = {
  dylan: { skin: '#b9855a', top: '#1f2f5c', hair: '#3b2417', pants: '#2a2f45', brow: '#2a170e' },
  jason: { skin: '#e0b48a', top: '#e3a92b', hair: '#14141c', pants: '#3d4660', brow: '#14141c' },
  counselor: { skin: '#c98e68', top: '#3d8361', hair: '#7a6a62', pants: '#333a3a', brow: '#4a403c' },
  grandma: { skin: '#e6c29e', top: '#e88aa0', hair: '#cfcfd8', pants: '#6b4a6b', brow: '#9a9aa6' },
};
export function makeChar(kind, o = {}) {
  const S = SPEC[kind], root = new THREE.Group(), K = {};
  const skin = mat(S.skin), top = mat(S.top), hairM = mat(S.hair);
  const dark = mat('#1d1d2b', { roughness: 1 });
  // torso
  K.torso = at(box(0.64, 0.74, 0.36, top, 0.06), 0, 0.37, 0); root.add(K.torso);
  if (kind === 'dylan') { const hood = at(box(0.5, 0.2, 0.26, mat('#2c4182'), 0.09), 0, 0.74, -0.02); root.add(hood); [-0.07, 0.07].forEach(x => root.add(at(box(0.02, 0.2, 0.01, mat('#eee')), x, 0.58, 0.185))); }
  if (kind === 'counselor') { root.add(at(box(0.2, 0.34, 0.02, mat('#fff')), 0, 0.55, 0.185)); [-0.1, 0.1].forEach(x => root.add(at(box(0.02, 0.5, 0.01, mat('#2b3a67')), x, 0.45, 0.19))); root.add(at(box(0.13, 0.17, 0.02, mat('#fff')), 0, 0.16, 0.2)); root.add(at(box(0.05, 0.05, 0.01, mat('#c98e68')), -0.02, 0.18, 0.212)); }
  if (kind === 'jason') root.add(at(box(0.3, 0.07, 0.3, mat('#c98f17'), 0.03), 0, 0.73, 0));
  if (kind === 'grandma') [[-.2, .5], [.15, .3], [.22, .55], [-.1, .2]].forEach(a => root.add(at(box(0.07, 0.07, 0.01, mat('#fff6a8')), a[0], a[1], 0.185)));
  if (o.apron) { root.add(at(box(0.5, 0.62, 0.03, mat('#f7f4ea'), 0.03), 0, 0.33, 0.19)); root.add(at(box(0.3, 0.14, 0.02, mat('#f4b942')), 0, 0.2, 0.215)); }
  // neck + head
  K.neck = at(box(0.2, 0.12, 0.2, skin), 0, 0.77, 0); root.add(K.neck);
  K.headP = at(new THREE.Group(), 0, 0.8, 0); root.add(K.headP);
  const head = at(box(0.7, 0.7, 0.64, skin, 0.1), 0, 0.37, 0); K.headP.add(head);
  [-1, 1].forEach(s => K.headP.add(at(box(0.05, 0.16, 0.12, skin), s * 0.37, 0.36, 0)));
  const face = new THREE.Group(); face.position.set(0, 0.37, 0.32); K.headP.add(face); K.face = face;
  // eyes
  K.eye = []; K.pupil = []; K.lid = []; K.brow = []; K.bag = [];
  const eyeW = mat('#ffffff', { roughness: 0.5 });
  [-1, 1].forEach((s, i) => {
    const w = at(box(0.17, 0.18, 0.03, eyeW, 0.03), s * 0.16, 0.05, 0.0); face.add(w); K.eye.push(w);
    const p = at(box(0.085, 0.1, 0.02, mat('#2a1a14', { roughness: 0.4 }), 0.02), s * 0.16, 0.05, 0.026); face.add(p); K.pupil.push(p);
    const l = at(box(0.18, 0.19, 0.03, skin, 0.03), s * 0.16, 0.05, 0.04); face.add(l); K.lid.push(l);
    const b = at(box(0.19, 0.04, 0.03, mat(S.brow)), s * 0.16, 0.2, 0.02); face.add(b); K.brow.push(b);
    const g = at(box(0.15, 0.03, 0.02, mat('#4a2f4f')), s * 0.16, -0.06, 0.015); face.add(g); K.bag.push(g);
  });
  face.add(at(box(0.07, 0.09, 0.06, mat(S.skin).clone()), 0, -0.07, 0.03));
  K.mouth = at(box(0.2, 0.04, 0.03, mat('#3a1520', { roughness: 0.6 }), 0.015), 0, -0.2, 0.0); face.add(K.mouth);
  K.corner = [-1, 1].map(s => { const c = at(box(0.075, 0.04, 0.03, mat('#3a1520')), s * 0.125, -0.2, 0.0); face.add(c); return c; });
  K.tongue = at(box(0.14, 0.04, 0.005, mat('#e8737a')), 0, -0.22, 0.017); face.add(K.tongue);
  K.sweat = at(new THREE.Mesh(new THREE.SphereGeometry(0.05, 12, 12), mat('#9fd8ff', { roughness: 0.2 })), 0.26, 0.24, 0.02); K.sweat.scale.set(0.8, 1.3, 0.6); face.add(K.sweat);
  // hair
  const H = new THREE.Group(); K.headP.add(H);
  const hb = (w, h, d, x, y, z, rx = 0, ry = 0, rz = 0) => { const m = at(box(w, h, d, hairM, 0.03), x, y, z); m.rotation.set(rx, ry, rz); H.add(m); return m; };
  K.spikes = [];
  if (kind === 'dylan') {
    hb(0.74, 0.2, 0.68, 0, 0.78, -0.01); hb(0.74, 0.34, 0.12, 0, 0.55, -0.3); hb(0.1, 0.3, 0.6, -0.36, 0.62, 0); hb(0.1, 0.3, 0.6, 0.36, 0.62, 0); hb(0.5, 0.1, 0.1, 0.05, 0.7, 0.32, 0.1, 0, 0.1);
    [[-0.25, 0.95, 0.1, 0.3], [0.0, 1.0, 0.05, -0.1], [0.24, 0.96, 0.0, -0.35], [-0.1, 0.95, -0.2, 0.15], [0.3, 0.9, 0.2, -0.5]].forEach(a => hb(0.12, 0.2, 0.12, a[0], a[1], a[2], 0, 0, a[3]));
    [[-0.32, 0.92, -0.1, 0.8], [0.12, 1.03, 0.2, -0.3], [0.34, 0.86, -0.1, -0.9]].forEach(a => K.spikes.push(hb(0.11, 0.22, 0.11, a[0], a[1], a[2], 0, 0, a[3])));
  } else if (kind === 'jason') {
    hb(0.74, 0.18, 0.68, 0, 0.77, -0.01); hb(0.74, 0.34, 0.1, 0, 0.55, -0.3); hb(0.08, 0.3, 0.6, -0.37, 0.6, 0); hb(0.08, 0.3, 0.6, 0.37, 0.6, 0); hb(0.6, 0.09, 0.08, -0.05, 0.69, 0.32, 0, 0, 0.05);
  } else if (kind === 'counselor') {
    hb(0.78, 0.2, 0.72, 0, 0.78, -0.01); hb(0.8, 0.7, 0.14, 0, 0.35, -0.34); hb(0.1, 0.62, 0.66, -0.39, 0.4, -0.02); hb(0.1, 0.62, 0.66, 0.39, 0.4, -0.02); hb(0.5, 0.1, 0.1, 0.1, 0.7, 0.33, 0, 0, -0.1);
    const gm = mat('#2b2b2b', { roughness: 0.5 });
    [-1, 1].forEach(s => { const r = new THREE.Mesh(new THREE.TorusGeometry(0.115, 0.014, 8, 20), gm); r.position.set(s * 0.16, 0.42, 0.335); K.headP.add(r); });
    K.headP.add(at(box(0.08, 0.015, 0.015, gm), 0, 0.46, 0.335));
  } else if (kind === 'grandma') {
    hb(0.74, 0.2, 0.68, 0, 0.78, -0.01); hb(0.74, 0.3, 0.1, 0, 0.58, -0.3); hb(0.08, 0.25, 0.6, -0.37, 0.65, 0); hb(0.08, 0.25, 0.6, 0.37, 0.65, 0);
    const bun = at(new THREE.Mesh(new THREE.SphereGeometry(0.19, 16, 16), hairM), 0, 1.0, -0.12); bun.castShadow = true; H.add(bun);
  }
  K.phones = new THREE.Group(); K.phones.visible = false; K.headP.add(K.phones);
  { const pm = mat('#e5484d'); [-1, 1].forEach(s => K.phones.add(at(box(0.1, 0.24, 0.22, pm, 0.04), s * 0.4, 0.37, 0))); const band = at(box(0.76, 0.06, 0.06, mat('#2b2b3a')), 0, 0.84, 0); K.phones.add(band); }
  K.cheeks = [];
  // arms
  K.arm = [-1, 1].map(s => {
    const sh = at(new THREE.Group(), s * 0.41, 0.66, 0), up = at(box(0.18, 0.42, 0.18, top, 0.05), 0, -0.19, 0);
    const el = at(new THREE.Group(), 0, -0.38, 0), fo = at(box(0.16, 0.36, 0.16, top, 0.05), 0, -0.17, 0), hand = at(box(0.17, 0.15, 0.17, skin, 0.05), 0, -0.4, 0);
    const thumb = at(box(0.06, 0.16, 0.06, skin, 0.025), 0.0, -0.5, 0.05);
    sh.add(up, el); el.add(fo, hand, thumb); root.add(sh); return { sh, el, hand, thumb };
  });
  // legs
  K.leg = [-1, 1].map(s => {
    const g = at(new THREE.Group(), s * 0.17, 0.0, 0); root.add(g);
    if (o.stand) { g.add(at(box(0.24, 0.5, 0.26, mat(S.pants), 0.05), 0, -0.28, 0), at(box(0.22, 0.44, 0.24, mat(S.pants), 0.05), 0, -0.72, 0), at(box(0.24, 0.1, 0.34, mat('#222'), 0.04), 0, -0.98, 0.05)); }
    else { g.add(at(box(0.24, 0.22, 0.56, mat(S.pants), 0.05), 0, -0.02, 0.28), at(box(0.22, 0.5, 0.24, mat(S.pants), 0.05), 0, -0.3, 0.52), at(box(0.24, 0.1, 0.34, mat('#222'), 0.04), 0, -0.58, 0.58)); }
    return g;
  });
  root.traverse(m => { if (m.isMesh) { m.castShadow = true; m.receiveShadow = true; } });

  const ARM = {
    down: (s, ph) => ({ s: [0, 0, s * 0.08], e: [0, 0, 0] }),
    type: (s, ph) => ({ s: [-0.5 + Math.sin(ph * 6.28 + s) * 0.04, 0, s * 0.08], e: [-1.3 + Math.sin(ph * 6.28 * 1.3 + s * 2) * 0.1, 0, 0] }),
    sip: (s, ph) => s > 0 ? { s: [-1.0, 0, -0.15], e: [-2.3, 0, 0] } : { s: [-0.5, 0, -0.08], e: [-1.3, 0, 0] },
    hold2: (s, ph) => s > 0 ? { s: [-0.55, 0, -0.2], e: [-1.3, 0, 0] } : { s: [-0.5, 0, 0.08], e: [-1.3, 0, 0] },
    thumb: (s, ph) => s > 0 ? { s: [-0.5, 0, -0.3], e: [-1.9, 0, 0] } : { s: [-0.95, 0, -0.1], e: [-0.75, 0, 0] },
    chin: (s, ph) => s > 0 ? { s: [-0.4, 0, -0.35], e: [-2.1, 0.1, 0.3] } : { s: [-0.95, 0, -0.1], e: [-0.75, 0, 0] },
    hold: (s, ph) => ({ s: [-1.0, 0, s * -0.25], e: [-1.2, 0, 0] }),
    cheeks: (s, ph) => ({ s: [-0.5, 0, s * -0.6], e: [-2.3, s * 0.0, s * 0.5] }),
    shrug: (s, ph) => ({ s: [-0.3, 0, s * 0.35], e: [-1.2, 0, s * -0.3] }),
    towel: (s, ph) => s > 0 ? { s: [-2.6 + Math.sin(ph * 14) * 0.4, 0, -0.2], e: [-0.4, 0, 0] } : { s: [0, 0, 0.1], e: [0, 0, 0] },
    fists: (s, ph) => ({ s: [-0.9, 0, s * -0.4], e: [-1.5, 0, s * -0.3] }),
    point: (s, ph) => s > 0 ? { s: [-1.35, 0, -0.1], e: [-0.2, 0, 0] } : { s: [-0.95, 0, -0.1], e: [-0.75, 0, 0] },
    lowerhold: (s, ph) => ({ s: [-0.8, 0, s * -0.12], e: [-1.2, 0, 0] }),
  };
  const api = {
    root, K, kind,
    set(p) {
      p = Object.assign({ blink: 0, lx: 0, ly: 0, mouth: 0, smile: 0.3, browL: 0, browR: 0, lid: 0, tilt: 0, nod: 0, yaw: 0, lean: 0, bob: 0, breath: 0, bags: 0, red: 0, sweat: 0, spikes: 0, phones: 0, armL: 'down', armR: 'down', phase: 0, up: 0, puff: 0, shrug: 0 }, p);
      K.headP.rotation.set(p.nod, p.yaw, p.tilt); K.headP.position.y = 0.8 + p.bob; K.torso.scale.set(1 + p.breath * 0.4, 1 + p.breath, 1 + p.breath * 0.4);
      root.children.forEach(c => { });
      [0, 1].forEach(i => {
        const s = i ? 1 : -1, lidF = Math.max(p.blink, p.lid), h = 0.19 * lidF;
        K.lid[i].visible = lidF > 0.02; K.lid[i].scale.y = Math.max(0.01, lidF); K.lid[i].position.y = 0.05 + 0.095 - (0.19 * lidF) / 2; K.lid[i].position.z = 0.045;
        K.pupil[i].position.set(s * 0.16 + p.lx * 0.035, 0.05 + p.ly * 0.035, 0.026);
        K.eye[i].material.color.set(p.red > 0.05 ? '#ffd9d6' : '#ffffff');
        const r = i ? p.browR : p.browL; K.brow[i].position.y = 0.2 + r * 0.05 + (p.lid * -0.02); const tl = r < 0 ? r * 0.55 : r * 0.28; K.brow[i].rotation.z = i ? -tl : tl;
        K.bag[i].visible = p.bags > 0.02; K.bag[i].scale.y = 0.6 + p.bags * 1.4; K.bag[i].material.color.set(p.red > 0.05 ? '#a02a3a' : '#4a2f4f');
      });
      const o2 = p.mouth, sm = p.smile;
      K.mouth.scale.y = 1 + o2 * 3.6; K.mouth.position.y = -0.2 - o2 * 0.05; K.mouth.scale.x = 1 + Math.max(sm, 0) * 0.15;
      K.tongue.visible = o2 > 0.4; K.tongue.position.y = -0.2 - o2 * 0.08;
      K.corner.forEach((c, i) => { const s = i ? 1 : -1; c.position.set(s * (0.125 + Math.max(sm, 0) * 0.02), -0.2 + sm * 0.04 - o2 * 0.0, 0); c.rotation.z = s * sm * 0.7; c.position.y = -0.2 + sm * 0.04 - o2 * 0.025; });
      K.sweat.visible = p.sweat > 0.02; K.sweat.position.y = 0.26 - p.sweat * 0.08; K.sweat.scale.setScalar(0.5 + p.sweat * 0.5);
      K.spikes.forEach((s, i) => s.visible = i < p.spikes); K.phones.visible = p.phones > 0.5;
      [['armL', 0], ['armR', 1]].forEach(([k, i]) => {
        const sd = i ? 1 : -1, A = K.arm[i], av = p[k]; let a;
        if (typeof av === 'string') a = ARM[av](sd, p.phase);
        else { const x = ARM[av.from](sd, p.phase), y = ARM[av.to](sd, p.phase), kk = av.k; a = { s: x.s.map((v, j) => v + (y.s[j] - v) * kk), e: x.e.map((v, j) => v + (y.e[j] - v) * kk) }; }
        A.sh.rotation.set(a.s[0], a.s[1], a.s[2]); A.sh.position.y = 0.66 + p.shrug * 0.08; A.el.rotation.set(a.e[0], a.e[1] || 0, a.e[2] || 0);
        A.thumb.visible = (i === 1 && av === 'thumb'); if (A.thumb.visible) { A.thumb.position.set(0, -0.52, 0.0); }
      });
      root.rotation.x = p.lean;
      return api;
    },
  };
  return api;
}
export function idle(t, seed, extra) {
  return Object.assign({ blink: E.blink(t, seed), bob: Math.sin(t * 2.1 + seed) * 0.008, breath: 0.01 + Math.sin(t * 2.4 + seed * 2) * 0.008 }, extra || {});
}

// ---------------- props ----------------
export function room(scene, o = {}) {
  const g = new THREE.Group();
  const floor = box(30, 0.2, 30, mat(o.floor || '#c98a4b'), 0.01); floor.position.set(0, -0.1, 0); g.add(floor);
  const wall = box(30, 14, 0.3, mat(o.wall || '#b9c8e6'), 0.01); wall.position.set(0, 7, o.wallZ ?? -2.4); g.add(wall);
  if (o.sideWalls) { [-1, 1].forEach(s => { const w = box(0.3, 14, 30, mat(o.wall || '#b9c8e6'), 0.01); w.position.set(s * (o.sideWalls), 7, 0); g.add(w); }); }
  if (o.baseboard !== false) { const b = box(30, 0.3, 0.1, mat('#f2ece0'), 0.01); b.position.set(0, 0.15, (o.wallZ ?? -2.4) + 0.2); g.add(b); }
  scene.add(g); return g;
}
export function desk(w = 3, d = 1.3, color = '#8a6a4a', h = 0.78) {
  const g = new THREE.Group(), m = mat(color);
  g.add(at(box(w, 0.08, d, m, 0.03), 0, h, 0));
  [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(a => g.add(at(box(0.09, h, 0.09, m), a[0] * (w / 2 - 0.1), h / 2, a[1] * (d / 2 - 0.1))));
  g.add(at(box(w - 0.2, 0.5, 0.05, m), 0, h - 0.3, -d / 2 + 0.1));
  return g;
}
export function chair(color = '#444a60') { const g = new THREE.Group(); g.add(at(box(0.7, 0.1, 0.7, mat(color), 0.04), 0, 0.5, 0), at(box(0.7, 0.8, 0.1, mat(color), 0.04), 0, 0.95, -0.36), at(box(0.1, 0.5, 0.1, mat('#222')), 0, 0.25, 0), at(box(0.7, 0.06, 0.1, mat('#222')), 0, 0.03, 0), at(box(0.1, 0.06, 0.7, mat('#222')), 0, 0.03, 0)); return g; }
export function laptop(o = {}) {
  const g = new THREE.Group(), body = mat('#c4cad6');
  g.add(at(box(1.0, 0.04, 0.68, body, 0.02), 0, 0.02, 0));
  g.add(at(box(0.84, 0.01, 0.3, mat('#2b2f3f'), 0.005), 0, 0.045, 0.06));
  const hinge = at(new THREE.Group(), 0, 0.04, -0.34); g.add(hinge);
  const lid = at(box(1.0, 0.66, 0.035, mat('#2b2f3f'), 0.02), 0, 0.33, 0); hinge.add(lid);
  let screen = null;
  if (o.screen) { screen = new THREE.Mesh(new THREE.PlaneGeometry(0.92, 0.575), new THREE.MeshBasicMaterial({ map: o.screen.tex, toneMapped: false })); screen.position.set(0, 0.33, 0.019); hinge.add(screen); }
  g.userData = { hinge, screen, setOpen(k) { hinge.rotation.x = E.lerp(Math.PI / 2 - 0.02, -0.28, k); } };
  g.userData.setOpen(o.open ?? 1);
  return g;
}
export function mugMesh(c = '#fff') { const g = new THREE.Group(); g.add(at(box(0.16, 0.18, 0.16, mat(c), 0.03), 0, 0.09, 0), at(box(0.04, 0.1, 0.05, mat(c), 0.015), 0.1, 0.09, 0), at(box(0.13, 0.01, 0.13, mat('#6b3f2a')), 0, 0.17, 0)); return g; }
export function canMesh(c = '#31c48d') { const g = new THREE.Group(); const m = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 0.22, 20), mat(c, { roughness: 0.35, metalness: 0.2 })); m.position.y = 0.11; m.castShadow = true; g.add(m); const l = new THREE.Mesh(new THREE.CylinderGeometry(0.062, 0.062, 0.08, 20), mat('#fff')); l.position.y = 0.12; g.add(l); const t = new THREE.Mesh(new THREE.CylinderGeometry(0.05, 0.06, 0.02, 20), mat('#cfd3dc', { metalness: 0.5, roughness: 0.3 })); t.position.y = 0.23; g.add(t); return g; }
export function plantMesh() { const g = new THREE.Group(); g.add(at(box(0.3, 0.3, 0.3, mat('#c8745a'), 0.04), 0, 0.15, 0)); [[0, 0.5, 0, 0], [-.12, .45, 0, .5], [.12, .45, 0, -.5], [0, .45, .12, 0]].forEach(a => { const l = at(box(0.1, 0.45, 0.04, mat('#3fa66b'), 0.02), a[0], a[1], a[3] === 0 && a[2] ? a[2] : 0); l.rotation.z = a[3]; g.add(l); }); return g; }
export function paperMesh(w = 0.42, h = 0.56, tex) { const m = new THREE.Mesh(new RoundedBoxGeometry(w, 0.006, h, 1, 0.002), tex ? [mat('#fff'), mat('#fff'), new THREE.MeshBasicMaterial({ map: tex.tex }), mat('#fff'), mat('#fff'), mat('#fff')] : mat('#fff')); m.castShadow = m.receiveShadow = true; return m; }
export function wallClock(h, mm, r = 0.5) {
  const g = new THREE.Group(), face = new THREE.Mesh(new THREE.CylinderGeometry(r, r, 0.08, 40), mat('#fff'));
  face.rotation.x = Math.PI / 2; g.add(face); const rim = new THREE.Mesh(new THREE.TorusGeometry(r, 0.035, 10, 40), mat('#1d1d2b')); g.add(rim);
  for (let i = 0; i < 12; i++) { const a = i * Math.PI / 6, t = at(box(i % 3 ? 0.025 : 0.045, r * (i % 3 ? 0.1 : 0.16), 0.02, mat('#1d1d2b'), 0.005), Math.sin(a) * r * 0.82, Math.cos(a) * r * 0.82, 0.05); t.rotation.z = -a; g.add(t); }
  const hand = (len, w, c) => { const p = new THREE.Group(); p.add(at(box(w, len, 0.02, mat(c), 0.005), 0, len / 2 - 0.03, 0)); p.position.z = 0.06; g.add(p); return p; };
  const H = hand(r * 0.5, 0.05, '#1d1d2b'), M = hand(r * 0.75, 0.035, '#1d1d2b'), Sx = hand(r * 0.85, 0.018, '#e5484d'); Sx.position.z = 0.075;
  g.userData.set = (hh, m2, s) => { H.rotation.z = -((hh % 12) + m2 / 60) * Math.PI / 6; M.rotation.z = -(m2 + s / 60) * Math.PI / 30; Sx.rotation.z = -s * Math.PI / 30; };
  g.userData.set(h, mm, 0); return g;
}
// Reads a small inset render of a character's face (deterministic) into a 2D canvas circle.
export function makeInset(ctx3, charApi, size = 256) {
  const { renderer, scene } = ctx3, rt = new THREE.WebGLRenderTarget(size, size, { colorSpace: THREE.SRGBColorSpace }), cam = new THREE.PerspectiveCamera(30, 1, 0.1, 50);
  const buf = new Uint8Array(size * size * 4), cv = document.createElement('canvas'); cv.width = cv.height = size; const c2 = cv.getContext('2d'), img = c2.createImageData(size, size);
  return {
    cv, render(hide, bg = '#fbf0d4') {
      const wp = new THREE.Vector3(); charApi.K.headP.getWorldPosition(wp); const dir = new THREE.Vector3(0, 0, 1).applyQuaternion(charApi.root.getWorldQuaternion(new THREE.Quaternion()));
      cam.position.copy(wp).addScaledVector(dir, 2.0).add(new THREE.Vector3(0, 0.3, 0)); cam.lookAt(wp.x, wp.y + 0.28, wp.z);
      const old = scene.background; scene.background = new THREE.Color(bg); hide && (hide.visible = false);
      renderer.setRenderTarget(rt); renderer.render(scene, cam); renderer.setRenderTarget(null); hide && (hide.visible = true); scene.background = old;
      renderer.readRenderTargetPixels(rt, 0, 0, size, size, buf);
      for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) { const s = ((size - 1 - y) * size + x) * 4, d = (y * size + x) * 4; img.data[d] = buf[s]; img.data[d + 1] = buf[s + 1]; img.data[d + 2] = buf[s + 2]; img.data[d + 3] = 255; }
      c2.putImageData(img, 0, 0); return cv;
    },
  };
}

export function deskSet(scene, o) {
  const x = o.x || 0, z = o.z || 0, d = desk(o.dw || 3.2, 1.4, o.deskCol || '#8a6a4a'); d.position.set(x, 0, z + 0.2); scene.add(d);
  const c = makeChar(o.who, o.charOpts || {}); c.root.position.set(x, 0.55, z - (o.cz ?? 0.55)); if (o.cyaw) c.root.rotation.y = o.cyaw; scene.add(c.root);
  const ch = chair(o.chairCol); ch.position.set(x, 0, z - 0.9); scene.add(ch);
  const lap = laptop({ screen: o.scr, open: o.open ?? 1 }); lap.position.set(x + (o.lx || 0), 0.82, z + 0.35); lap.scale.setScalar(o.ls || 1.25); lap.rotation.y = o.lapYaw || 0; scene.add(lap);
  return { char: c, lap, desk: d, chair: ch };
}
export function fovZoom(base, z) { return 2 * Math.atan(Math.tan(base * Math.PI / 360) / z) * 180 / Math.PI; }
export function backdrop(scene, x, wallCol, floorCol, w = 16, wallZ = -2.3) {
  const wl = box(w, 12, 0.3, mat(wallCol), 0.01); wl.position.set(x, 6, wallZ); scene.add(wl);
  const fl = box(w, 0.2, 14, mat(floorCol), 0.01); fl.position.set(x, -0.1, 4); scene.add(fl);
  const bb = box(w, 0.3, 0.12, mat('#f2ece0'), 0.01); bb.position.set(x, 0.15, wallZ + 0.2); scene.add(bb);
}
export function pagePlane(w, h, ct) {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: ct.tex, side: THREE.DoubleSide })); return m;
}
export function textPlane(w, h, draw, px = 512) {
  const ct = canvasTex(px, Math.round(px * h / w)); draw(ct.ctx, ct.w, ct.h); ct.update();
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ map: ct.tex, transparent: true, side: THREE.DoubleSide })); m.userData.ct = ct; return m;
}
