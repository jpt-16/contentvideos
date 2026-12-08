// Shared characters: LEO and MUM. Pure functions -> SVG strings. Same proportions in every shot.
const C={ink:'#1d1d2b',leoSkin:'#c68a5e',mumSkin:'#d99a73',coral:'#e4605a',red:'#e5484d',teal:'#14b8a6',
 wall:'#d9d2f0',floor:'#e9dcc3',glow:'#bfe4ff',hall:'#fbe9a8',leoShirt:'#9ca3b5',jeans:'#3f4a78',hairL:'#1a1a24',hairM:'#3b2a2a',star:'#f6d44a'};
const f2=n=>Math.round(n*100)/100;
const P=(d,fill,sw=6,ex='')=>`<path d="${d}" fill="${fill}" stroke="${sw?C.ink:'none'}" stroke-width="${sw}" stroke-linejoin="round" stroke-linecap="round" ${ex}/>`;
const El=(cx,cy,rx,ry,fill,sw=6,ex='')=>`<ellipse cx="${f2(cx)}" cy="${f2(cy)}" rx="${f2(rx)}" ry="${f2(Math.max(ry,.2))}" fill="${fill}" stroke="${sw?C.ink:'none'}" stroke-width="${sw}" ${ex}/>`;
const Ci=(cx,cy,r,fill,sw=6,ex='')=>El(cx,cy,r,r,fill,sw,ex);
const Rc=(x,y,w,h,fill,sw=6,r=0,ex='')=>`<rect x="${f2(x)}" y="${f2(y)}" width="${f2(w)}" height="${f2(h)}" rx="${r}" fill="${fill}" stroke="${sw?C.ink:'none'}" stroke-width="${sw}" stroke-linejoin="round" ${ex}/>`;
const Ln=(x1,y1,x2,y2,w=6,col=C.ink,ex='')=>`<line x1="${f2(x1)}" y1="${f2(y1)}" x2="${f2(x2)}" y2="${f2(y2)}" stroke="${col}" stroke-width="${w}" stroke-linecap="round" ${ex}/>`;
const Tx=(x,y,s,size,fill='#1d1d2b',anchor='middle',ex='')=>`<text x="${f2(x)}" y="${f2(y)}" font-size="${size}" fill="${fill}" text-anchor="${anchor}" style="font-family:Inter,'Inter Display','DejaVu Sans',sans-serif;font-weight:800" ${ex}>${s}</text>`;
const G=(tr,inner,ex='')=>`<g transform="${tr}" ${ex}>${inner}</g>`;
const star=(cx,cy,r,fill)=>{let p=[];for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?r*.45:r;p.push(f2(cx+Math.cos(a)*rr)+','+f2(cy+Math.sin(a)*rr))}return `<polygon points="${p.join(' ')}" fill="${fill}" stroke="${C.ink}" stroke-width="3" stroke-linejoin="round"/>`};

// arm from shoulder (sx,sy) to hand (hx,hy); bend pushes elbow sideways; sleeve covers `frac` of the arm
function arm(sx,sy,hx,hy,bend,sleeve,skin,frac=.4,hand=true,sleeveEnd=false){
 const mx=(sx+hx)/2,my=(sy+hy)/2,dx=hx-sx,dy=hy-sy,L=Math.hypot(dx,dy)||1;
 const qx=mx+(-dy/L)*bend,qy=my+(dx/L)*bend;
 const d=`M${f2(sx)} ${f2(sy)} Q${f2(qx)} ${f2(qy)} ${f2(hx)} ${f2(hy)}`;
 const u=frac,ax=sx+(qx-sx)*u,ay=sy+(qy-sy)*u,ex=(1-u)*(1-u)*sx+2*u*(1-u)*qx+u*u*hx,ey=(1-u)*(1-u)*sy+2*u*(1-u)*qy+u*u*hy;
 const d2=`M${f2(sx)} ${f2(sy)} Q${f2(ax)} ${f2(ay)} ${f2(ex)} ${f2(ey)}`;
 let s=`<path d="${d}" fill="none" stroke="${C.ink}" stroke-width="44" stroke-linecap="round"/><path d="${d}" fill="none" stroke="${skin}" stroke-width="32" stroke-linecap="round"/>`;
 s+=`<path d="${d2}" fill="none" stroke="${C.ink}" stroke-width="48" stroke-linecap="round"/><path d="${d2}" fill="none" stroke="${sleeve}" stroke-width="36" stroke-linecap="round"/>`;
 if(hand)s+=Ci(hx,hy,21,skin,5);
 return s}

