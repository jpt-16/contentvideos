// MOCK UI - replace with real Carnile screenshot
// Isolated chat-window component. Swap carnileChat() for an <image> of a real screenshot later.
// state: { pop:0..1 scale, msgs:[{side:'l'|'r', text, vis:0..1 (pop), chars:n (optional, typing)}], dots: 0|1 (typing indicator, left), dotsT: seconds }
// Local size 820 x 540. Carnile only ASKS questions: there is deliberately no "write for me" control.
function carnileChat(s) {
  const W = 820, H = 540, TEAL = '#14b8a6';
  let y = 84, body = '';
  const bub = (m) => {
    const size = 27, maxW = 520, txt = m.chars === undefined ? m.text : m.text.slice(0, m.chars);
    const lines = wrap(m.text, size, maxW), w = Math.max(...lines.map(l => measure(l, size))) + 44, h = lines.length * 36 + 30;
    const shown = wrap(txt || ' ', size, maxW);
    const x = m.side === 'l' ? 26 : W - 26 - w, sc = m.vis === undefined ? 1 : m.vis;
    const fill = m.side === 'l' ? '#e8f7f5' : TEAL, col = m.side === 'l' ? '#14323a' : '#fff';
    const cx = m.side === 'l' ? x : x + w;
    const g = `<g transform="translate(${cx} ${y + h}) scale(${sc}) translate(${-cx} ${-(y + h)})"><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="22" fill="${fill}" stroke="${OL}" stroke-width="4"/>
      ${shown.map((l, i) => `<text x="${x + 22}" y="${y + 40 + i * 36}" font-size="${size}" fill="${col}">${esc(l)}</text>`).join('')}</g>`;
    y += h + 18; return sc > 0 ? g : '';
  };
  (s.msgs || []).forEach(m => { body += bub(m); });
  if (s.dots) {
    const x = 26, h = 56, w = 110;
    body += `<g><rect x="${x}" y="${y}" width="${w}" height="${h}" rx="26" fill="#e8f7f5" stroke="${OL}" stroke-width="4"/>${[0, 1, 2].map(i => `<circle cx="${x + 30 + i * 25}" cy="${y + 28 - Math.max(0, Math.sin(s.dotsT * 9 - i * 0.9)) * 9}" r="8" fill="#14323a"/>`).join('')}</g>`;
  }
  const sc = s.pop === undefined ? 1 : s.pop;
  return `<g transform="translate(${W / 2} ${H / 2}) scale(${sc}) translate(${-W / 2} ${-H / 2})"><clipPath id="chclip"><rect width="${W}" height="${H}" rx="26"/></clipPath>
    <rect width="${W}" height="${H}" rx="26" fill="#fff"/><g clip-path="url(#chclip)">${body}
    <rect width="${W}" height="68" fill="${TEAL}"/><circle cx="38" cy="34" r="9" fill="#bff5ee"/><text x="62" y="46" font-size="34" fill="#fff">Carnile</text>
    <rect y="${H - 70}" width="${W}" height="70" fill="#f3f6f8"/><rect x="22" y="${H - 54}" width="${W - 44}" height="40" rx="20" fill="#fff" stroke="#c9d3da" stroke-width="3"/><text x="44" y="${H - 26}" font-size="22" fill="#9aa8b2" font-weight="600">Type your answer…</text></g>
    <rect width="${W}" height="${H}" rx="26" fill="none" stroke="${OL}" stroke-width="6"/></g>`;
}
