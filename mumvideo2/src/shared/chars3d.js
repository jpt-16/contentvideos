// 3D characters: LEO and MUM (procedural, toon-shaded). Same rigs and proportions in every shot.
const COL={leoSkin:'#c68a5e',mumSkin:'#d99a73',shirt:'#9ca3b5',jeans:'#3f4a78',hairL:'#1a1a24',hairM:'#3b2a2a',coral:'#e4605a',skirt:'#3a3550',star:'#f6d44a',tan:'#f1d08a',ink:[.114,.114,.169]};
const S3=G3.sphere(),Y3=G3.cyl(),B3=(r)=>G3.box(r);
function ik(S,H,l1,l2,pole){let d=V3.sub(H,S),L=V3.len(d);const mx=l1+l2-.002;if(L>mx){d=V3.mul(V3.norm(d),mx);H=V3.add(S,d);L=mx}
 const a=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(l1*l1-a*a,0)),dn=V3.norm(d);
 let pv=V3.sub(pole,V3.mul(dn,V3.dot(pole,dn)));pv=V3.norm(pv);return{E:V3.add(S,V3.add(V3.mul(dn,a),V3.mul(pv,h))),H}}
function seg(n,A,B,r){const d=V3.sub(B,A);n.p=V3.mul(V3.add(A,B),.5);n.q=quatFromTo([0,1,0],d);n.s=[r*2,V3.len(d),r*2]}
function starTex(r){const c=document.createElement('canvas');c.width=c.height=128;const x=c.getContext('2d');x.fillStyle=COL.star;x.strokeStyle='#1d1d2b';x.lineWidth=7;x.beginPath();
 for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?28:62;x.lineTo(64+Math.cos(a)*rr,66+Math.sin(a)*rr)}x.closePath();x.fill();x.stroke();return r.tex(c,'star')}
function glintTex(r){const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d');const g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,'rgba(255,255,255,.9)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,64,64);
 x.fillStyle='#fff';x.fillRect(30,2,4,60);x.fillRect(2,30,60,4);return r.tex(c,'glint')}

function makeFace(P,skinC,hairC,o){ // shared head builder. returns parts
 const skin=Mat(skinC,{ow:4}),hair=Mat(hairC,{ow:4});
 const head=P.head=Grp([0,1.27,0]);
 head.add(N3(S3,skin,[0,0,0],[0,0,0],[.27,.285,.265]));
 head.add(N3(S3,skin,[-.265,-.01,0],null,[.055,.075,.05]));head.add(N3(S3,skin,[.265,-.01,0],null,[.055,.075,.05]));
 // eyes
 P.eye=[];P.pupil=[];P.brow=[];
 for(const sx of[-1,1]){const eg=Grp([sx*o.ex,o.ey,.215]);
  const w=N3(S3,Mat('#ffffff',{ow:3}),[0,0,0],null,[.085,.1,.06]);eg.add(w);
  const pu=Grp([0,0,.05]);pu.add(N3(S3,Mat('#14141c',{outline:0}),[0,0,0],null,[.047,.058,.025]));pu.add(N3(S3,Mat('#ffffff',{outline:0,unlit:1}),[.014,.02,.02],null,[.017,.017,.012]));eg.add(pu);
  head.add(eg);P.eye.push({g:eg,w,pu});
  const b=N3(B3(.4),Mat(o.browC||'#1a1a24',{ow:2}),[sx*o.ex,o.ey+.13,.235],[0,0,0],[.12,.028,.03]);head.add(b);P.brow.push(b)}
 head.add(N3(S3,Mat(o.noseC,{ow:2}),[0,-.045,.255],null,[.04,.034,.035]));
 // cheeks
 for(const sx of[-1,1])head.add(N3(S3,Mat('#e07a6a',{outline:0,alpha:.45,blend:1}),[sx*.16,-.095,.205],[0,sx*.5,0],[.06,.04,.02]));
 // mouth
 P.mouthOpen=N3(S3,Mat('#6e1c2c',{ow:3}),[0,o.my,.235],null,[.06,.05,.03]);head.add(P.mouthOpen);
 P.tongue=N3(S3,Mat('#e8798a',{outline:0}),[0,o.my-.02,.25],null,[.04,.02,.02]);head.add(P.tongue);
 P.mdots=[];for(let i=0;i<15;i++){const d=N3(S3,Mat('#1d1d2b',{outline:0,unlit:1}),[0,0,.256],null,[.012,.012,.012]);head.add(d);P.mdots.push(d)}
 P.skin=skin;P.hair=hair;return head}
