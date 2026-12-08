// Characters drawn as inline SVG, local coords 400 x 520 (chest-up). Same proportions in every shot.
const OL = '#1d1d2b', SW = 6;
const SKIN = { dylan: '#b9855a', jason: '#e0b48a', counselor: '#c98e68', grandma: '#e6c29e' };
const HAIRC = { dylan: '#3b2417', jason: '#14141c', counselor: '#7a6a62', grandma: '#cfcfd8' };
const st = (w = SW) => `stroke="${OL}" stroke-width="${w}" stroke-linejoin="round" stroke-linecap="round"`;

function hands(who, p, sk) {
  const ph = p.phase, out = [];
  const hand = (x, y, w = 74, h = 44) => `<rect x="${x - w / 2}" y="${y - h / 2}" width="${w}" height="${h}" rx="20" fill="${sk}" ${st()}/>`;
  if (p.pose === 'type') {
    out.push(hand(125, 488 + Math.sin(ph * 6.28) * 7), hand(275, 488 + Math.sin(ph * 6.28 + 2.4) * 7));
  } else if (p.pose === 'thumb') {
    out.push(`<g transform="translate(318 392)"><rect x="-34" y="-30" width="68" height="64" rx="26" fill="${sk}" ${st()}/><rect x="-14" y="-82" width="28" height="64" rx="14" fill="${sk}" ${st()}/><path d="M-30 -8 H30 M-30 10 H30" ${st(4)} fill="none"/></g>`);
  } else if (p.pose === 'chin') {
    out.push(`<g transform="translate(262 292)"><rect x="-30" y="-26" width="60" height="62" rx="26" fill="${sk}" ${st()}/><rect x="-9" y="-70" width="18" height="52" rx="9" fill="${sk}" ${st()} transform="rotate(-18 0 -20)"/></g>`);
  } else if (p.pose === 'fists') {
    out.push(`<g><rect x="100" y="430" width="92" height="64" rx="30" fill="${sk}" ${st()}/><rect x="208" y="430" width="92" height="64" rx="30" fill="${sk}" ${st()}/></g>`);
  } else if (p.pose === 'shrug') {
    out.push(`<g transform="translate(86 405) rotate(-20)"><rect x="-32" y="-34" width="64" height="68" rx="26" fill="${sk}" ${st()}/></g><g transform="translate(314 405) rotate(20)"><rect x="-32" y="-34" width="64" height="68" rx="26" fill="${sk}" ${st()}/></g>`);
  } else if (p.pose === 'holding') {   // both hands raised to hold a page
    out.push(`<circle cx="95" cy="470" r="26" fill="${sk}" ${st()}/><circle cx="305" cy="470" r="26" fill="${sk}" ${st()}/>`);
  } else if (p.pose === 'cheeks') {
    out.push(`<circle cx="88" cy="215" r="30" fill="${sk}" ${st()}/><circle cx="312" cy="215" r="30" fill="${sk}" ${st()}/>`);
  } else if (p.pose === 'towel') {
    out.push(`<g transform="translate(330 330) rotate(${Math.sin(ph * 6.28 * 2) * 25})"><circle cx="0" cy="0" r="26" fill="${sk}" ${st()}/><path d="M-8 -20 L-40 -110 L30 -120 L18 -18Z" fill="#fff" ${st(5)}/><path d="M-30 -80 H22" stroke="#e5484d" stroke-width="8"/></g>`);
  }
  return out.join('');
}

