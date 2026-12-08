// 3D room + props (meters, y up, camera looks toward -z). Shared by all shots.
const DESKY=.75, WALLZ=-1.3;
function canvasTex(r,key,w,h,fn){const c=document.createElement('canvas');c.width=w;c.height=h;fn(c.getContext('2d'),w,h);return r.tex(c,key)}
function nightTex(r){return canvasTex(r,'night',512,512,(x,w,h)=>{const g=x.createLinearGradient(0,0,0,h);g.addColorStop(0,'#14103a');g.addColorStop(1,'#2a2a66');x.fillStyle=g;x.fillRect(0,0,w,h);
 for(let i=0;i<40;i++){const a=E.hash(i+3),b=E.hash(i+50);x.fillStyle='rgba(255,247,194,.85)';x.beginPath();x.arc(a*w,b*h*.9,1+a*2.4,0,7);x.fill()}
 x.fillStyle='#fff1b0';x.beginPath();x.arc(400,120,48,0,7);x.fill();x.fillStyle='#1c1a50';x.beginPath();x.arc(418,108,44,0,7);x.fill()})}
function clockTex(r){return canvasTex(r,'clock',256,256,(x)=>{x.fillStyle='#fff';x.beginPath();x.arc(128,128,124,0,7);x.fill();x.strokeStyle='#1d1d2b';x.lineWidth=9;x.stroke();
 for(let i=0;i<12;i++){const a=i*Math.PI/6;x.beginPath();x.moveTo(128+Math.sin(a)*98,128-Math.cos(a)*98);x.lineTo(128+Math.sin(a)*112,128-Math.cos(a)*112);x.lineWidth=7;x.stroke()}
 x.lineWidth=12;x.beginPath();x.moveTo(128,128);x.lineTo(128,48);x.stroke();x.lineWidth=9;x.beginPath();x.moveTo(128,128);x.lineTo(128,22);x.stroke()})}
