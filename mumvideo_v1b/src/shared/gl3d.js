// Tiny deterministic WebGL toon renderer (no external libs). Scene graph + procedural geometry + outline pass.
const V3={sub:(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],mul:(a,k)=>[a[0]*k,a[1]*k,a[2]*k],
 len:a=>Math.hypot(a[0],a[1],a[2]),norm:a=>{const l=Math.hypot(a[0],a[1],a[2])||1;return[a[0]/l,a[1]/l,a[2]/l]},
 cross:(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]],dot:(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],
 lerp:(a,b,t)=>[a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t,a[2]+(b[2]-a[2])*t]};
const M4={
 id:()=>[1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],
 mul(a,b){const o=new Array(16);for(let c=0;c<4;c++)for(let r=0;r<4;r++){let s=0;for(let k=0;k<4;k++)s+=a[k*4+r]*b[c*4+k];o[c*4+r]=s}return o},
 persp(fovy,asp,n,f){const t=1/Math.tan(fovy/2);return[t/asp,0,0,0,0,t,0,0,0,0,(f+n)/(n-f),-1,0,0,2*f*n/(n-f),0]},
 look(e,c,up=[0,1,0]){const z=V3.norm(V3.sub(e,c)),x=V3.norm(V3.cross(up,z)),y=V3.cross(z,x);
  return[x[0],y[0],z[0],0,x[1],y[1],z[1],0,x[2],y[2],z[2],0,-V3.dot(x,e),-V3.dot(y,e),-V3.dot(z,e),1]},
 trs(p,q,s){ // q quaternion [x,y,z,w]
  const[x,y,z,w]=q;const xx=x*x,yy=y*y,zz=z*z,xy=x*y,xz=x*z,yz=y*z,wx=w*x,wy=w*y,wz=w*z;
  return[(1-2*(yy+zz))*s[0],(2*(xy+wz))*s[0],(2*(xz-wy))*s[0],0,(2*(xy-wz))*s[1],(1-2*(xx+zz))*s[1],(2*(yz+wx))*s[1],0,(2*(xz+wy))*s[2],(2*(yz-wx))*s[2],(1-2*(xx+yy))*s[2],0,p[0],p[1],p[2],1]},
 nm(m){ // inverse transpose of upper 3x3 (column-major mat3 out)
  const a=m[0],b=m[1],c=m[2],d=m[4],e=m[5],f=m[6],g=m[8],h=m[9],i=m[10];
  const A=e*i-f*h,B=f*g-d*i,Cc=d*h-e*g,det=a*A+b*B+c*Cc||1,id=1/det;
  const inv=[A*id,(c*h-b*i)*id,(b*f-c*e)*id,B*id,(a*i-c*g)*id,(c*d-a*f)*id,Cc*id,(b*g-a*h)*id,(a*e-b*d)*id]; // inverse (col-major)
  return[inv[0],inv[3],inv[6],inv[1],inv[4],inv[7],inv[2],inv[5],inv[8]]}};
const quatE=(x,y,z)=>{const cx=Math.cos(x/2),sx=Math.sin(x/2),cy=Math.cos(y/2),sy=Math.sin(y/2),cz=Math.cos(z/2),sz=Math.sin(z/2);
 return[sx*cy*cz-cx*sy*sz,cx*sy*cz+sx*cy*sz,cx*cy*sz-sx*sy*cz,cx*cy*cz+sx*sy*sz]}; // XYZ order
const quatFromTo=(a,b)=>{a=V3.norm(a);b=V3.norm(b);const d=V3.dot(a,b);if(d<-.9999)return[1,0,0,0];const c=V3.cross(a,b);const w=1+d;const l=Math.hypot(c[0],c[1],c[2],w);return[c[0]/l,c[1]/l,c[2]/l,w/l]};
const quatMul=(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]];

