// Carnile panel redrawn from the real Carnile screenshot (references/carnile_real_ui.jpg)
// (references/carnile_real_ui.jpg). Local coords 0..W x 0..H (440x300) = laptop screen, panel docked on the right
// over a greyed page, exactly like the real side panel. Carnile only ASKS questions; no essay text, no CTA.
// Reply bubble styling is the one element not visible in the screenshot (assumption: light grey-lavender pill, right aligned).
const CARNILE={W:440,H:300,blue:'#3b82f6',orb1:'#7db4ff',orb2:'#2f6fe6',grey:'#6f6f78',chip:'#f0f0f5'};
function carnileChat(o={}){
 const {q1=0,typing=0,tt=0,reply='',replyPop=0,q2=0,showInput=1,qlines=null,req='',inp=''}=o;
 const dy=req?32:0;
 const W=CARNILE.W,H=CARNILE.H,PX=96,PW=W-PX;
 const F="font-family:Inter,'Inter Display','DejaVu Sans',sans-serif";
 const txt=(x,y,s,size,fill,anc='start',wt=500)=>`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anc}" style="${F};font-weight:${wt}">${s}</text>`;
 const orb=(cx,cy,r)=>`<circle cx="${cx}" cy="${cy}" r="${r}" fill="url(#cOrb)"/>`;
 let s=`<defs><radialGradient id="cOrb" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="${CARNILE.orb1}"/><stop offset="1" stop-color="${CARNILE.orb2}"/></radialGradient></defs>`;
 // greyed page behind the panel
 s+=`<rect x="0" y="0" width="${W}" height="${H}" fill="#fff"/><rect x="0" y="0" width="${PX+4}" height="${H}" fill="#d9d9de"/>`+txt(18,150,'Sta',16,'#9a9aa3');
 // panel
 s+=`<rect x="${PX}" y="0" width="${PW}" height="${H}" fill="#fcfcfd"/>`;
 s+=orb(PX+22,24,9)+txt(PX+40,22,'Ask Carnile',12,'#1c1c22',  'start',500)+txt(PX+40,36,'Find your way in',9.5,CARNILE.grey);
 s+=`<path d="M${W-22} 18 l10 10 M${W-12} 18 l-10 10" stroke="#55555c" stroke-width="1.6" stroke-linecap="round"/>`;
 s+=`<rect x="${PX}" y="46" width="${PW}" height="1" fill="#e3e3e8"/>`;
 const lines=(arr,y,a)=>arr.map((l,i)=>txt(PX+16,y+i*19,l,14,CARNILE.grey)).join('');
 const chip=(y,label,a)=>`<g opacity="${f2(a)}"><rect x="${PX+14}" y="${y}" width="${label.length*7.1+26}" height="24" rx="12" fill="${CARNILE.chip}"/>`+txt(PX+27,y+16,label,12,'#26262d')+`</g>`;
 const dots=()=>{let d='';for(let i=0;i<3;i++){const ph=Math.sin((tt*6-i*.9)*Math.PI);d+=`<circle cx="${PX+22+i*12}" cy="${88-Math.max(0,ph)*4}" r="3.4" fill="#a3a3ad" opacity="${f2(.5+.5*Math.max(0,ph))}"/>`}return d};
 const showQ2=q2>0;
 if(req){const rw=req.length*7.4+26;s+=`<g opacity="${f2(Math.min(1,(o.reqPop==null?1:o.reqPop)))}"><rect x="${W-16-rw}" y="54" width="${rw}" height="26" rx="13" fill="#e8e8f2"/>`+txt(W-16-rw+13,71,req,12,'#26262d')+`</g>`}
 // question block (Q1, then Q2 replaces it with the same layout, like the real panel)
 const qa=showQ2?q2:q1,Q=showQ2?['Why does that','matter to you?']:(qlines||['What is your essay','actually about?']);
 if(typing&&!showQ2&&q1<=0){s+=txt(PX+16,68+dy,'Carnile asked',10,CARNILE.grey)+`<g transform="translate(0,${dy})">`+dots()+`</g>`}
 else if(qa>0){const a=Math.min(1,qa*1.5);
  s+=`<g opacity="${f2(a)}">`+txt(PX+16,68+dy,'Carnile asked',10,CARNILE.grey)+lines(Q,92+dy)+`</g>`;
  // reply pill after Q1 is answered (shown only before Q2)
  if(!showQ2&&(replyPop>0||reply)){const rl=reply.split('|'),h=rl.length>1?44:26;
   s+=`<g opacity="${f2(Math.max(replyPop,.001))}"><rect x="${W-16-196}" y="${140}" width="196" height="${h}" rx="13" fill="#e8e8f2"/>`+rl.map((l,i)=>txt(W-16-186,158+i*17,l,11.5,'#26262d')).join('')+`</g>`}
  else{s+=chip(req?174:150,'I don’t know yet',a)+chip(req?200:180,'Show me what you mean',a)}}
 if(showInput){s+=`<rect x="${PX+14}" y="228" width="${PW-28}" height="30" rx="15" fill="${CARNILE.chip}"/>`+(inp?txt(PX+26,247,inp.replace(/\|/g,'')+'<tspan fill="#3b82f6">|</tspan>',11.5,'#26262d'):txt(PX+28,247,'Answer, or ask anything about the page',9.5,'#8a8a93'));
  s+=`<rect x="${W-62}" y="266" width="7" height="12" rx="3.5" fill="#8a8a93"/><circle cx="${W-24}" cy="274" r="11" fill="#9cc2fb"/><path d="M${W-29} 274 h10 m-4 -4 l4 4 l-4 4" stroke="#fff" stroke-width="1.6" fill="none" stroke-linecap="round"/>`}
 return s}