function posterTex(r){return canvasTex(r,'poster',200,280,(x)=>{x.fillStyle='#fff4d6';x.fillRect(0,0,200,280);x.fillStyle='#f2a2a2';x.beginPath();x.arc(100,100,48,0,7);x.fill();x.fillStyle='#14b8a6';x.fillRect(24,180,150,16);x.fillRect(24,212,100,12)})}
function wallTex(r){return canvasTex(r,'wall',512,512,(x,w,h)=>{x.fillStyle='#d9d2f0';x.fillRect(0,0,w,h);x.fillStyle='#d1c9ea';for(let i=0;i<8;i++)x.fillRect(i*64,0,28,h)})}
function makeRoom3(r){
 const R={root:Grp()};const root=R.root;
 const wallM=Mat('#ffffff',{outline:0,tex:wallTex(r)});
 root.add(N3(G3.plane(),wallM,[0,1.4,WALLZ],null,[9,2.8,1]));
 root.add(N3(G3.plane(),Mat('#e9dcc3',{outline:0}),[0,0,0],[-Math.PI/2,0,0],[12,12,1]));
 root.add(N3(G3.box(.01),Mat('#c9bde6',{ow:3}),[0,.06,WALLZ+.03],null,[9,.12,.05]));
 R.ceil=N3(G3.plane(),Mat('#cfc7e8',{outline:0,unlit:1}),[0,2.8,0],[Math.PI/2,0,0],[12,12,1]);root.add(R.ceil);
 // window
 R.winMat=Mat('#ffffff',{unlit:1,outline:0,tex:nightTex(r)});
 root.add(N3(G3.plane(),R.winMat,[-.1,1.75,WALLZ+.012],null,[1.3,1.1,1]));
 const wf=Mat('#ffffff',{ow:3});
 root.add(N3(G3.box(.015),wf,[-.1,2.32,WALLZ+.03],null,[1.46,.07,.07]));root.add(N3(G3.box(.015),wf,[-.1,1.18,WALLZ+.03],null,[1.46,.07,.07]));
 root.add(N3(G3.box(.015),wf,[-.78,1.75,WALLZ+.03],null,[.07,1.2,.07]));root.add(N3(G3.box(.015),wf,[.58,1.75,WALLZ+.03],null,[.07,1.2,.07]));
 root.add(N3(G3.box(.012),wf,[-.1,1.75,WALLZ+.03],null,[.04,1.15,.05]));root.add(N3(G3.box(.012),wf,[-.1,1.75,WALLZ+.03],null,[1.3,.04,.05]));
 root.add(N3(G3.box(.02),wf,[-.1,1.12,WALLZ+.1],null,[1.6,.05,.2]));
 R.winMum=Grp();root.add(R.winMum);
 R.winShade=N3(G3.plane(),Mat('#14103a',{outline:0,alpha:.0,blend:1,unlit:1}),[-.1,1.75,WALLZ+.1],null,[1.3,1.1,1]);root.add(R.winShade);
 // poster
 root.add(N3(G3.plane(),Mat('#ffffff',{unlit:0,outline:0,tex:posterTex(r)}),[-1.15,1.6,WALLZ+.012],null,[.4,.56,1]));
 // door with pivot
 const dx=1.45,dw=.9,dh=2.1;
 root.add(N3(G3.box(.02),Mat('#a8764f',{ow:3}),[dx,dh/2+.03,WALLZ+.02],null,[dw+.14,dh+.06,.05]));
 R.hall=Mat('#fbe9a8',{unlit:1,outline:0});root.add(N3(G3.plane(),R.hall,[dx,dh/2,WALLZ+.05],null,[dw,dh,1]));
 R.doorHall=R.hall;
 R.doorPivot=Grp([dx-dw/2,0,WALLZ+.06]);root.add(R.doorPivot);
 const leaf=Mat('#cf9d6e',{ow:3});R.doorPivot.add(N3(G3.box(.02),leaf,[dw/2,dh/2,0],null,[dw,dh,.06]));R.doorPivot.add(N3(G3.box(.02),Mat('#c08b5c',{ow:2}),[dw/2,dh*.73,.035],null,[dw*.72,dh*.36,.02]));R.doorPivot.add(N3(G3.box(.02),Mat('#c08b5c',{ow:2}),[dw/2,dh*.3,.035],null,[dw*.72,dh*.5,.02]));
 R.doorPivot.add(N3(S3,Mat('#f2c94c',{ow:3}),[dw-.1,dh*.47,.07],null,[.04,.04,.04]));
 R.hallLight=N3(G3.plane(),Mat('#fbe9a8',{unlit:1,outline:0,alpha:0,blend:1}),[dx-.7,.0,.6],[-Math.PI/2,0,0],[1.4,2.4,1]);root.add(R.hallLight);
 R.doorSlot=Grp([dx,0,WALLZ+.055]);root.add(R.doorSlot); // for Mum standing in the doorway
 // clock
 root.add(N3(G3.cyl(),Mat('#ffffff',{outline:0,tex:clockTex(r)}),[dx,2.45,WALLZ+.03],[Math.PI/2,0,0],[.3,.04,.3]));
 R.clockFace=N3(G3.plane(),Mat('#ffffff',{outline:0,unlit:1,tex:clockTex(r),texAlpha:1,alpha:.999,blend:1}),[dx,2.45,WALLZ+.056],null,[.32,.32,1]);root.add(R.clockFace);
 R.sec=Grp([dx,2.45,WALLZ+.06]);R.sec.add(N3(G3.box(.003),Mat('#e5484d',{outline:0}),[0,.07,0],null,[.01,.17,.01]));root.add(R.sec);
 // desk + chair
 const DG=Grp();R.deskG=DG;root.add(DG);
 const wood=Mat('#b98a62',{ow:4}),wood2=Mat('#d9a877',{ow:4});
 DG.add(N3(G3.rbox(2.3,.05,.8,.02),wood2,[0,DESKY-.025,-.2]));
 DG.add(N3(G3.box(.02),wood,[0,DESKY/2-.025,-.15],null,[2.2,DESKY-.05,.62]));
 for(const sx of[-1,1])DG.add(N3(G3.box(.03),Mat('#a77a54',{ow:3}),[sx*.5,.36,.17],null,[.6,.4,.03]));
 for(const sx of[-1,1])DG.add(N3(S3,Mat('#f2c94c',{ow:2}),[sx*.5,.36,.2],null,[.025,.025,.012]));
 R.chair=Grp([-.25,0,-.45]);DG.add(R.chair);R.chair.add(N3(G3.rbox(.5,.08,.5,.03),Mat('#256b71',{ow:4}),[0,.45,0]));R.chair.add(N3(G3.rbox(.5,.55,.08,.03),Mat('#2f7f86',{ow:4}),[0,.78,-.2]));
 R.chair.add(N3(Y3,Mat('#3b3f55',{ow:3}),[0,.22,0],null,[.07,.42,.07]));
 // laptop
 R.lap=makeLaptop3(r);R.lap.root.p=[.5,DESKY,-.18];R.lap.root.r=[0,.12,0];root.add(R.lap.root);
 return R}
