// deterministic helpers shared by every shot
const E={};
E.clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
E.lerp=(a,b,t)=>a+(b-a)*t;
E.out3=t=>1-Math.pow(1-E.clamp(t),3);
E.inOut=t=>{t=E.clamp(t);return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2};
E.outBack=t=>{t=E.clamp(t);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(t-1,3)+c1*Math.pow(t-1,2)};
E.lin=t=>E.clamp(t);
// progress of t inside [a,b] with easing fn
E.seg=(t,a,b,fn=E.out3)=>fn(E.clamp((t-a)/(b-a)));
E.pop=(t,a,d=.25)=>{ // bouncy 0 -> 1.15 -> 1
  const p=E.clamp((t-a)/d); if(p<=0)return 0; if(p>=1)return 1;
  return p<.6? E.lerp(0,1.15,E.out3(p/.6)) : E.lerp(1.15,1,E.inOut((p-.6)/.4)); };
E.hash=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
// blink 0..1 : roughly every 2-3 s, seeded
E.blink=(t,seed=1)=>{ let tt=t+E.hash(seed)*2.4,period=2.6,ph=tt%period; // blink starts at phase 0
  const k=Math.floor(tt/period); const off=E.hash(k+seed*7)*0.6; ph=ph-off; if(ph<0||ph>.16)return 0; return Math.sin(ph/.16*Math.PI)};
// camera shake: hits = [timeInSeconds,...]; amp in px; damped over 8 frames
E.shake=(t,hits,amp=3)=>{let x=0,y=0;for(const h of hits){const d=t-h;if(d>=0&&d<8/30){const k=1-d/(8/30);x+=amp*k*Math.sin(d*220);y+=amp*k*Math.cos(d*190)}}return[x,y]};
// mouth open amount for a speaker (leo|mum) at FINAL-video time tf, using audio timings: ~6 Hz loop only inside the line
E.mouth=(spk,tf)=>{for(const l of window.VT){if(l.speaker===spk&&tf>=l.start&&tf<=l.end){return .25+.75*Math.abs(Math.sin((tf-l.start)*Math.PI*6))}}return 0};
E.speaking=(spk,tf)=>window.VT.some(l=>l.speaker===spk&&tf>=l.start&&tf<=l.end);
E.$=(id)=>document.getElementById(id);
// apply camera to #world: zoom z about world point (cx,cy), shake px
E.cam=(z,cx,cy,sx=0,sy=0)=>{E.$('world').style.transform=`translate(${540+sx}px,${960+sy}px) scale(${z}) translate(${-cx}px,${-cy}px)`};
// Mum-radar: 3 thin red rings from screen centre, 12 frames, 60% opacity (alpha scales)
E.radar=(t,start,alpha=.6,cx=540,cy=960,scale=1)=>{const d=(t-start)*30;if(d<0||d>12)return'';let s='';
  for(let i=0;i<3;i++){const p=(d-i*1.5)/12;if(p<=0||p>=1)continue;const r=(60+p*620)*scale;
    s+=`<circle cx="${cx}" cy="${cy}" r="${r}" fill="none" stroke="#e5484d" stroke-opacity="${alpha*(1-p)}" stroke-width="${6-p*3}"/>`}return s};
// keyframes: kf(t,[[t0,v0],[t1,v1],...],ease) piecewise eased interpolation
E.kf=(t,k,fn=E.inOut)=>{if(t<=k[0][0])return k[0][1];for(let i=1;i<k.length;i++){if(t<=k[i][0]){const a=k[i-1],b=k[i];return E.lerp(a[1],b[1],fn((t-a[0])/(b[0]-a[0])))}}return k[k.length-1][1]};
E.idle=(t,seed=0)=>({bob:Math.sin(t*4.4+seed)*2.2,breath:Math.sin(t*3.1+seed),blink:E.blink(t,seed+1)});
// shared page boot: header html is written in each shot page
E.frameEnd=(sceneSvg,cam,vig=0,fxSvg='')=>{E.$('world').innerHTML='<svg viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">'+sceneSvg+'</svg>';
 E.cam(cam.z,cam.cx,cam.cy,cam.sx||0,cam.sy||0);E.$('fx').innerHTML=fxSvg;E.$('vig').style.opacity=vig||0};
E.fxEnd=(fx='',vig=0)=>{E.$('fx').innerHTML=fx;E.$('vig').style.opacity=vig};