function sweatDrop(x,y,p,sz=1){ // p 0..1 grows then falls
 if(p<=0)return'';const g=Math.min(1,p*2.2),fall=Math.max(0,p-.45)*130,al=p>.9?(1-p)*10:1;
 return G(`translate(${f2(x)},${f2(y+fall)}) scale(${f2(sz*g)})`,`<path d="M0 -26 Q 17 2 14 14 Q 10 28 0 28 Q -10 28 -14 14 Q -17 2 0 -26Z" fill="#8fd3ff" stroke="${C.ink}" stroke-width="4"/><ellipse cx="-5" cy="10" rx="3" ry="6" fill="#fff" stroke="none"/>`,`opacity="${f2(al)}"`)}

// ---------------- LEO ----------------
// o: x,y(hip),s,seated,turn(-1..1),mouth(0..1),blink,lx,ly,brow(-1 worried..1 raised),smile(-1..1),sweat(0..1),sweat2,
// armL/armR [hx,hy] local hand targets, bendL/bendR, bob,breath,tilt,pencil,twitch,flip
function leo(o={}){
 const {x=0,y=0,s=1,seated=true,turn=0,mouth=0,blink=0,lx=0,ly=0,brow=-.4,smile=0,sweat=0,sweat2=0,
  armL=[-110,-10],armR=[110,-10],bendL=36,bendR=-36,bob=0,breath=0,tilt=0,pencil=0,twitch=0,flip=1,chin=0,glow=0,opacity=1,eyesWide=1}=o;
 const tx=turn*34,ex=(1-Math.abs(turn)*.1);
 let h='';
 if(!seated){ // legs
  h+=Rc(-70,-5,60,215,C.jeans,6,14)+Rc(10,-5,60,215,C.jeans,6,14)+El(-42,212,50,22,'#f4f4f6',6)+El(42,212,50,22,'#f4f4f6',6)+Ln(-82,216,-2,216,5,'#d12f3a')+Ln(2,216,82,216,5,'#d12f3a');
 }
 // arms behind torso if relaxed? draw arms after torso
 h+=G(`scale(1,${f2(1+breath*.012)})`,P('M-82 4 L-90 -188 Q-90 -222 -56 -226 L56 -226 Q90 -222 90 -188 L82 4Z',C.leoShirt,6)+star(0,-120,24,C.star));
 h+=Rc(-20,-252,40,40,C.leoSkin,5,8);
 h+=arm(-84,-196,armL[0],armL[1],bendL,C.leoShirt,C.leoSkin,.34)+arm(84,-196,armR[0],armR[1],bendR,C.leoShirt,C.leoSkin,.34);
 // head
 let hd='';
 hd+=Ci(-96,8,21,C.leoSkin,5)+Ci(96,8,21,C.leoSkin,5);
 hd+=El(0,0,96,100,C.leoSkin,6);
 // hair spikes
 let pts=[];const n=11;for(let i=0;i<=n*2;i++){const a=Math.PI*1.06+i*(Math.PI*.88/(n*2));const r=i%2?148:104;pts.push(f2(Math.cos(a)*r)+','+f2(Math.sin(a)*(r*1.02)-6))}
 hd+=`<polygon points="${pts.join(' ')}" fill="${C.hairL}" stroke="${C.ink}" stroke-width="6" stroke-linejoin="round"/>`;
 hd+=P('M-92 -34 Q-60 -62 -20 -50 Q 20 -70 56 -48 Q 80 -58 92 -34 L96 -60 Q 0 -120 -96 -60Z',C.hairL,0);
 // face
 let fc='';
 fc+=El(-52,28,17,11,'#e07a6a',0,'opacity=".35"')+El(52,28,17,11,'#e07a6a',0,'opacity=".35"');
 const eo=Math.max(.06,1-blink*.94)*eyesWide;
 for(const sx of[-1,1]){const cx=sx*40;
  fc+=El(cx,-6,25,30*eo,'#fff',5);
  if(eo>.3)fc+=Ci(cx+lx*8,-6+ly*8,12,C.ink,0)+Ci(cx+lx*8+4,-11+ly*8,4.5,'#fff',0);
  const by=-52-brow*10,tilt2=-brow*12*sx;
  fc+=`<path d="M${cx-24} ${f2(by+tilt2*(-.5)+6)} Q${cx} ${f2(by-8)} ${cx+24} ${f2(by-(sx>0?brow*-8:brow*-8)+(-tilt2*.5)+6)}" fill="none" stroke="${C.ink}" stroke-width="7" stroke-linecap="round"/>`;
 }
 fc+=Ln(0,14,-4,26,4,'#a86c45')+Ln(-4,26,5,27,4,'#a86c45');
 const mo=Math.min(1,mouth);
 if(mo>.05)fc+=El(0,58,13+mo*8,6+mo*17,'#7a2230',5)+`<ellipse cx="0" cy="${f2(58+mo*11)}" rx="${f2(9+mo*4)}" ry="${f2(3+mo*5)}" fill="#e8798a"/>`;
 else fc+=`<path d="M-17 ${54-smile*6} Q0 ${f2(58+smile*14)} 17 ${54-smile*6}" fill="none" stroke="${C.ink}" stroke-width="6" stroke-linecap="round"/>`+(smile>.6?`<path d="M-17 54 Q0 ${f2(58+smile*22)} 17 54Z" fill="#fff" stroke="${C.ink}" stroke-width="5"/>`:'');
 hd+=G(`translate(${f2(tx)},0) scale(${f2(ex)},1)`,fc);
 hd+=sweatDrop(70,-60,sweat,1.0)+sweatDrop(-72,-40,sweat2,.7);
 if(pencil)hd+=Rc(82,-26,78,12,'#f2c94c',4,3,'transform="rotate(-28 82 -20)"');
 h+=G(`translate(${f2(bob*0)},${f2(-312+bob)}) rotate(${f2(tilt+turn*4+twitch)})`,hd);
 return G(`translate(${f2(x)},${f2(y)}) scale(${f2(s*flip)},${f2(s)})`,h,`opacity="${opacity}"`)}