function makeLaptop3(r){
 const L={root:Grp()};const body=Mat('#8d92a8',{ow:3}),frame=Mat('#3b3f55',{ow:3});
 L.root.add(N3(G3.rbox(.62,.03,.42,.012),body,[0,.015,0]));
 L.hinge=Grp([0,.03,-.2]);L.root.add(L.hinge);L.hinge.r=[-.1,0,0];
 L.hinge.add(N3(G3.rbox(.64,.43,.025,.012),frame,[0,.22,0]));
 L.sm=Mat('#ffffff',{unlit:1,outline:0});L.sm.emis=[0,0,0];L.hinge.add(N3(G3.plane(),L.sm,[0,.225,.0135],null,[.58,.395,1]));
 L.setScreen=(canvas,key)=>{L.sm.tex=r.tex(canvas,key||'lapscreen')};
 return L}
function pillow3(){return N3(G3.rbox(.5,.16,.38,.07),Mat('#f48fb1',{ow:4}),[0,0,0])}
const BOOKC3=['#e4605a','#14b8a6','#f2c94c','#7c6fd6','#4aa3df'];
function book3(i){const g=Grp();g.add(N3(G3.rbox(.3,.05,.22,.012),Mat(BOOKC3[i%5],{ow:3}),[0,.025,0]));g.add(N3(G3.box(.01),Mat('#fffaf0',{ow:2}),[.01,.025,.012],null,[.27,.04,.21]));return g}
function magnifier3(){const g=Grp();g.add(N3(G3.torus(.1),Mat('#2a2335',{ow:3}),[0,0,0],null,[.4,.4,.4]));
 g.add(N3(G3.plane(),Mat('#bfe4ff',{outline:0,alpha:.35,blend:1,unlit:1,double:1}),[0,0,0],null,[.36,.36,1]));
 g.add(N3(Y3,Mat('#8a5a3a',{ow:3}),[.14,-.14,0],[0,0,Math.PI/4],[.04,.26,.04]));return g}
function ventGrate3(){const g=Grp();g.add(N3(G3.rbox(.7,.04,.5,.015),Mat('#d9dbe6',{ow:3}),[0,0,0]));g.add(N3(G3.box(.01),Mat('#1b1530',{ow:2}),[0,-.01,0],null,[.6,.03,.4]));
 g.slats=[];for(let i=0;i<6;i++){const s=N3(G3.box(.005),Mat('#c3c6d6',{ow:2}),[0,-.03,-.19+i*.076],null,[.62,.012,.05]);g.add(s);g.slats.push(s)}
 g.eyes=[];for(const sx of[-1,1]){const e=Grp([sx*.15,-.03,0]);e.add(N3(S3,Mat('#ffffff',{ow:2}),[0,0,0],null,[.07,.02,.06]));e.add(N3(S3,Mat('#14141c',{outline:0}),[0,-.012,0],null,[.03,.012,.03]));e.add(N3(G3.torus(.1),Mat('#2a2335',{ow:2}),[0,-.02,0],[Math.PI/2,0,0],[.2,.2,.2]));g.add(e);g.eyes.push(e)}return g}
