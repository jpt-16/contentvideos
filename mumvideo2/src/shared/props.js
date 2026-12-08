// Shared props & room. Pure functions -> SVG strings (world coordinates, 1080x1920 frame at zoom 1).
const DESK_Y=1112; // desk top
const LAP={x:560,y:790,w:440,h:300}; // laptop screen rect
let _uid=0; const uid=()=> 'u'+(++_uid);
function roomBack(o={}){
 const {dark=.45,stars=true,moonY=430,winGlass='#1c1846',door=0,lightsOn=1}=o; // door: 0 closed .. 1 open
 let s='';
 s+=Rc(-900,-500,2900,1760,C.wall,0)+Rc(-900,1250,2900,1400,C.floor,0)+Rc(-900,1236,2900,22,'#c9bde6',0)+Ln(-900,1250,2000,1250,6);
 // wall stripes (flat decoration)
 for(let i=-6;i<14;i++)s+=Rc(i*150,-500,70,1740,'#d2cae9',0);
 // poster
 s+=Rc(-170,430,190,260,'#fff4d6',6,6)+Ci(-75,520,38,'#f2a2a2',4)+Rc(-150,590,150,16,'#14b8a6',0)+Rc(-150,620,100,12,'#14b8a6',0);
 // window
 s+=`<clipPath id="winclip"><rect x="120" y="330" width="580" height="500"/></clipPath>`;
 s+=Rc(100,310,620,540,'#fff',6,10)+`<g clip-path="url(#winclip)">`+Rc(120,330,580,500,winGlass,0);
 if(stars)for(let i=0;i<14;i++){const h1=E.hash(i+3),h2=E.hash(i+30);s+=Ci(140+h1*540,350+h2*300,2+h1*2.5,'#fff7c2',0,'opacity=".8"')}
 s+=Ci(560,moonY,44,'#fff1b0',0,'opacity=".95"')+Ci(574,moonY-8,40,winGlass,0)+(o.winInner||'')+`</g>`;
 s+=Ln(410,330,410,830,6)+Ln(120,580,700,580,6)+Rc(90,846,640,24,'#fff',6,6);
 // door (closed or ajar)
 const dx=830,dy=330,dw=220,dh=920;
 s+=Rc(dx-14,dy-14,dw+28,dh+14,'#a8764f',6);
 if(door>0){const ow=dw*Math.min(1,door);s+=Rc(dx,dy,ow,dh,'#f6dc86',0)+(o.doorInner||'')+Rc(dx+ow,dy,Math.max(dw-ow,2),dh,'#cf9d6e',6)+(ow<dw-30?Rc(dx+ow+10,dy+40,Math.max(dw-ow-20,0),300,'#c08b5c',4,6):'')}
 else s+=Rc(dx,dy,dw,dh,'#cf9d6e',6)+Rc(dx+24,dy+40,dw-48,300,'#c08b5c',4,6)+Rc(dx+24,dy+400,dw-48,440,'#c08b5c',4,6)+Ci(dx+34,dy+560,13,'#f2c94c',5);
 // wall clock above door
 s+=wallClock(940,220,o.clockT||0,o.clockHour||12);
 return s}
function nightOverlay(a){return `<rect x="-900" y="-500" width="2900" height="3000" fill="#14103a" opacity="${f2(a)}"/>`}
function wallClock(cx,cy,t,hr=12){
 const sec=t*6; // seconds hand: linear (clock hands may be linear)
 let s=Ci(cx,cy,72,'#fff',6)+Ci(cx,cy,64,'none',0);
 for(let i=0;i<12;i++){const a=i*Math.PI/6;s+=Ln(cx+Math.sin(a)*54,cy-Math.cos(a)*54,cx+Math.sin(a)*62,cy-Math.cos(a)*62,4)}
 s+=Ln(cx,cy,cx,cy-44,8)+Ln(cx,cy,cx+(hr===12?0:20),cy-34,8)+`<g transform="rotate(${f2(sec)} ${cx} ${cy})">${Ln(cx,cy+10,cx,cy-56,3,C.red)}</g>`+Ci(cx,cy,6,C.ink,0);
 return s}
function desk(o={}){
 let s=Rc(-200,DESK_Y,1500,36,'#d9a877',6,6)+Rc(-160,DESK_Y+36,1420,520,'#b98a62',6,0);
 s+=Rc(-120,DESK_Y+70,520,300,'#a77a54',5,8)+Rc(440,DESK_Y+70,520,300,'#a77a54',5,8)+Ci(140,DESK_Y+220,14,'#f2c94c',4)+Ci(700,DESK_Y+220,14,'#f2c94c',4);
 return s}
