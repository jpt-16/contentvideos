// Video 2 props: textured planes (essay paper with red grade, framed cousin certificate, CONFISCATED stamp)
function texPlane(w,h){const g=Grp();g.add(N3(G3.rbox(w,h,.004,.01),Mat('#f5f0e8',{ow:3}),[0,0,0]));g.sm=Mat('#ffffff',{unlit:1,outline:0});g.add(N3(G3.plane(),g.sm,[0,0,.0165],null,[w,h,1]));return g}
const FF="font-family:Inter,'Inter Display','DejaVu Sans',sans-serif;font-weight:800";
function paperSvg(){let s='<rect width="300" height="420" fill="#fffdf6"/><rect x="0" y="0" width="300" height="46" fill="#f3efe2"/>';
 s+=`<text x="20" y="32" font-size="22" fill="#1d1d2b" style="${FF}">My Essay</text>`;
 for(let i=0;i<9;i++)s+=`<rect x="22" y="${70+i*22}" width="${i%3==2?150:256}" height="7" rx="3" fill="#cfd4dd"/>`;
 s+='<path d="M24 100 q40 -10 80 4 M150 146 q30 -12 70 2 M40 210 q50 -8 90 6" stroke="#e5484d" stroke-width="4" fill="none" stroke-linecap="round"/>';
 s+=`<g transform="translate(212,318) rotate(-12)"><circle r="62" fill="none" stroke="#e5484d" stroke-width="9"/><text y="26" font-size="76" fill="#e5484d" text-anchor="middle" style="${FF}">D+</text></g>`;
 s+=`<text x="26" y="396" font-size="24" fill="#e5484d" style="${FF}">See me!!</text>`;return s}
function frameSvg(){let s='<rect width="300" height="380" fill="#fff7d6"/><rect x="10" y="10" width="280" height="360" fill="none" stroke="#d9a520" stroke-width="10"/>';
 s+=`<circle cx="150" cy="100" r="46" fill="#d9a07a"/><circle cx="134" cy="94" r="7" fill="#1d1d2b"/><circle cx="166" cy="94" r="7" fill="#1d1d2b"/><path d="M130 118 q20 22 40 0" stroke="#1d1d2b" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M104 76 q46 -52 92 0 q-46 -20 -92 0z" fill="#2a2335"/>`;
 s+=`<text x="150" y="226" font-size="56" fill="#16a34a" text-anchor="middle" style="${FF}">A+ A+</text><text x="150" y="290" font-size="56" fill="#16a34a" text-anchor="middle" style="${FF}">A+ A+</text>`;
 s+=`<polygon points="150,310 158,334 184,334 163,349 171,372 150,358 129,372 137,349 116,334 142,334" fill="#f2c94c" stroke="#d9a520" stroke-width="3"/>`;return s}
function stampSvg(){return `<rect width="400" height="130" fill="#fff"/><rect x="8" y="8" width="384" height="114" rx="14" fill="none" stroke="#e5484d" stroke-width="10"/><text x="200" y="86" font-size="58" fill="#e5484d" text-anchor="middle" style="${FF}">CONFISCATED</text>`}
function lockSvg(){return `<rect width="320" height="660" fill="#2d2a55"/><text x="160" y="190" font-size="70" fill="#fff" text-anchor="middle" style="${FF}">12:07</text><rect x="30" y="300" width="260" height="60" rx="18" fill="#ffffff22"/><rect x="30" y="380" width="260" height="60" rx="18" fill="#ffffff22"/>`}
