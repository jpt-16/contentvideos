// MOCK UI - replace with real Carnile screenshot
// Isolated component: draws the "Ask Carnile" panel (modelled on the real carnile.com panel, see
// references/carnile_panel_reference.jpg) into a 2D canvas that is used as a laptop-screen texture.
// Carnile only ASKS questions. There is deliberately no control that writes anything for the user.
// st = { items:[{label,text,vis,mine}], dots:0|1, dotsT, typed:'', sendOn:bool, inset: canvas|null, insetVis:0..1, chips:true, pop }
export const CW = 1280, CH = 800;
function orb(c, x, y, r) {
  const g = c.createRadialGradient(x - r * 0.3, y - r * 0.35, r * 0.1, x, y, r); g.addColorStop(0, '#8fbaff'); g.addColorStop(0.55, '#3d86f5'); g.addColorStop(1, '#2a6be0');
  c.fillStyle = g; c.beginPath(); c.arc(x, y, r, 0, 7); c.fill();
}
function rr(c, x, y, w, h, r) { c.beginPath(); c.roundRect(x, y, w, h, r); }
function wrapText(c, s, maxW) { const w = s.split(' '), L = []; let cur = ''; for (const a of w) { const t = cur ? cur + ' ' + a : a; if (c.measureText(t).width > maxW && cur) { L.push(cur); cur = a; } else cur = t; } if (cur) L.push(cur); return L; }
export function drawCarnile(c, st) {
  const F = '"Inter","Helvetica Neue",Arial,sans-serif';
  c.clearRect(0, 0, CW, CH);
  c.fillStyle = '#f4f5f8'; c.fillRect(0, 0, CW, 92); c.fillStyle = '#dcdde3'; c.fillRect(0, 92, CW, 2);
  orb(c, 52, 46, 20);
  c.font = `500 26px ${F}`; c.textBaseline = 'middle';
  [['Marketing …  ⌄', 100, 250], ['Chat', 370, 76], ['Ask Carnile', 466, 200]].forEach(a => { c.fillStyle = '#fff'; rr(c, a[1], 16, a[2], 60, 30); c.fill(); c.fillStyle = '#222'; c.fillText(a[0], a[1] + 22, 47); });
  c.fillStyle = '#d9d9de'; c.fillRect(0, 94, CW, CH - 94); c.fillStyle = '#c6c6cc'; rr(c, 40, 140, 300, 24, 12); c.fill(); rr(c, 40, 190, 240, 24, 12); c.fill(); rr(c, 40, 240, 280, 24, 12); c.fill();
  c.fillStyle = '#9a9aa3'; c.font = `500 34px ${F}`; c.fillText('Start', 40, 330);
  const px = 380, pw = CW - px, sc = st.pop === undefined ? 1 : st.pop;
  if (sc > 0.01) {
  c.save(); c.translate(px + pw, 94 + (CH - 94) / 2); c.scale(sc, sc); c.translate(-(px + pw), -(94 + (CH - 94) / 2));
  c.fillStyle = '#fdfdfe'; c.fillRect(px, 94, pw, CH - 94);
  c.shadowColor = 'rgba(0,0,0,.15)'; c.shadowBlur = 24; c.fillRect(px, 94, 2, CH - 94); c.shadowBlur = 0;
  orb(c, px + 60, 160, 24); c.fillStyle = '#1f1f26'; c.font = `500 30px ${F}`; c.fillText('Ask Carnile', px + 104, 148);
  c.fillStyle = '#7b7b86'; c.font = `400 24px ${F}`; c.fillText('Find your way in', px + 104, 184);
  c.strokeStyle = '#6b6b75'; c.lineWidth = 3; c.beginPath(); c.moveTo(CW - 70, 146); c.lineTo(CW - 46, 170); c.moveTo(CW - 46, 146); c.lineTo(CW - 70, 170); c.stroke();
  c.fillStyle = '#e2e2e8'; c.fillRect(px, 214, pw, 2);
  let y = 262; const bx = px + 44, maxW = pw - 90;
  for (const it of (st.items || [])) {
    const v = it.vis === undefined ? 1 : it.vis; if (v <= 0) continue;
    c.font = `400 34px ${F}`; const L = wrapText(c, it.text, maxW);
    c.save(); c.globalAlpha = Math.min(1, v); const s2 = 0.92 + 0.08 * Math.min(v, 1); c.translate(bx, y + 20); c.scale(s2, s2); c.translate(-bx, -(y + 20));
    c.fillStyle = '#8a8a94'; c.font = `400 22px ${F}`; c.fillText(it.label, bx, y);
    c.fillStyle = it.mine ? '#1f1f26' : '#6b6b75'; c.font = `400 34px ${F}`; L.forEach((l, i) => c.fillText(l, bx, y + 52 + i * 46)); c.restore();
    y += 52 + L.length * 46 + 26;
  }
  if (st.dots) {
    c.fillStyle = '#8a8a94'; c.font = `400 22px ${F}`; c.fillText('Carnile is thinking', bx, y);
    for (let i = 0; i < 3; i++) { c.fillStyle = '#9aa0ad'; c.beginPath(); c.arc(bx + 18 + i * 34, y + 52 - Math.max(0, Math.sin(st.dotsT * 9 - i * 0.9)) * 10, 9, 0, 7); c.fill(); }
  }
  c.fillStyle = '#e2e2e8'; c.fillRect(px, 560, pw, 2);
  if (st.chips !== false) [['I don’t know yet', 584], ['Show me what you mean', 634]].forEach(a => { c.font = `400 26px ${F}`; const w = c.measureText(a[0]).width + 50; c.fillStyle = '#efeff4'; rr(c, bx, a[1], w, 44, 22); c.fill(); c.fillStyle = '#222'; c.fillText(a[0], bx + 25, a[1] + 23); });
  c.fillStyle = '#efeff4'; rr(c, bx, 700, pw - 90, 66, 33); c.fill();
  c.font = `400 26px ${F}`; if (st.typed) { c.fillStyle = '#1f1f26'; c.fillText(st.typed + (Math.floor((st.dotsT || 0) * 3) % 2 ? '|' : ''), bx + 26, 734); } else { c.fillStyle = '#8a8a94'; c.fillText('Answer, or ask anything about the page', bx + 26, 734); }
  c.fillStyle = st.sendOn ? '#3d86f5' : '#a9c8f5'; c.beginPath(); c.arc(CW - 80, 733, 25, 0, 7); c.fill();
  c.strokeStyle = '#fff'; c.lineWidth = 4; c.lineCap = 'round'; c.beginPath(); c.moveTo(CW - 92, 733); c.lineTo(CW - 68, 733); c.moveTo(CW - 77, 722); c.lineTo(CW - 67, 733); c.lineTo(CW - 77, 744); c.stroke();
  c.restore();
  }
  if (st.inset && (st.insetVis ?? 1) > 0) { const r = 92 * (st.insetVis ?? 1); c.save(); c.beginPath(); c.arc(130, 440, r, 0, 7); c.clip(); c.drawImage(st.inset, 130 - r, 440 - r, r * 2, r * 2); c.restore(); c.strokeStyle = '#fff'; c.lineWidth = 8; c.beginPath(); c.arc(130, 440, r, 0, 7); c.stroke(); }
}