function chair(x,y){return Rc(x-130,y-250,260,300,'#2f7f86',6,40)+Rc(x-150,y+40,300,34,'#256b71',6,12)}
// docInner: svg in screen local coords. Screen rect LAP at (x,y).
function laptop(o={}){
 const {x=LAP.x,y=LAP.y,w=LAP.w,h=LAP.h,inner='',glow=1,scale=1}=o;
 const id=uid();
 let s='';
 if(glow>0)s+=`<ellipse cx="${x+w/2-60}" cy="${y+h/2+60}" rx="${w*.95}" ry="${h*1.15}" fill="${C.glow}" opacity="${f2(.28*glow)}"/>`;
 s+=Rc(x-14,y-14,w+28,h+28,'#3b3f55',6,16)+`<clipPath id="${id}"><rect x="0" y="0" width="${w}" height="${h}" rx="4"/></clipPath>`;
 s+=`<g clip-path="url(#${id})" transform="translate(${x},${y})">${inner}</g>`;
 s+=P(`M${x-50} ${y+h+14} L${x+w+50} ${y+h+14} L${x+w+30} ${y+h+40} L${x-30} ${y+h+40}Z`,'#8d92a8',6);
 return s}
function doodleLines(w,h,x0,y0,rows,seed=1,col='#b9bdd0'){ // blurry doodle lines, NOT text
 let s='';for(let r=0;r<rows;r++){const len=(.55+.45*E.hash(r+seed*9))*w;s+=Rc(x0,y0+r*h,len,h*.4,col,0,4)}return s}
function docScreen(o={}){
 const {w=LAP.w,h=LAP.h,title='Essay_FINAL_final.docx',paras=0,cursor=1,t=0}=o;
 let s=Rc(0,0,w,h,'#eef3fb',0)+Rc(0,0,w,34,'#2b579a',0)+Tx(14,24,0,17,'#fff','start')
 s=s.replace('</text>','');
 s=Rc(0,0,w,h,'#eef3fb',0)+Rc(0,0,w,36,'#3b6bb5',0)+Ci(18,18,6,'#ff6b6b',0)+Ci(36,18,6,'#ffd166',0)+Ci(54,18,6,'#6bd68a',0)+Tx(w/2+22,25,0,18,'#fff','middle').replace('></text>','>')+'';
 s=Rc(0,0,w,h,'#eef3fb',0)+Rc(0,0,w,36,'#3b6bb5',0)+Ci(18,18,6,'#ff6b6b',0)+Ci(36,18,6,'#ffd166',0)+Ci(54,18,6,'#6bd68a',0)+`<text x="${w/2+30}" y="25" font-size="18" fill="#fff" text-anchor="middle" style="font-family:Inter,sans-serif;font-weight:800">${title}</text>`;
 s+=Rc(36,50,w-72,h-60,'#fff',0)+Rc(60,70,w-120,16,'#d4d9e6',0,4);
 if(paras){s+=doodleLines(w-140,15,60,104,2,1)+(paras>1?doodleLines(w-140,15,60,150,3,2):'')+(paras>2?doodleLines(w-140,15,60,214,3,3):'')}
 else if(cursor&&Math.floor(t*2)%2===0)s+=Rc(62,106,3,22,'#333',0);
 return s}
function pillow(x,y,s=1,rot=0){return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,P('M-130 -40 Q-140 -80 -80 -76 Q0 -90 80 -76 Q140 -80 130 -40 Q146 0 130 40 Q140 80 80 76 Q0 90 -80 76 Q-140 80 -130 40 Q-146 0 -130 -40Z','#f48fb1',6)+P('M-70 -10 Q0 -30 70 -10',"none",4)+Ci(-110,-60,6,'#c2185b',0)+Ci(110,60,6,'#c2185b',0))}
const BOOKC=['#e4605a','#14b8a6','#f2c94c','#7c6fd6','#4aa3df'];
function book(x,y,s=1,rot=0,i=0){const c=BOOKC[i%5];return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,Rc(-70,-100,140,100,c,6,6)+Rc(-70,-100,22,100,'#0000001f',0)+Rc(-40,-80,90,26,'#fff7',0,4)+Rc(-40,-44,60,10,'#fff8',0,4)+Rc(-62,-8,124,8,'#fff',3,2))}
function questionMark(x,y,s,rot=0){return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,Tx(0,0,'?',110,C.red))}
function exclam(x,y,s){return G(`translate(${x},${y}) scale(${s})`,Tx(0,0,'!',120,C.red))}
function magnifier(x,y,s=1,rot=0,lens=''){return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,Ln(60,70,150,170,22,C.ink)+Ln(60,70,150,170,12,'#8a5a3a')+Ci(0,0,80,'#bfe4ff55',9)+Ci(0,0,80,'none',0)+lens+`<path d="M-50 -30 Q-30 -55 -2 -52" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" opacity=".9"/>`)}
function ventGrate(x,y,w,h,open=1,eyes=0){ // ceiling vent seen from below; open 0..1 slats
 let s=Rc(x-w/2,y-h/2,w,h,'#d9dbe6',6,10)+Rc(x-w/2+14,y-h/2+14,w-28,h-28,eyes>0?'#1b1530':'#9aa0b4',4,6);
 if(eyes>0){const e=Math.min(1,eyes);s+=El(x-w*.2,y,w*.12,h*.14*e,'#fff',4)+El(x+w*.2,y,w*.12,h*.14*e,'#fff',4)+Ci(x-w*.2,y,h*.07,C.ink,0)+Ci(x+w*.2,y,h*.07,C.ink,0);
  s+=`<g opacity="${e}"><ellipse cx="${x-w*.2}" cy="${y}" rx="${w*.17}" ry="${h*.2}" fill="#bfe4ff" fill-opacity=".25" stroke="${C.ink}" stroke-width="5"/><ellipse cx="${x+w*.2}" cy="${y}" rx="${w*.17}" ry="${h*.2}" fill="#bfe4ff" fill-opacity=".25" stroke="${C.ink}" stroke-width="5"/><path d="M${x-w*.3} ${y-h*.1} l${w*.08} ${-h*.06}" stroke="#fff" stroke-width="7" stroke-linecap="round"/></g>`}
 const n=6,sh=(h-28)/n;
 for(let i=0;i<n;i++){const hh=sh*(.95-.8*open*(eyes>0?1:0)); s+=Rc(x-w/2+10,y-h/2+14+i*sh+(sh-hh)/2,w-20,Math.max(hh,6)*(open>.5&&eyes>0?.4:1),'#c3c6d6',4,3)}
 return s}