// ---------------- MUM ----------------
// extra: crossed(0/1), glint(0..1), slip(0..1) bun slip, sweat, scale slightly taller (1.08)
function mum(o={}){
 const {x=0,y=0,s=1,seated=false,turn=0,mouth=0,blink=0,lx=0,ly=0,brow=1,smile=0,sweat=0,crossed=0,glint=1,slip=0,
  armL=[-120,40],armR=[120,40],bendL=30,bendR=-30,bob=0,breath=0,tilt=0,flip=1,opacity=1,silhouette=0,eyesWide=1,glintPulse=0}=o;
 const tx=turn*30,ex=(1-Math.abs(turn)*.1);
 const col=silhouette?'#51467a':null;
 const skin=col||C.mumSkin,cardi=col||C.coral,shirt=col||'#ffffff',hair=col||C.hairM,skirt=col||'#3a3550';
 let h='';
 if(!seated){h+=P('M-84 0 L-100 250 L100 250 L84 0Z',skirt,6)+Rc(-62,250,44,30,skin,5,8)+Rc(18,250,44,30,skin,5,8)+El(-40,288,44,16,'#2a2335',5)+El(40,288,44,16,'#2a2335',5)}
 // torso (cardigan) 1.08 taller
 h+=G(`scale(1,${f2(1+breath*.012)})`,P('M-92 6 L-98 -208 Q-98 -246 -60 -250 L60 -250 Q98 -246 98 -208 L92 6Z',cardi,6)+P('M-34 -250 L0 -170 L34 -250Z',shirt,5)+(col?'':Ln(-26,-120,-26,0,5,'#c24a46')+Ln(26,-120,26,0,5,'#c24a46')+Ci(-26,-90,5,'#f4c9a0',3)+Ci(-26,-60,5,'#f4c9a0',3)));
 h+=Rc(-20,-276,40,44,skin,5,8);
 if(crossed){
  h+=arm(-94,-210,52,-118,34,cardi,skin,.72,false)+arm(94,-210,-52,-102,-34,cardi,skin,.72,false)+Ci(52,-118,19,skin,5)+Ci(-52,-102,19,skin,5);
 } else h+=arm(-94,-218,armL[0],armL[1],bendL,cardi,skin,.72)+arm(94,-218,armR[0],armR[1],bendR,cardi,skin,.72);
 // head
 let hd='';
 // bun and chopsticks behind head
 const bx=-slip*22,by=-118+slip*16;
 hd+=Ci(bx,by,46,hair,6);
 hd+=`<line x1="${f2(bx-26)}" y1="${f2(by+6)}" x2="${f2(bx+62)}" y2="${f2(by-62-slip*40)}" stroke="${C.ink}" stroke-width="12" stroke-linecap="round"/><line x1="${f2(bx-26)}" y1="${f2(by+6)}" x2="${f2(bx+62)}" y2="${f2(by-62-slip*40)}" stroke="${silhouette?col:'#f1d08a'}" stroke-width="6" stroke-linecap="round"/>`;
 hd+=`<line x1="${f2(bx+22)}" y1="${f2(by+10)}" x2="${f2(bx-70-slip*34)}" y2="${f2(by-52+slip*52)}" stroke="${C.ink}" stroke-width="12" stroke-linecap="round"/><line x1="${f2(bx+22)}" y1="${f2(by+10)}" x2="${f2(bx-70-slip*34)}" y2="${f2(by-52+slip*52)}" stroke="${silhouette?col:'#f1d08a'}" stroke-width="6" stroke-linecap="round"/>`;
 hd+=Ci(-90,10,18,skin,5)+Ci(90,10,18,skin,5);
 hd+=El(0,0,90,100,skin,6);
 hd+=P('M-92 -8 Q-96 -92 0 -98 Q96 -92 92 -8 Q70 -62 20 -66 Q-30 -40 -62 -16 Q-80 -8 -92 -8Z',hair,6);
 let fc='';
 if(!silhouette){
 fc+=El(-50,34,15,9,'#e07a6a',0,'opacity=".35"')+El(50,34,15,9,'#e07a6a',0,'opacity=".35"');
 const eo=Math.max(.08,1-blink*.92)*eyesWide;
 for(const sx of[-1,1]){const cx=sx*38;fc+=El(cx,0,13,16*eo,'#fff',4)+(eo>.3?Ci(cx+lx*5,ly*5,7,C.ink,0)+Ci(cx+lx*5+3,ly*5-4,2.6,'#fff',0):'')}
 // brows: left flat, right arched (always one eyebrow arched)
 fc+=`<path d="M-62 -30 Q-38 -36 -16 -30" fill="none" stroke="${C.ink}" stroke-width="7" stroke-linecap="round"/>`;
 fc+=`<path d="M16 ${-30-brow*6} Q38 ${-52-brow*12} 62 ${-34-brow*4}" fill="none" stroke="${C.ink}" stroke-width="7" stroke-linecap="round"/>`;
 // glasses
 const gl=`<ellipse cx="-38" cy="0" rx="30" ry="25" fill="#bfe4ff" fill-opacity=".25" stroke="${C.ink}" stroke-width="5"/><ellipse cx="38" cy="0" rx="30" ry="25" fill="#bfe4ff" fill-opacity=".25" stroke="${C.ink}" stroke-width="5"/>${Ln(-8,-4,8,-4,5)}`;
 fc+=gl;
 if(glint>0.02){const a=Math.min(1,glint*(1+glintPulse*.0));fc+=`<g opacity="${f2(a)}"><path d="M-54 -14 L-40 -20" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M22 -14 L36 -20" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M52 8 l8 -22 l8 22 l-22 -8z" fill="#fff" stroke="none" transform="translate(-4 -6) scale(${f2(.7+glintPulse*.6)})"/></g>`}
 fc+=Ln(0,20,-3,32,4,'#b87754')+Ln(-3,32,5,33,4,'#b87754');
 const mo=Math.min(1,mouth);
 if(mo>.05)fc+=El(0,62,13+mo*7,5+mo*15,'#7a2230',5);
 else fc+=`<path d="M-16 ${62-smile*5} Q0 ${f2(60+smile*14)} 16 ${62-smile*5}" fill="none" stroke="${C.ink}" stroke-width="6" stroke-linecap="round"/>`;
 } else { // silhouette: only glasses glint
  fc+=`<g opacity="${glint}"><path d="M-54 -10 L-40 -18" stroke="#fff" stroke-width="7" stroke-linecap="round"/><path d="M22 -10 L36 -18" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>`}
 hd+=G(`translate(${f2(tx)},0) scale(${f2(ex)},1)`,fc);
 hd+=sweatDrop(64,-72,sweat,.8);
 h+=G(`translate(0,${f2(-336+bob)}) rotate(${f2(tilt+turn*3)})`,hd);
 return G(`translate(${f2(x)},${f2(y)}) scale(${f2(s*flip)},${f2(s)})`,h,`opacity="${opacity}"`)}