function charSVG(who, p) {
  p = Object.assign({ blink: 0, bob: 0, breath: 1, mouth: 0, smile: 0.3, browL: 0, browR: 0, lid: 0, lx: 0, ly: 0, tilt: 0, turn: 0, bags: 0, sweat: 0,
    pose: 'none', phase: 0, spikes: 0, redEyes: 0, headphones: 0, apron: 0, shoulder: 0, skew: 0, headX: 0, headY: 0, puff: 0, closed: 0, blank: 0 }, p);
  const u = 'c' + (__uid++), sk = SKIN[who], hc = HAIRC[who];
  const cl = {
    dylan: `<path d="M40 520 L40 420 Q40 345 130 330 L270 330 Q360 345 360 420 L360 520Z" fill="#1f2f5c" ${st()}/>
      <path d="M98 340 Q200 420 302 340 Q312 322 288 318 L112 318 Q88 322 98 340Z" fill="#2c4182" ${st()}/>
      <path d="M170 392 L164 462 M232 392 L238 462" stroke="#f2f2f2" stroke-width="7" stroke-linecap="round"/>`,
    jason: `<path d="M40 520 L40 420 Q40 345 130 330 L270 330 Q360 345 360 420 L360 520Z" fill="#e3a92b" ${st()}/>
      <path d="M146 328 Q200 384 254 328 L254 346 Q200 410 146 346Z" fill="#c98f17" ${st()}/>
      <path d="M70 400 V520 M330 400 V520" stroke="#c98f17" stroke-width="5" opacity=".5"/>`,
    counselor: `<path d="M40 520 L40 420 Q40 345 130 330 L270 330 Q360 345 360 420 L360 520Z" fill="#3d8361" ${st()}/>
      <path d="M142 330 L200 450 L258 330Z" fill="#fff" ${st()}/><path d="M142 330 L190 468 L168 340Z M258 330 L210 468 L232 340Z" fill="#2f6b4e" ${st(5)}/>
      <path d="M168 334 L196 480 M232 334 L204 480" stroke="#2b3a67" stroke-width="6" fill="none"/>
      <rect x="176" y="478" width="48" height="36" rx="5" fill="#fff" ${st(4)}/><rect x="184" y="486" width="14" height="14" fill="#c98e68"/><path d="M204 490 H218 M204 500 H216" stroke="#555" stroke-width="3"/>`,
    grandma: `<path d="M40 520 L40 420 Q40 345 130 330 L270 330 Q360 345 360 420 L360 520Z" fill="#e88aa0" ${st()}/>
      <path d="M150 328 Q200 372 250 328 L250 342 Q200 392 150 342Z" fill="#fff" ${st()}/>
      ${[[90, 430], [150, 470], [230, 440], [300, 480], [110, 500], [200, 505], [320, 410], [70, 380]].map(a => `<circle cx="${a[0]}" cy="${a[1]}" r="9" fill="#fff6a8"/><circle cx="${a[0]}" cy="${a[1]}" r="3.5" fill="#e5484d"/>`).join('')}`,
  }[who];
  const apron = p.apron ? `<path d="M120 345 L280 345 L310 520 L90 520Z" fill="#f7f4ea" ${st()}/><path d="M120 345 L170 328 M280 345 L230 328" ${st(5)} fill="none"/><rect x="150" y="430" width="100" height="56" rx="10" fill="#f4b942" opacity=".85" ${st(4)}/>` : '';

  // hair
  const sp = p.spikes;
  const extra = [];
  for (let i = 0; i < sp; i++) { const x = 120 + i * 62 + 12, h = 40 + (i % 2) * 12; extra.push(`<path d="M${x} 112 L${x + 14 + i * 5} ${112 - h} L${x + 38} 110Z" fill="${hc}" ${st(5)}/>`); }
  const hairFront = {
    dylan: `<path d="M97 195 Q84 80 200 70 Q318 80 303 195 Q290 150 252 140 Q222 168 190 138 Q150 166 112 150 Q104 168 97 195Z" fill="${hc}" ${st()}/>
      <path d="M108 100 L96 58 L146 88Z M160 82 L156 38 L204 76Z M222 76 L248 34 L268 90Z M270 96 L316 62 L304 124Z M96 150 L66 118 L112 118Z" fill="${hc}" ${st(5)}/>` + extra.join(''),
    jason: `<path d="M99 190 Q88 82 200 74 Q312 82 301 190 Q294 142 258 128 Q214 112 168 126 Q110 140 99 190Z" fill="${hc}" ${st()}/>
      <path d="M150 118 Q200 96 262 124" stroke="#3a3a4d" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>`,
    counselor: `<path d="M96 200 Q86 82 200 72 Q316 82 304 200 Q296 138 240 122 Q190 140 150 118 Q104 140 96 200Z" fill="${hc}" ${st()}/>`,
    grandma: `<path d="M97 195 Q86 84 200 76 Q316 84 303 195 Q288 150 200 126 Q112 150 97 195Z" fill="${hc}" ${st()}/>`,
  }[who];
  const hairBack = {
    dylan: '',
    jason: '',
    counselor: `<path d="M88 215 Q80 70 200 64 Q320 70 312 215 L318 290 Q250 306 200 296 Q150 306 82 290Z" fill="${hc}" ${st()}/>`,
    grandma: `<circle cx="200" cy="62" r="42" fill="${hc}" ${st()}/><circle cx="200" cy="62" r="20" fill="none" stroke="#a9a9b4" stroke-width="4"/>`,
  }[who];
  const hairCol = hc;

  // eyes
  const eye = (x, side) => {
    const bl = p.closed ? 1 : p.blink, ry = 29 * (1 - bl), tx = x + p.turn * 26;
    if (bl > 0.88) return `<path d="M${tx - 24} 200 Q${tx} ${200 + 8 + p.smile * -6} ${tx + 24} 200" fill="none" ${st(5)}/>`;
    const topY = 200 - ry, lidY = topY + p.lid * ry * 2;
    return `<clipPath id="${u}e${side}"><ellipse cx="${tx}" cy="200" rx="25" ry="${ry}"/></clipPath>
      <ellipse cx="${tx}" cy="200" rx="25" ry="${ry}" fill="${p.redEyes ? '#ffd9d6' : '#fff'}"/>
      <g clip-path="url(#${u}e${side})"><circle cx="${tx + p.lx * 11}" cy="${200 + p.ly * 9}" r="12" fill="#2a1a14"/><circle cx="${tx + p.lx * 11 + 4}" cy="${200 + p.ly * 9 - 4}" r="4" fill="#fff"/>
      ${p.lid > 0 ? `<rect x="${tx - 30}" y="${topY - 4}" width="60" height="${lidY - topY + 4}" fill="${sk}"/><path d="M${tx - 26} ${lidY} H${tx + 26}" ${st(4)}/>` : ''}</g>
      <ellipse cx="${tx}" cy="200" rx="25" ry="${ry}" fill="none" ${st(5)}/>
      ${p.redEyes ? `<ellipse cx="${tx}" cy="200" rx="29" ry="${ry + 4}" fill="none" stroke="#d94a4a" stroke-width="4" opacity="${p.redEyes}"/>` : ''}`;
  };
  const brow = (x, r, side) => {
    const tx = x + p.turn * 26, yc = 150 - 18 * r, inner = r > 0 ? -7 * r : 15 * -r;
    const ox = side === 'L' ? tx - 26 : tx + 26, ix = side === 'L' ? tx + 22 : tx - 22;
    return `<path d="M${ox} ${yc + (r > 0 ? 0 : 0)} L${ix} ${yc + inner}" stroke="${who === 'counselor' || who === 'grandma' ? '#5e514b' : hairCol}" stroke-width="9" stroke-linecap="round"/>`;
  };
  const bags = p.bags > 0 ? [158, 242].map(x => `<path d="M${x - 24 + p.turn * 26} 232 Q${x + p.turn * 26} ${244 + 3} ${x + 24 + p.turn * 26} 232" fill="none" stroke="#4a2f4f" stroke-width="${5 + p.bags * 5}" stroke-linecap="round" opacity="${0.25 + 0.6 * p.bags}"/>`).join('') : '';
  // mouth
  const mx = 200 + p.turn * 18, my = 266, w = 38 + p.smile * 8, s = p.smile, o = p.mouth, sk2 = p.skew;
  let mouth;
  if (o > 0.04) {
    const dn = my + o * 40 + Math.max(s, 0) * 8;
    mouth = `<path d="M${mx - w} ${my - s * 8 - sk2} Q${mx} ${my - s * 4} ${mx + w} ${my - s * 8 + sk2} Q${mx} ${dn + 18} ${mx - w} ${my - s * 8 - sk2}Z" fill="#7a2a33" ${st(5)}/>
      ${o > .35 ? `<path d="M${mx - w * .6} ${my + o * 24 + 8} Q${mx} ${my + o * 30 + 14} ${mx + w * .6} ${my + o * 24 + 8}" fill="#e8737a" stroke="none"/>` : ''}`;
  } else {
    mouth = `<path d="M${mx - w} ${my - s * 9 - sk2} Q${mx} ${my + s * 22} ${mx + w} ${my - s * 9 + sk2}" fill="none" ${st(6)}/>`;
  }
  if (p.puff) mouth += `<g opacity="${1 - p.puff * 0.8}" transform="translate(${mx + 70 + p.puff * 70} ${my + 14 - p.puff * 20}) scale(${0.6 + p.puff})"><circle r="16" fill="#fff" ${st(3)}/><circle cx="22" cy="-8" r="12" fill="#fff" ${st(3)}/><circle cx="8" cy="-18" r="11" fill="#fff" ${st(3)}/></g>`;
  const glasses = who === 'counselor' ? `<g fill="none" ${st(5)}><circle cx="${158 + p.turn * 26}" cy="202" r="40"/><circle cx="${242 + p.turn * 26}" cy="202" r="40"/><path d="M${198 + p.turn * 26} 200 H${202 + p.turn * 26} M${118 + p.turn * 26} 196 L98 188 M${282 + p.turn * 26} 196 L302 188"/></g>` : '';
  const cheeks = who === 'grandma' ? `<circle cx="132" cy="246" r="16" fill="#f2a0a0" opacity=".55"/><circle cx="268" cy="246" r="16" fill="#f2a0a0" opacity=".55"/>` : '';
  const phones = p.headphones ? `<path d="M96 210 Q94 70 200 66 Q306 70 304 210" fill="none" stroke="#2b2b3a" stroke-width="12" stroke-linecap="round"/><rect x="72" y="190" width="34" height="62" rx="14" fill="#e5484d" ${st(5)}/><rect x="294" y="190" width="34" height="62" rx="14" fill="#e5484d" ${st(5)}/>` : '';
  const sweat = p.sweat ? `<path d="M${300 - 20} ${130 + p.sweat * 30} q-14 24 0 36 q14 -12 0 -36z" fill="#9fd8ff" ${st(4)} transform="translate(0 0)"/>` : '';
  const hx = p.headX, hy = p.bob + p.headY;
  const head = `<g transform="translate(${hx} ${hy}) rotate(${p.tilt} 200 340)">
      ${hairBack}
      <rect x="168" y="270" width="64" height="90" rx="20" fill="${sk}" ${st()}/>
      <circle cx="102" cy="206" r="19" fill="${sk}" ${st()}/><circle cx="298" cy="206" r="19" fill="${sk}" ${st()}/>
      <ellipse cx="200" cy="192" rx="100" ry="112" fill="${sk}" ${st()}/>
      ${cheeks}${bags}${eye(158, 'L')}${eye(242, 'R')}${brow(158, p.browL, 'L')}${brow(242, p.browR, 'R')}
      <path d="M${192 + p.turn * 22} 236 Q${200 + p.turn * 22} 246 ${210 + p.turn * 22} 236" fill="none" stroke="${OL}" stroke-width="4" stroke-linecap="round" opacity=".6"/>
      ${mouth}${glasses}${hairFront}${phones}${sweat}
    </g>`;
  const bodyT = `translate(${p.shoulder * 0} ${-p.shoulder * 14}) translate(200 520) scale(${p.breath}) translate(-200 -520)`;
  return `<g class="char-${who}"><g transform="${bodyT}">${cl}${apron}</g>${head}${hands(who, p, sk)}</g>`;
}
// mount-time idle: blink (seeded), head bob, breathing
function idle(t, seed, extra) {
  const bob = Math.sin(t * 2.1 + seed) * 2.2, breath = 1 + Math.sin(t * 2.4 + seed * 2) * 0.006 + 0.002;
  return Object.assign({ blink: E.blink(t, seed), bob, breath }, extra || {});
}