function footprint(x,y,s=1,rot=0,glow=0){return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,P('M-34 -80 Q-46 -20 -30 70 Q0 96 30 70 Q46 -20 34 -80 Q0 -104 -34 -80Z','#6b4a32',5)+star(0,-6,22,'#3d2a1a')+`<g opacity=".5">${Ci(-14,-60,5,'#3d2a1a',0)+Ci(8,-52,4,'#3d2a1a',0)+Ci(14,-30,4,'#3d2a1a',0)}</g>`+(glow?`<path d="M-30 -60 Q-12 -80 14 -76" stroke="#fff" stroke-width="5" fill="none" opacity="${glow}"/>`:''))}
function lampBase(x,y,s=1,inner=''){const id=uid();return G(`translate(${x},${y}) scale(${s})`,`<clipPath id="${id}"><ellipse cx="0" cy="0" rx="200" ry="300"/></clipPath>`+Rc(-40,260,80,70,'#b9bdc9',6,6)+Rc(-90,320,180,26,'#8d92a8',6,12)+El(0,0,200,300,'#d4d8e4',6)+`<g clip-path="url(#${id})">${inner}</g>`+El(0,0,200,300,'none',6)+`<path d="M-150 -180 Q-170 -60 -150 60" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round" opacity=".7"/>`)}
function tvSet(x,y,w,h,inner,glow=1){const id=uid();return Rc(x-w/2-24,y-h/2-24,w+48,h+48,'#2b2d3c',6,22)+`<clipPath id="${id}"><rect x="0" y="0" width="${w}" height="${h}" rx="8"/></clipPath><g clip-path="url(#${id})" transform="translate(${x-w/2},${y-h/2})">${inner}</g>`+Rc(x-70,y+h/2+24,140,22,'#2b2d3c',6,6)+Rc(x-140,y+h/2+44,280,18,'#2b2d3c',6,8)}
function gear(cx,cy,r,rot,col='#14b8a6'){let p=[];const n=8;for(let i=0;i<n*2;i++){const a=i*Math.PI/n+rot*Math.PI/180,rr=i%2?r*.78:r;const a2=a+Math.PI/n*.9;p.push(f2(cx+Math.cos(a)*rr)+','+f2(cy+Math.sin(a)*rr))}return `<polygon points="${p.join(' ')}" fill="${col}" stroke="${C.ink}" stroke-width="4" stroke-linejoin="round"/>`+Ci(cx,cy,r*.34,'#fff',4)}
function sticky(x,y,col,rot,s=1,rows=3){return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,Rc(-60,-60,120,120,col,5,6)+doodleLines(90,9,-44,-40,rows,x,'#0003')+Rc(-60,-60,120,14,'#0000001a',0))}
function phone(x,y,w,h,inner,rot=0,s=1){const id=uid();return G(`translate(${x},${y}) rotate(${rot}) scale(${s})`,Rc(-w/2-14,-h/2-14,w+28,h+28,'#2b2d3c',6,44)+`<clipPath id="${id}"><rect x="0" y="0" width="${w}" height="${h}" rx="30"/></clipPath><g clip-path="url(#${id})" transform="translate(${-w/2},${-h/2})">${inner}</g>`)}
function pcloud(x,y,s,t){return ''}