function setFace(P,o,o2){ // eye lids / look / brows / mouth
 const blink=o.blink||0,eo=Math.max(.07,1-blink*.93)*(o.eyesWide||1);
 P.eye.forEach((e,i)=>{e.w.s=[.085*(o.eyesWide||1)*(1),.1*eo,.06];e.pu.vis=eo>.35;e.pu.p[0]=(o.lx||0)*.025;e.pu.p[1]=(o.ly||0)*.025});
 const br=o.brow||0;P.brow.forEach((b,i)=>{const sx=i?1:-1;b.p[1]=o2.ey+.13+br*.028;b.r[2]=sx*(-br)*-.32*(o2.worry?1:1)*-1;if(o2.arch&&i===1){b.p[1]+=.03+Math.max(0,br)*.02;b.r[2]=.28*-1+.0}});
 const mo=Math.min(1,o.mouth||0),sm=o.smile||0;
 P.mouthOpen.vis=P.tongue.vis=mo>.05;if(mo>.05){P.mouthOpen.s=[.055+mo*.03,.02+mo*.07,.03];P.tongue.s=[.04,.012+mo*.025,.02];P.tongue.p[1]=o2.my-.02-mo*.02;P.mouthOpen.p[1]=o2.my-mo*.012}
 P.mdots.forEach((d,i)=>{d.vis=mo<=.05;const k=i/14*2-1,x=k*.075;d.p[0]=x;d.p[1]=o2.my+(k*k-.35)*.05*sm*2-(o2.my>-.12?0:0)+(sm>.01?0:0)-(1-sm)*0+ (o2.stern?-.0:0);d.p[1]=o2.my+(k*k)*.05*(sm+.15)-.02*sm;d.p[2]=.255-Math.abs(k)*.02;const s=.011;d.s=[s,s,s]})}

function makeLeo(r){
 const P={};const root=Grp();P.root=root;
 const shirt=Mat(COL.shirt,{ow:4}),skin=Mat(COL.leoSkin,{ow:4}),jeans=Mat(COL.jeans,{ow:4});
 P.legs=Grp();root.add(P.legs);
 for(const sx of[-1,1]){P.legs.add(N3(B3(.08),jeans,[sx*.1,.31,0],null,[.15,.62,.16]));P.legs.add(N3(B3(.06),Mat('#f4f4f6',{ow:4}),[sx*.1,.04,.05],null,[.17,.09,.28]))}
 P.torso=Grp([0,.83,0]);root.add(P.torso);P.torso.add(N3(G3.rbox(.4,.46,.26,.1),shirt,[0,0,0]));
 const stM=Mat('#ffffff',{outline:0,unlit:1,tex:starTex(r),texAlpha:1,alpha:.999,blend:1});P.torso.add(N3(G3.plane(),stM,[0,.04,.133],null,[.14,.14,1]));
 root.add(N3(Y3,skin,[0,1.05,0],null,[.12,.1,.12]));
 makeFace(P,COL.leoSkin,COL.hairL,{ex:.105,ey:.02,my:-.115,noseC:'#a86c45'});
 root.add(P.head);
 // hair cap + spikes
 const hair=P.hair,hg=Grp();P.head.add(hg);hg.add(N3(S3,hair,[0,.075,-.03],null,[.283,.25,.275]));
 for(let i=0;i<13;i++){const a=i/12*Math.PI*1.9-Math.PI*.95,rr=.22,ph=(i%3)*.22;const dir=V3.norm([Math.sin(a)*.8,.55+ph,Math.cos(a)*.55-.2]);
  const base=[dir[0]*rr,.07+dir[1]*rr*.95,dir[2]*rr*.9-.03];const c=N3(G3.cone(),hair,base,null,[.09,.2,.09]);c.q=quatFromTo([0,1,0],dir);hg.add(c)}
 for(let i=0;i<5;i++){const x=(i-2)*.1;const dir=V3.norm([x*2,.7,.6]);const c=N3(G3.cone(),hair,[x,.2,.17],null,[.07,.15,.07]);c.q=quatFromTo([0,1,0],dir);hg.add(c)}
 // pencil behind ear
 P.pencil=N3(Y3,Mat('#f2c94c',{ow:3}),[.3,.06,-.02],[0,0,-1.1],[.025,.2,.025]);P.head.add(P.pencil);
 // sweat
 P.sw1=N3(S3,Mat('#8fd3ff',{ow:3,unlit:0,emis:'#335577'}),[.2,.16,.2],null,[.045,.06,.04]);P.sw2=N3(S3,Mat('#8fd3ff',{ow:3,emis:'#335577'}),[-.2,.12,.2],null,[.03,.04,.03]);P.head.add(P.sw1);P.head.add(P.sw2);
 // arms
 P.arm=[];for(const sx of[-1,1]){const up=N3(Y3,shirt,[0,0,0]),fo=N3(Y3,skin),j=N3(S3,skin,null,null,[.058,.058,.058]),h=N3(S3,skin,null,null,[.062,.062,.062]);root.add(up);root.add(fo);root.add(j);root.add(h);
  const sh=N3(S3,shirt,[sx*.2,.98,0],null,[.13,.13,.13]);root.add(sh);P.arm.push({up,fo,j,h,sx})}
 P.l1=.27;P.l2=.27;return P}