// ---------- geometry (arrays of [pos(3),normal(3),uv(2)] + indices) ----------
function mkGeo(P,N,U,I){return{P:new Float32Array(P),N:new Float32Array(N),U:new Float32Array(U),I:new Uint16Array(I)}}
const GEO={};
function gSphere(ws=28,hs=18){const P=[],N=[],U=[],I=[];for(let y=0;y<=hs;y++){const v=y/hs,th=v*Math.PI;for(let x=0;x<=ws;x++){const u=x/ws,ph=u*Math.PI*2;
 const n=[-Math.cos(ph)*Math.sin(th),Math.cos(th),Math.sin(ph)*Math.sin(th)];P.push(...n);N.push(...n);U.push(u,1-v)}}
 for(let y=0;y<hs;y++)for(let x=0;x<ws;x++){const a=y*(ws+1)+x,b=a+ws+1;I.push(a,b,a+1,b,b+1,a+1)}return mkGeo(P,N,U,I)}
function gCyl(rt,rb,h,seg=24,cap=true){const P=[],N=[],U=[],I=[];const sl=Math.atan2(rb-rt,h);
 for(let y=0;y<=1;y++)for(let x=0;x<=seg;x++){const a=x/seg*Math.PI*2,r=y?rt:rb,c=Math.cos(a),s=Math.sin(a);P.push(c*r,(y-.5)*h,s*r);const n=V3.norm([c*Math.cos(sl),Math.sin(sl),s*Math.cos(sl)]);N.push(...n);U.push(x/seg,y)}
 for(let x=0;x<seg;x++){const a=x,b=x+seg+1;I.push(a,b,a+1,b,b+1,a+1)}
 if(cap)for(const top of[1,0]){const base=P.length/3;const r=top?rt:rb;P.push(0,(top-.5)*h,0);N.push(0,top?1:-1,0);U.push(.5,.5);
  for(let x=0;x<=seg;x++){const a=x/seg*Math.PI*2;P.push(Math.cos(a)*r,(top-.5)*h,Math.sin(a)*r);N.push(0,top?1:-1,0);U.push(.5,.5)}
  for(let x=0;x<seg;x++){top?I.push(base,base+x+2,base+x+1):I.push(base,base+x+1,base+x+2)}}
 return mkGeo(P,N,U,I)}
function gRBox(w,h,d,r,n=7){ // rounded box
 const P=[],N=[],U=[],I=[];const hx=w/2-r,hy=h/2-r,hz=d/2-r;
 const faces=[[0,0,1,1,0,0,0,1,0],[0,0,-1,-1,0,0,0,1,0],[1,0,0,0,0,-1,0,1,0],[-1,0,0,0,0,1,0,1,0],[0,1,0,1,0,0,0,0,-1],[0,-1,0,1,0,0,0,0,1]];
 for(const f of faces){const base=P.length/3;const nrm=[f[0],f[1],f[2]],a=[f[3],f[4],f[5]],b=[f[6],f[7],f[8]];
  for(let j=0;j<=n;j++)for(let i=0;i<=n;i++){const u=i/n*2-1,v=j/n*2-1;
   const q=[nrm[0]+a[0]*u+b[0]*v,nrm[1]+a[1]*u+b[1]*v,nrm[2]+a[2]*u+b[2]*v];
   const c=[Math.max(-hx,Math.min(hx,q[0]*(w/2))),Math.max(-hy,Math.min(hy,q[1]*(h/2))),Math.max(-hz,Math.min(hz,q[2]*(d/2)))];
   let dv=[q[0]*(w/2)-c[0],q[1]*(h/2)-c[1],q[2]*(d/2)-c[2]];let dn=V3.norm(dv);if(V3.len(dv)<1e-6)dn=nrm;
   P.push(c[0]+dn[0]*r,c[1]+dn[1]*r,c[2]+dn[2]*r);N.push(...dn);U.push((u+1)/2,(v+1)/2)}
  for(let j=0;j<n;j++)for(let i=0;i<n;i++){const k=base+j*(n+1)+i;I.push(k,k+1,k+n+1,k+1,k+n+2,k+n+1)}}
 // fix winding: ensure outward by checking
 for(let t=0;t<I.length;t+=3){const a=I[t]*3,b=I[t+1]*3,c=I[t+2]*3;const e1=[P[b]-P[a],P[b+1]-P[a+1],P[b+2]-P[a+2]],e2=[P[c]-P[a],P[c+1]-P[a+1],P[c+2]-P[a+2]];const cr=V3.cross(e1,e2);
  if(V3.dot(cr,[N[a],N[a+1],N[a+2]])<0){const x=I[t+1];I[t+1]=I[t+2];I[t+2]=x}}
 return mkGeo(P,N,U,I)}