function footprint3(r){const g=Grp();const t=canvasTex(r,'fp',256,320,(x)=>{x.fillStyle='#6b4a32';x.beginPath();x.ellipse(128,150,70,130,0,0,7);x.fill();x.fillStyle='#3d2a1a';x.beginPath();
 for(let i=0;i<10;i++){const a=-Math.PI/2+i*Math.PI/5,rr=i%2?20:46;x.lineTo(128+Math.cos(a)*rr,160+Math.sin(a)*rr)}x.fill()});
 g.add(N3(G3.plane(),Mat('#ffffff',{outline:0,tex:t,texAlpha:1,alpha:.999,blend:1}),[0,0,0],[-Math.PI/2,0,0],[.32,.4,1]));return g}
function sticky3(c,i){const g=Grp();g.add(N3(G3.rbox(.2,.2,.01,.01),Mat(c,{ow:3}),[0,0,0]));for(let k=0;k<3;k++)g.add(N3(G3.box(.004),Mat('#00000033',{outline:0}),[-.02+k*0,.05-k*.045,.008],null,[.12-(k*i%3)*.02,.015,.004]));return g}
function phone3(){const g=Grp();g.add(N3(G3.rbox(.36,.72,.03,.05),Mat('#2b2d3c',{ow:3}),[0,0,0]));g.sm=Mat('#ffffff',{unlit:1,outline:0});g.add(N3(G3.plane(),g.sm,[0,0,.0165],null,[.32,.66,1]));return g}
function tv3(){const g=Grp();g.add(N3(G3.rbox(1.35,.82,.08,.03),Mat('#2b2d3c',{ow:4}),[0,0,0]));g.sm=Mat('#ffffff',{unlit:1,outline:0});g.add(N3(G3.plane(),g.sm,[0,0,.042],null,[1.26,.72,1]));g.add(N3(G3.rbox(.3,.08,.2,.02),Mat('#2b2d3c',{ow:3}),[0,-.45,0]));return g}
function lamp3(){const g=Grp();g.add(N3(S3,Mat('#c9cdda',{ow:4,rim:.4}),[0,.5,0],null,[.42,.5,.42]));g.add(N3(G3.cyl(),Mat('#8d92a8',{ow:3}),[0,.02,0],null,[.5,.04,.5]));g.add(N3(Y3,Mat('#b9bdc9',{ow:3}),[0,1.05,0],null,[.06,.4,.06]));
 g.mir=Mat('#ffffff',{unlit:1,outline:0,texAlpha:1,alpha:.999,blend:1});g.add(N3(G3.plane(),g.mir,[0,.52,.425],null,[.62,.76,1]));return g}
function dogSil(){const g=Grp();const m=Mat('#15152a',{outline:0,unlit:1});g.add(N3(S3,m,[0,.14,0],null,[.2,.12,.1]));g.add(N3(S3,m,[.2,.25,0],null,[.1,.1,.09]));g.add(N3(G3.cone(),m,[.28,.26,0],[0,0,-1.5],[.07,.12,.07]));
 for(const x of[-.12,.12])g.add(N3(Y3,m,[x,.05,0],null,[.04,.12,.04]));g.tail=N3(Y3,m,[-.2,.2,0],[0,0,.6],[.03,.22,.03]);g.add(g.tail);
 const gm=Mat('#ffe14a',{unlit:1,outline:0});g.add(N3(S3,gm,[.3,.28,.06],null,[.018,.018,.018]));g.add(N3(S3,gm,[.3,.28,-.06],null,[.018,.018,.018]));return g}