const LEO_REST=[[-.27,.7,.13],[.27,.7,.13]];
function poseLeo(P,o={}){
 const {x=0,y=0,z=0,ry=0,seated=true,turn=0,tilt=0,bob=0,breath=0,armL=LEO_REST[0],armR=LEO_REST[1],sw=0,sw2=0,pencil=0,scale=1,lean=0,opacity=1}=o;
 P.root.p=[x,y,z];P.root.r=[lean,ry,0];P.root.s=[scale,scale,scale];
 P.legs.vis=!seated;P.torso.s=[1,1+breath*.012,1+breath*.006];
 P.head.p=[0,1.27+bob*.012,0];P.head.r=[o.pitch||0,turn*.65,tilt*.05];P.pencil.vis=!!pencil;
 setFace(P,o,{ey:.02,my:-.115});
 const fall=Math.max(0,sw-.45)*.5,ss=Math.min(1,sw*2.2);P.sw1.vis=sw>0&&sw<.97;P.sw1.p=[.2,.16-fall*1.3,.26];P.sw1.s=[.045*ss,.06*ss,.04*ss];
 const f2s=Math.max(0,sw2-.45)*.4,s2=Math.min(1,sw2*2.2);P.sw2.vis=sw2>0&&sw2<.97;P.sw2.p[1]=.12-f2s;P.sw2.s=[.03*s2,.04*s2,.03*s2];
 P.arm.forEach((a,i)=>{const S=[a.sx*.2,.98,0],H=i?armR:armL;const {E,H:H2}=ik(S,H,P.l1,P.l2,[a.sx*.5,-1,-.35]);seg(a.up,S,E,.058);seg(a.fo,E,H2,.05);a.j.p=E;a.h.p=H2})}