function gTorus(R,r,ts=40,rs=14){const P=[],N=[],U=[],I=[];for(let j=0;j<=rs;j++)for(let i=0;i<=ts;i++){const u=i/ts*Math.PI*2,v=j/rs*Math.PI*2;
 const c=[Math.cos(u)*R,Math.sin(u)*R,0];const n=[Math.cos(v)*Math.cos(u),Math.cos(v)*Math.sin(u),Math.sin(v)];P.push(c[0]+n[0]*r,c[1]+n[1]*r,c[2]+n[2]*r);N.push(...n);U.push(i/ts,j/rs)}
 for(let j=0;j<rs;j++)for(let i=0;i<ts;i++){const a=j*(ts+1)+i,b=a+ts+1;I.push(a,a+1,b,a+1,b+1,b)}return mkGeo(P,N,U,I)}
function gPlane(w,h){return mkGeo([-w/2,-h/2,0,w/2,-h/2,0,w/2,h/2,0,-w/2,h/2,0],[0,0,1,0,0,1,0,0,1,0,0,1],[0,0,1,0,1,1,0,1],[0,1,2,0,2,3])}
function gCone(r,h,seg=20){return gCyl(0.001,r,h,seg,true)}
const G3={sphere:()=>GEO.sphere||(GEO.sphere=gSphere()),cyl:()=>GEO.cyl||(GEO.cyl=gCyl(.5,.5,1)),cone:()=>GEO.cone||(GEO.cone=gCone(.5,1)),
 box:(r=.04)=>GEO['box'+r]||(GEO['box'+r]=gRBox(1,1,1,r)),plane:()=>GEO.plane||(GEO.plane=gPlane(1,1)),
 torus:(k=.08)=>GEO['tor'+k]||(GEO['tor'+k]=gTorus(.5,k*.5)),
 rbox:(w,h,d,r)=>{const k=[w,h,d,r].join('_');return GEO[k]||(GEO[k]=gRBox(w,h,d,r))}};

// ---------- materials / nodes ----------
const hex=h=>{h=h.replace('#','');return[parseInt(h.slice(0,2),16)/255,parseInt(h.slice(2,4),16)/255,parseInt(h.slice(4,6),16)/255]};
function Mat(color,o={}){return Object.assign({c:hex(color),emis:[0,0,0],unlit:0,tex:null,alpha:1,outline:1,ow:3,rim:.15,spec:0,blend:0},o,{c:hex(color)},o.emis?{emis:Array.isArray(o.emis)?o.emis:hex(o.emis)}:{})}
class Node{constructor(geo,mat){this.geo=geo||null;this.mat=mat||null;this.p=[0,0,0];this.r=[0,0,0];this.s=[1,1,1];this.q=null;this.kids=[];this.vis=true}
 add(n){this.kids.push(n);return n}
 set(p,r,s){if(p)this.p=p;if(r)this.r=r;if(s)this.s=Array.isArray(s)?s:[s,s,s];return this}
 clear(){this.kids.length=0}}
const N3=(geo,mat,p,r,s)=>{const n=new Node(geo,mat);return n.set(p,r,s)};
const Grp=(p,r,s)=>new Node(null,null).set(p,r,s);

// ---------- renderer ----------
const VS=`attribute vec3 aP;attribute vec3 aN;attribute vec2 aUV;uniform mat4 uVP;uniform mat4 uM;uniform mat3 uNM;uniform vec2 uPx;uniform float uOut;
varying vec3 vN;varying vec3 vW;varying vec2 vUV;
void main(){vec4 w=uM*vec4(aP,1.0);vec3 nw=normalize(uNM*aN);vec4 c=uVP*w;
 if(uOut>0.5){vec4 nc=uVP*vec4(nw,0.0);vec2 d=normalize(nc.xy*vec2(1080.0,1920.0)+vec2(1e-5));c.xy+=d*uPx*c.w;}
 vN=nw;vW=w.xyz;vUV=aUV;gl_Position=c;}`;