// drawing helpers: 2D SVG -> texture
async function uiTex(r,svg,w,h,key){const c=await svgToCanvas(svg,w,h,2);return r.tex(c,key)}
function setCam(pos,target,fov){return{pos,target,fov}}
function lerp3(a,b,t){return[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]}
// camera keyframes: ks=[[t,pos,target,fov],...] eased
function camKF(t,ks,fn=E.inOut){if(t<=ks[0][0])return{pos:ks[0][1],target:ks[0][2],fov:ks[0][3]};for(let i=1;i<ks.length;i++){if(t<=ks[i][0]){const a=ks[i-1],b=ks[i],u=fn((t-a[0])/(b[0]-a[0]));return{pos:lerp3(a[1],b[1],u),target:lerp3(a[2],b[2],u),fov:E.lerp(a[3],b[3],u)}}}const l=ks[ks.length-1];return{pos:l[1],target:l[2],fov:l[3]}}
function shakeCam(c,t,hits,amp=.004){const[sx,sy]=E.shake(t,hits,1);const k=amp;c.pos=[c.pos[0]+sx*k,c.pos[1]+sy*k,c.pos[2]];c.target=[c.target[0]+sx*k,c.target[1]+sy*k,c.target[2]];return c}
function shell(){const r=new R3(document.getElementById('gl'));return r}
function initBase(){const r=new R3(E.$('gl'));const R=makeRoom3(r);const L=makeLeo(r);R.root.add(L.root);const Mu=makeMum(r);R.root.add(Mu.root);Mu.root.vis=false;return{r,R,L,Mu}}
function dayLight(r,k=1){r.clear=[.8,.78,.9];Object.assign(r.light,{dir:[-.4,.75,.6],key:[.5*k,.48*k,.44*k],sky:[.62*k,.6*k,.72*k],gnd:[.42*k,.4*k,.44*k],pl:[0,0,0],pc:[0,0,0],pr:1})}
function nightLight(r,k=1){r.clear=[.1,.08,.2];Object.assign(r.light,{dir:[-.3,.6,.7],key:[.3*k,.32*k,.5*k],sky:[.34*k,.32*k,.5*k],gnd:[.2*k,.18*k,.3*k],pl:[.55,1.25,.15],pc:[.5,.7,.9],pr:2.4})}
const LEOP={x:-.25,y:-.05,z:-.42};
function project(p,cam){const vp=M4.mul(M4.persp((cam.fov)*Math.PI/180,1080/1920,.05,200),M4.look(cam.pos,cam.target));
 const x=p[0],y=p[1],z=p[2];const cx=vp[0]*x+vp[4]*y+vp[8]*z+vp[12],cy=vp[1]*x+vp[5]*y+vp[9]*z+vp[13],cw=vp[3]*x+vp[7]*y+vp[11]*z+vp[15];return[(cx/cw*.5+.5)*1080,(1-(cy/cw*.5+.5))*1920]}
// whip-pan smear around a cut at tc: 2 frames before / 2 after
function whip(t,cuts){const f=t*30;let b=0,sh=0;for(const c of cuts){const d=f-c*30;if(d>=-2&&d<0){b=1;sh=-(d+2.5)*45}else if(d>=0&&d<2){b=1;sh=(2.5-d)*45}}
 const g=E.$('gl');g.style.filter=b?'blur(18px)':'none';g.style.transform=b?`translateX(${sh}px)`:'none'}
const LEOP2={x:-.25,y:-.05,z:-.15};
function grab(r,sx,sy,sw,sh,dst,clipCircle=false){const c=dst.getContext('2d');c.clearRect(0,0,dst.width,dst.height);c.save();if(clipCircle){c.beginPath();c.arc(dst.width/2,dst.height/2,dst.width/2,0,7);c.clip()}c.drawImage(r.gl.canvas,sx,sy,sw,sh,0,0,dst.width,dst.height);c.restore()}
function mkCanvas(id,w,h,css){const c=document.createElement('canvas');c.id=id;c.width=w;c.height=h;c.style.cssText='position:absolute;'+css;E.$('stage').appendChild(c);return c}
function cursorSvg(x,y,click=0){return `<g transform="translate(${x},${y})">${click>0?`<circle r="${6+click*26}" fill="none" stroke="#14b8a6" stroke-width="4" opacity="${1-click}"/>`:''}<polygon points="0,0 0,26 7,20 12,31 17,29 12,18 21,18" fill="#fff" stroke="#1d1d2b" stroke-width="2.5" stroke-linejoin="round"/></g>`}
function lapSetup(R){R.chair.p=[-.25,0,-.2];R.lap.root.p=[.25,DESKY,-.05];R.lap.root.r=[0,-.1,0]}
// screen centre in world for the repositioned laptop
const LAPC=[.25,1.0,-.02];