function makeMum(r){
 const P={};const root=Grp();P.root=root;
 const cardi=Mat(COL.coral,{ow:4}),skin=Mat(COL.mumSkin,{ow:4}),skirt=Mat(COL.skirt,{ow:4}),white=Mat('#ffffff',{ow:3});
 P.legs=Grp();root.add(P.legs);P.legs.add(N3(G3.cone(),skirt,[0,.46,0],null,[.52,.62,.4]));
 for(const sx of[-1,1]){P.legs.add(N3(Y3,skin,[sx*.09,.12,0],null,[.1,.26,.1]));P.legs.add(N3(S3,Mat('#2a2335',{ow:4}),[sx*.09,.04,.05],null,[.12,.07,.2]))}
 P.torso=Grp([0,.97,0]);root.add(P.torso);P.torso.add(N3(G3.rbox(.44,.54,.28,.11),cardi,[0,0,0]));P.torso.add(N3(G3.rbox(.16,.34,.02,.01),white,[0,.07,.142]));
 for(let i=0;i<2;i++)P.torso.add(N3(S3,Mat('#f4c9a0',{ow:2}),[-.1,.12-i*.12,.145],null,[.025,.025,.012]));
 root.add(N3(Y3,skin,[0,1.28,0],null,[.12,.1,.12]));
 makeFace(P,COL.mumSkin,COL.hairM,{ex:.1,ey:.02,my:-.12,noseC:'#b87754',browC:'#2a1a1a'});
 P.head.p=[0,1.5,0];root.add(P.head);
 const hair=P.hair,hg=Grp();P.head.add(hg);hg.add(N3(S3,hair,[0,.095,-.07],null,[.285,.255,.28]));
 // bun + chopsticks
 P.bun=Grp([0,.3,-.12]);P.head.add(P.bun);P.bun.add(N3(S3,hair,[0,0,0],null,[.15,.15,.15]));
 const chop=Mat(COL.tan,{ow:3});P.chop=[N3(Y3,chop,[.05,.04,0],[0,0,-1.1],[.02,.34,.02]),N3(Y3,chop,[-.05,.04,0],[0,0,1.0],[.02,.34,.02])];P.bun.add(P.chop[0]);P.bun.add(P.chop[1]);
 // glasses (always glint)
 P.gl=[];const rim=Mat('#2a2335',{ow:2});const lens=Mat('#bfe4ff',{outline:0,alpha:.28,blend:1,unlit:1});
 for(const sx of[-1,1]){const gp=Grp([sx*.105,.02,.262]);gp.add(N3(G3.torus(.1),rim,[0,0,0],null,[.2,.17,.2]));gp.add(N3(G3.plane(),lens,[0,0,-.002],null,[.18,.15,1]));
  const gt=N3(G3.plane(),Mat('#ffffff',{outline:0,unlit:1,tex:glintTex(r),texAlpha:1,alpha:.999,blend:1}),[-.03,.03,.012],null,[.1,.1,1]);gp.add(gt);P.gl.push(gt);P.head.add(gp)}
 P.head.add(N3(Y3,rim,[0,.03,.262],[0,0,Math.PI/2],[.014,.04,.014]));
 // arms (cardigan sleeves)
 P.arm=[];for(const sx of[-1,1]){const up=N3(Y3,cardi),fo=N3(Y3,cardi),j=N3(S3,cardi,null,null,[.065,.065,.065]),h=N3(S3,skin,null,null,[.08,.08,.08]);root.add(up);root.add(fo);root.add(j);root.add(h);root.add(N3(S3,cardi,[sx*.22,1.15,0],null,[.09,.09,.09]));P.arm.push({up,fo,j,h,sx})}
 P.l1=.28;P.l2=.28;return P}
const MUM_REST=[[-.29,.82,.1],[.29,.82,.1]],MUM_CROSS=[[.14,1.0,.2],[-.14,.92,.22]];
function poseMum(P,o={}){
 const {x=0,y=0,z=0,ry=0,seated=false,turn=0,tilt=0,bob=0,breath=0,armL=MUM_REST[0],armR=MUM_REST[1],glint=1,slip=0,scale=1,sw=0,crossed=0,lean=0,pitch=0}=o;
 P.root.p=[x,y,z];P.root.r=[lean,ry,0];P.root.s=[scale,scale,scale];P.legs.vis=!seated;P.torso.s=[1,1+breath*.012,1+breath*.006];
 P.head.p=[0,1.5+bob*.012,0];P.head.r=[pitch,turn*.6,tilt*.05];
 P.bun.p=[-slip*.08,.3-slip*.06,-.12];P.bun.r=[0,0,slip*.5];P.chop[0].r=[0,0,-1.1-slip*.0];P.chop[1].r=[0,0,1.0+slip*1.0];
 P.gl.forEach(g=>{g.vis=glint>.03;const s=.1*(.4+glint*.9);g.s=[s,s,1]});
 setFace(P,Object.assign({},o,{brow:o.brow==null?1:o.brow}),{ey:.02,my:-.12,arch:1,stern:1});
 P.mdots.forEach(d=>{d.p[1]-=.0});
 const swd=Math.min(1,sw*2.2);
 const aL=crossed?MUM_CROSS[0]:armL,aR=crossed?MUM_CROSS[1]:armR;
 P.arm.forEach((a,i)=>{const S=[a.sx*.22,1.15,0],H=i?aR:aL;const {E,H:H2}=ik(S,H,P.l1,P.l2,[a.sx*.4,-1,-.4]);seg(a.up,S,E,.065);seg(a.fo,E,H2,.058);a.j.p=E;a.h.p=H2})}
// silhouette (window reflection): flat dark purple, glasses glint stay
function silhouette(P,col='#4b4274'){const m=Mat(col,{ow:0,outline:0,unlit:1});(function w(n){if(n.mat&&!n.keep&&!(n.mat.texAlpha)&&!(n.mat.blend)){n.mat=m}n.kids.forEach(w)})(P.root);P.silMat=m;return m}