const FS=`precision highp float;varying vec3 vN;varying vec3 vW;varying vec2 vUV;
uniform vec3 uCol;uniform vec3 uEm;uniform float uUnlit;uniform float uAlpha;uniform float uRim;uniform float uOut;uniform vec3 uOutCol;
uniform vec3 uL;uniform vec3 uKey;uniform vec3 uSky;uniform vec3 uGnd;uniform vec3 uCam;uniform vec3 uPL;uniform vec3 uPC;uniform float uPR;
uniform sampler2D uT;uniform float uHasT;
void main(){
 if(uOut>0.5){gl_FragColor=vec4(uOutCol,1.0);return;}
 vec3 base=uCol;float al=uAlpha;
 if(uHasT>0.5){vec4 t=texture2D(uT,vUV);base=mix(base,t.rgb,t.a);al*= (uHasT>1.5)?t.a:1.0;}
 if(uUnlit>0.5){gl_FragColor=vec4(base+uEm,al);return;}
 vec3 n=normalize(vN);if(!gl_FrontFacing)n=-n;
 float d=dot(n,normalize(uL));
 float band=smoothstep(-0.1,0.18,d)*0.55+smoothstep(0.3,0.6,d)*0.45;
 vec3 amb=mix(uGnd,uSky,n.y*0.5+0.5);
 vec3 pl=uPL-vW;float pd=length(pl);float pa=max(0.0,1.0-pd/uPR);pa*=pa;float pb=max(0.0,dot(n,pl/pd))*0.7+0.3;
 vec3 V=normalize(uCam-vW);float rim=pow(1.0-max(dot(n,V),0.0),3.0)*uRim;
 vec3 col=base*(amb+uKey*band+uPC*pa*pb)+uEm+rim*uKey*0.6;
 gl_FragColor=vec4(col,al);}`;
