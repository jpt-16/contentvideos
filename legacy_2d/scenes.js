// Reusable desk station: character peeking over a laptop whose screen faces the viewer (cartoon convention).
function deskStation(o) {
  const L = Object.assign({ x: 190, y: 930, w: 700, h: 380 }, o.laptop || {});
  const cx = o.cx || 540, top = o.top || 470, s = o.s || 1.1;
  const ch = charSVG(o.who, o.charP);
  const sp = o.deskCol || '#8a6a4a';
  return `<rect x="-1500" y="0" width="4000" height="1920" fill="${o.wall || '#f6efe6'}"/>
    ${o.back || ''}
    <g transform="translate(${cx + (o.dx || 0)} ${top + (o.dy || 0)}) rotate(${o.rot || 0}) scale(${s}) translate(-200 0)">${ch}</g>
    <rect x="${L.x - 300}" y="${L.y + L.h * 0.55}" width="${L.w + 600}" height="1100" fill="${sp}" ${st()}/>
    ${o.front || ''}
    ${laptop(L.x, L.y, L.w, L.h, o.open === undefined ? 1 : o.open, o.inner || '')}
    ${o.hands === false ? '' : `<g transform="translate(${L.x + L.w / 2} ${L.y + L.h + 34})">${[-90, 90].map((d, i) => `<rect x="${d - 44}" y="${-20 + Math.sin((o.typePhase || 0) * 6.28 + i * 2.4) * (o.typing ? 7 : 0)}" width="88" height="48" rx="22" fill="${SKIN[o.who]}" ${st()}/>`).join('')}</g>`}
    ${o.over || ''}`;
}
