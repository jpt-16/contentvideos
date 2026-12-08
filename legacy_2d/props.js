// Shared props (SVG strings in world coords)
const T = (x, y, s, size, fill, o = {}) => `<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${o.anchor || 'start'}" ${o.weight ? `font-weight="${o.weight}"` : ''} ${o.extra || ''}>${s}</text>`;
const RR = (x, y, w, h, r, fill, sw = 6, stroke = OL, extra = '') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="${r}" fill="${fill}" ${sw ? `stroke="${stroke}" stroke-width="${sw}"` : ''} ${extra}/>`;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
// analog wall clock; hh,mm,ss fractional
function clockSVG(cx, cy, r, hh, mm, ss, o = {}) {
  const ha = ((hh % 12) + mm / 60) * 30, ma = (mm + ss / 60) * 6, sa = ss * 6;
  let ticks = ''; for (let i = 0; i < 12; i++) { const a = i * 30 * Math.PI / 180, r1 = r * 0.82, r2 = r * 0.92; ticks += `<path d="M${cx + Math.sin(a) * r1} ${cy - Math.cos(a) * r1} L${cx + Math.sin(a) * r2} ${cy - Math.cos(a) * r2}" stroke="${OL}" stroke-width="${i % 3 ? 4 : 7}" stroke-linecap="round"/>`; }
  const hand = (ang, len, w, col) => `<g transform="rotate(${ang} ${cx} ${cy})"><path d="M${cx} ${cy + r * 0.12} L${cx} ${cy - len}" stroke="${col}" stroke-width="${w}" stroke-linecap="round"/></g>`;
  return `<g><circle cx="${cx}" cy="${cy}" r="${r}" fill="${o.face || '#fff'}" ${st(o.sw || 8)}/>${ticks}${o.numbers === false ? '' : T(cx, cy - r * 0.55, '12', r * 0.2, OL, { anchor: 'middle' }) + T(cx, cy + r * 0.68, '6', r * 0.2, OL, { anchor: 'middle' })}
    ${hand(ha, r * 0.5, r * 0.09, OL)}${hand(ma, r * 0.72, r * 0.065, OL)}${o.noSec ? '' : hand(sa, r * 0.8, r * 0.03, '#e5484d')}<circle cx="${cx}" cy="${cy}" r="${r * 0.07}" fill="${OL}"/></g>`;
}
function can(x, y, s = 1, col = '#31c48d') {   // energy-drink can, base center (x,y)
  return `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-30" y="-110" width="60" height="110" rx="12" fill="${col}" ${st(5)}/><rect x="-30" y="-78" width="60" height="26" fill="#fff" opacity=".9"/><path d="M-6 -72 L8 -72 L-2 -58 L10 -58 L-8 -34 L-3 -52 L-14 -52Z" fill="#f4b942"/><rect x="-24" y="-118" width="48" height="12" rx="5" fill="#cfd3dc" ${st(4)}/></g>`;
}
function mug(x, y, col = '#fff', s = 1) {
  return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M44 -74 q42 4 40 34 q-2 30 -40 30" fill="none" ${st(7)}/><rect x="-44" y="-96" width="92" height="96" rx="14" fill="${col}" ${st()}/><ellipse cx="2" cy="-94" rx="42" ry="9" fill="#6b3f2a" ${st(4)}/></g>`;
}
function steam(x, y, t, n = 3) {
  let o = ''; for (let i = 0; i < n; i++) { const ph = (t * 0.8 + i / n) % 1; o += `<path d="M${x + (i - 1) * 22} ${y - ph * 60} q10 -14 0 -26 q-10 -14 0 -26" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" opacity="${(1 - ph) * 0.9}"/>`; }
  return o;
}
function plant(x, y, s = 1) { return `<g transform="translate(${x} ${y}) scale(${s})"><path d="M0 -60 Q-60 -110 -80 -200 Q-20 -150 0 -60Z M0 -60 Q50 -140 110 -170 Q70 -90 0 -60Z M0 -60 Q-10 -150 20 -230 Q40 -140 0 -60Z" fill="#3fa66b" ${st(5)}/><path d="M-46 -64 L46 -64 L36 0 L-36 0Z" fill="#c8745a" ${st(5)}/></g>`; }
// sheet of paper w/ fake text lines
function paper(x, y, w, h, rot = 0, lines = 6, o = {}) {
  let l = ''; for (let i = 0; i < lines; i++) { const ww = w * (0.6 + 0.3 * Math.abs(Math.sin(i * 3.1 + (o.seed || 0)))); l += `<path d="M${-w / 2 + 22} ${-h / 2 + 60 + i * 26} h${ww - 30}" stroke="#aab" stroke-width="7" stroke-linecap="round" opacity=".8"/>`; }
  return `<g transform="translate(${x} ${y}) rotate(${rot})">${RR(-w / 2, -h / 2, w, h, 6, '#fff', 5)}${o.title ? T(-w / 2 + 20, -h / 2 + 34, o.title, o.tsize || 16, '#333', { weight: 700 }) : ''}${o.noLines ? '' : l}${o.extra || ''}</g>`;
}
// laptop facing viewer. screen interior = (x+12, y+12) .. size (w-24, h-24). open 0..1 (lid foreshortening)
function laptop(x, y, w, h, open, inner, o = {}) {
  const hh = Math.max(4, h * open), ty = y + h - hh;
  return `<g>
    <path d="M${x - 40} ${y + h + 6} L${x + w + 40} ${y + h + 6} L${x + w + 70} ${y + h + 56} L${x - 70} ${y + h + 56}Z" fill="#cfd5e0" ${st()}/><path d="M${x + w / 2 - 60} ${y + h + 40} h120" stroke="#9aa3b5" stroke-width="6" stroke-linecap="round"/>
    <rect x="${x}" y="${ty}" width="${w}" height="${hh}" rx="18" fill="#2b2f3f" ${st()}/>
    ${open > 0.15 ? `<svg x="${x + 12}" y="${ty + 12}" width="${w - 24}" height="${hh - 24}" viewBox="0 0 ${w - 24} ${h - 24}" preserveAspectRatio="none" overflow="hidden"><rect width="${w - 24}" height="${h - 24}" fill="#bfe4ff"/>${inner}</svg>` : ''}
  </g>`;
}
// seven-segment glyph. x,y top-left, size scale
function seg7(ch, x, y, s, col, off = '#3a0d12') {
  const m = { '0': 'abcdef', '1': 'bc', '2': 'abdeg', '3': 'abcdg', '4': 'bcfg', '5': 'acdfg', '6': 'acdefg', '7': 'abc', '8': 'abcdefg', '9': 'abcdfg' }[ch] || '';
  const P = { a: [8, 0, 44, 10], b: [52, 8, 10, 44], c: [52, 62, 10, 44], d: [8, 106, 44, 10], e: [0, 62, 10, 44], f: [0, 8, 10, 44], g: [8, 53, 44, 10] };
  return Object.keys(P).map(k => `<rect x="${x + P[k][0] * s}" y="${y + P[k][1] * s}" width="${P[k][2] * s}" height="${P[k][3] * s}" rx="${3 * s}" fill="${m.includes(k) ? col : off}"/>`).join('');
}
function vignette(op) { return `<defs><radialGradient id="vg" cx="50%" cy="50%" r="75%"><stop offset="55%" stop-color="#000" stop-opacity="0"/><stop offset="100%" stop-color="#000" stop-opacity="1"/></radialGradient></defs><rect width="1080" height="1920" fill="url(#vg)" opacity="${op}"/>`; }
// chat text measuring (deterministic, same font as render)
const _cv = document.createElement('canvas').getContext('2d');
function measure(s, size, weight = 800) { _cv.font = `${weight} ${size}px Inter, sans-serif`; return _cv.measureText(s).width; }
function wrap(s, size, maxW, weight = 800) {
  const words = s.split(' '), lines = []; let cur = '';
  for (const w of words) { const t2 = cur ? cur + ' ' + w : w; if (measure(t2, size, weight) > maxW && cur) { lines.push(cur); cur = w; } else cur = t2; }
  if (cur) lines.push(cur); return lines;
}