class R3{
 constructor(canvas){const gl=this.gl=canvas.getContext('webgl',{antialias:true,preserveDrawingBuffer:true,alpha:false});
  const mk=(t,s)=>{const sh=gl.createShader(t);gl.shaderSource(sh,s);gl.compileShader(sh);if(!gl.getShaderParameter(sh,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(sh));return sh};
  const p=this.prog=gl.createProgram();gl.attachShader(p,mk(gl.VERTEX_SHADER,VS));gl.attachShader(p,mk(gl.FRAGMENT_SHADER,FS));gl.linkProgram(p);gl.useProgram(p);
  this.loc={};for(const n of['uVP','uM','uNM','uPx','uOut','uCol','uEm','uUnlit','uAlpha','uRim','uOutCol','uL','uKey','uSky','uGnd','uCam','uPL','uPC','uPR','uT','uHasT'])this.loc[n]=gl.getUniformLocation(p,n);
  this.a={P:gl.getAttribLocation(p,'aP'),N:gl.getAttribLocation(p,'aN'),U:gl.getAttribLocation(p,'aUV')};
  this.bufs=new Map();this.texs=new Map();
  this.light={dir:[-.45,.8,.6],key:[.85,.8,.75],sky:[.62,.6,.7],gnd:[.45,.4,.42],pl:[0,0,0],pc:[0,0,0],pr:1};
  this.clear=[.1,.08,.2];this.fov=36;}
 buf(g){let b=this.bufs.get(g);if(!b){const gl=this.gl,mk=(d,t)=>{const x=gl.createBuffer();gl.bindBuffer(t,x);gl.bufferData(t,d,gl.STATIC_DRAW);return x};b={P:mk(g.P,gl.ARRAY_BUFFER),N:mk(g.N,gl.ARRAY_BUFFER),U:mk(g.U,gl.ARRAY_BUFFER),I:mk(g.I,gl.ELEMENT_ARRAY_BUFFER),n:g.I.length};this.bufs.set(g,b)}return b}
 tex(canvasOrImg,key){const gl=this.gl;let t=this.texs.get(key);if(!t){t=gl.createTexture();this.texs.set(key,t)}gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,true);
  gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,canvasOrImg);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);return t}
 collect(n,pm,out){if(!n.vis)return;const q=n.q||quatE(n.r[0],n.r[1],n.r[2]);const m=M4.mul(pm,M4.trs(n.p,q,n.s));if(n.geo&&n.mat)out.push([n,m]);for(const k of n.kids)this.collect(k,m,out)}
 draw(root,cam){ // cam: {pos,target,fov,roll}
  const gl=this.gl,L=this.loc;const VW=cam.vw||1080;gl.viewport(0,0,VW,1920);gl.clearColor(...this.clear,1);gl.enable(gl.DEPTH_TEST);gl.depthFunc(gl.LEQUAL);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);
  const vp=M4.mul(M4.persp((cam.fov||this.fov)*Math.PI/180,VW/1920,.05,200),M4.look(cam.pos,cam.target));
  gl.uniformMatrix4fv(L.uVP,false,vp);const l=this.light;gl.uniform3fv(L.uL,l.dir);gl.uniform3fv(L.uKey,l.key);gl.uniform3fv(L.uSky,l.sky);gl.uniform3fv(L.uGnd,l.gnd);gl.uniform3fv(L.uCam,cam.pos);gl.uniform3fv(L.uPL,l.pl);gl.uniform3fv(L.uPC,l.pc);gl.uniform1f(L.uPR,l.pr);
  const list=[];this.collect(root,M4.id(),list);
  const op=list.filter(([n])=>n.mat.alpha>=1&&!n.mat.blend),tr=list.filter(([n])=>n.mat.alpha<1||n.mat.blend);
  gl.enable(gl.CULL_FACE);gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
  const bind=(g)=>{const b=this.buf(g);gl.bindBuffer(gl.ARRAY_BUFFER,b.P);gl.enableVertexAttribArray(this.a.P);gl.vertexAttribPointer(this.a.P,3,gl.FLOAT,false,0,0);
   gl.bindBuffer(gl.ARRAY_BUFFER,b.N);gl.enableVertexAttribArray(this.a.N);gl.vertexAttribPointer(this.a.N,3,gl.FLOAT,false,0,0);
   gl.bindBuffer(gl.ARRAY_BUFFER,b.U);gl.enableVertexAttribArray(this.a.U);gl.vertexAttribPointer(this.a.U,2,gl.FLOAT,false,0,0);gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,b.I);return b};
  const pass=(arr)=>{for(const[n,m]of arr){const mt=n.mat,b=bind(n.geo);gl.uniformMatrix4fv(L.uM,false,m);gl.uniformMatrix3fv(L.uNM,false,M4.nm(m));
   gl.uniform3fv(L.uCol,mt.c);gl.uniform3fv(L.uEm,mt.emis);gl.uniform1f(L.uUnlit,mt.unlit);gl.uniform1f(L.uAlpha,mt.alpha);gl.uniform1f(L.uRim,mt.rim);
   if(mt.tex){gl.activeTexture(gl.TEXTURE0);gl.bindTexture(gl.TEXTURE_2D,mt.tex);gl.uniform1i(L.uT,0);gl.uniform1f(L.uHasT,mt.texAlpha?2:1)}else gl.uniform1f(L.uHasT,0);
   gl.uniform1f(L.uOut,0);gl.cullFace(mt.double?gl.NONE:gl.BACK);if(mt.double)gl.disable(gl.CULL_FACE);else gl.enable(gl.CULL_FACE);
   if(mt.blend){gl.depthMask(false)}gl.drawElements(gl.TRIANGLES,b.n,gl.UNSIGNED_SHORT,0);gl.depthMask(true);
   if(mt.outline&&mt.alpha>=1){gl.enable(gl.CULL_FACE);gl.cullFace(gl.FRONT);gl.uniform1f(L.uOut,1);gl.uniform3fv(L.uOutCol,mt.oc||[.114,.114,.169]);gl.uniform2f(L.uPx,2*mt.ow/1080,2*mt.ow/1920);gl.drawElements(gl.TRIANGLES,b.n,gl.UNSIGNED_SHORT,0);gl.uniform1f(L.uOut,0)}}};
  pass(op);pass(tr);}
}
// render an svg string (or canvas) into a texture: async decode, returns texture
async function svgToCanvas(svg,w,h,scale=2){const key=svg;const c=document.createElement('canvas');c.width=w*scale;c.height=h*scale;
 const img=new Image();img.src='data:image/svg+xml;charset=utf-8,'+encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}">${svg}</svg>`);await img.decode();
 const x=c.getContext('2d');x.drawImage(img,0,0,w*scale,h*scale);return c}
