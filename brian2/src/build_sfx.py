"""Procedural placeholder SFX (numpy -> 48k mono WAV). Deterministic; no external service.
Swap for library/ElevenLabs sounds if you prefer. Usage: python3 src/build_sfx.py"""
import numpy as np, wave, os, json
SR=48000; rng=np.random.default_rng(7)
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','audio','sfx')
os.makedirs(OUT,exist_ok=True)
def t(d): return np.arange(int(SR*d))/SR
def env(x,a=.005,r=.1):
    n=len(x); e=np.ones(n); na=max(1,int(a*SR)); nr=max(1,int(r*SR))
    e[:na]=np.linspace(0,1,na); e[-nr:]*=np.linspace(1,0,nr); return x*e
def lp(x,k): 
    return np.convolve(x,np.ones(k)/k,mode='same')
def noise(d): return rng.standard_normal(int(SR*d))
def sine(f,d): return np.sin(2*np.pi*np.cumsum(np.broadcast_to(f,(int(SR*d),)))/SR)
def sweep(f0,f1,d): return sine(np.linspace(f0,f1,int(SR*d)),d)
def save(n,x):
    x=x/ (np.abs(x).max()+1e-9)*0.8
    w=wave.open(os.path.join(OUT,n+'.wav'),'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x*32767).astype('<i2').tobytes()); w.close()
S={}
S['room_whirr']=env(lp(noise(2.0),30)*.5+sine(120,2.0)*.2+sweep(200,260,2.0)*.1,.2,.4)
S['phone_vibrate']=env(sine(160,0.6)*(0.6+0.4*np.sign(np.sin(2*np.pi*30*t(.6)))),.01,.05)
S['boom']=env(sweep(110,35,1.4)*np.exp(-3*t(1.4))*1.0+lp(noise(1.4),40)*np.exp(-5*t(1.4)),.002,.3)
S['marker_squeak']=env(sweep(1800,3200,.5)*(0.5+0.5*np.sin(2*np.pi*40*t(.5))),.01,.1)
S['chomp']=env(lp(noise(.25),12)*np.exp(-14*t(.25))+sweep(300,120,.25)*np.exp(-12*t(.25)),.001,.05)
S['gulp']=env(sweep(420,120,.35)*np.exp(-5*t(.35))+sweep(300,90,.35)*.5,.01,.08)
S['glug']=np.concatenate([env(sweep(260+40*i,150,.18)*np.exp(-7*t(.18)),.005,.04) for i in range(3)]+[np.zeros(int(.05*SR))])
S['balloon_creak']=env(sweep(500,900,1.2)*(0.5+0.5*np.sin(2*np.pi*22*t(1.2)))+lp(noise(1.2),6)*.3,.1,.2)
S['crash']=env(noise(1.4)*np.exp(-3.5*t(1.4))+lp(noise(1.4),6)*np.exp(-2*t(1.4)),.001,.3)
S['mug_drop']=env(sweep(900,500,.5)*np.exp(-10*t(.5))+noise(.5)*np.exp(-30*t(.5))*.5,.001,.05)
k=np.zeros(int(SR*2.0))
for st in np.sort(rng.uniform(0,1.85,22)):
    i=int(st*SR); n=int(.025*SR); k[i:i+n]+=noise(.025)*np.exp(-t(.025)*160)
S['keyboard_typing']=k
S['fire_whoosh']=env(lp(noise(1.0),8)*np.hanning(int(SR*1.0))+lp(noise(1.0),60)*.8,.2,.3)
S['sonic_boom']=env(sweep(70,30,1.8)*np.exp(-2*t(1.8))+lp(noise(1.8),30)*np.exp(-3*t(1.8))*.6+noise(1.8)*np.exp(-40*t(1.8))*.9,.001,.4)
S['tear_plink']=env(sine(1568,.6)*np.exp(-7*t(.6)),.001,.1)
d=1.1; S['ding']=env((sine(1318,d)+sine(2637,d)*.4)*np.exp(-3.5*t(d)),.001,.2)
S['confetti']=env(noise(.8)*np.exp(-6*t(.8))*np.sign(np.sin(2*np.pi*70*t(.8))+.3),.001,.2)
S['cheer']=env(lp(noise(2.0),5)*(0.6+0.4*np.sin(2*np.pi*7*t(2.0)))*np.hanning(int(SR*2.0)),.2,.5)
S['joy_scream']=env(sweep(500,1100,1.0)*(0.7+0.3*np.sin(2*np.pi*9*t(1.0)))+sweep(1000,2200,1.0)*.3,.03,.2)
S['hungover_groan']=env(sweep(160,95,1.3)*(0.8+0.2*np.sin(2*np.pi*5*t(1.3)))+lp(noise(1.3),20)*.1,.1,.3)
S['paper_slide']=env(lp(noise(.5),5)*np.hanning(int(SR*.5)),.05,.1)
S['printer']=env(sum(sine(f,1.8) for f in (180,360))*.3*(0.5+0.5*np.sign(np.sin(2*np.pi*14*t(1.8))))+lp(noise(1.8),4)*.3,.05,.2)
for i,(a,b) in enumerate([(300,2200),(2200,350),(500,3000)],1):
    S['whoosh_%d'%i]=env(lp(noise(.45),max(2,int(60-i*14)))*np.hanning(int(SR*.45))+sweep(a,b,.45)*.08,.04,.15)
for n,x in S.items(): save(n,x)
json.dump({n:round(len(x)/SR,2) for n,x in S.items()},open(os.path.join(OUT,'_durations.json'),'w'),indent=1)
print(len(S),'sfx written')
