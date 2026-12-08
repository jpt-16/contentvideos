#!/usr/bin/env python3
# Builds audio/mixed_master.wav from voice_proc/*.wav + sfx/*.mp3 (no music). Writes audio/sfx_schedule.json.
import json,subprocess,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=R+'/audio'
V=json.load(open(A+'/voice_timings.json'))['lines']
# (file, time, gain_dB, max_dur, tempo, note)
SFX=[('clock',0.0,-10,1.0,1,'wall clock ticking'),('whoosh_zoom',0.1,-9,0.5,1,'snap-out zoom'),('riser',2.4,-9,0.6,1,'low rumble riser'),
 ('books',3.6,-9,0.6,1,'five book pops (matches pop-in at shot2 t=0.6)'),('radar',5.4,-10,0.9,1,'radar ping sting (radar rings at 5.4)'),('creak',6.0,-9,1.0,1,'door creak'),('gulp',7.6,-9,0.8,1,'nervous gulp'),
 ('vent',9.1,-9,1.0,1,'vent slats clang shut'),('squelch',9.4,-9,0.8,1,'wet footstep squelch'),('tvstatic',10.8,-11,0.5,1,'tv static blip'),('lamp',12.2,-9,1.0,1,'glass lamp ting'),('stinger',13.7,-8,1.0,1,'stinger + whoosh (slam zoom)'),
 ('thud',9.3,-10,0.4,1,'impact thud'),('thud',10.7,-10,0.4,1,'impact thud'),('thud',12.1,-10,0.4,1,'impact thud'),('thud',13.65,-10,0.4,1,'impact thud'),
 ('click',14.4,-9,0.4,1,'laptop click'),('bubble_pop',15.2,-9,0.5,1,'chat bubble pop'),('typing_dots',16.45,-10,1.0,1,'three typing-dot blips'),('notif',17.4,-10,0.9,1,'notification ping'),
 ('keyboard',19.5,-11,1.5,1,'keyboard typing burst'),('dog_bark',21.2,-11,0.5,1,'dog bark far away (flashback dog appears 21.2)'),('dog_whine',21.7,-11,1.0,1,'cartoon dog whine'),('notif',22.0,-10,0.9,1,'notification ping (second question)'),('keyboard',23.0,-11,1.5,1.35,'faster typing'),
 ('radar',24.2,-15,0.9,1,'faint radar ping'),('radar',24.6,-15,0.9,1,'faint radar ping'),('door_slam',25.0,-7,1.0,1,'door slam'),('mag_swoosh',27.3,-9,0.8,1,'magnifier swoosh (sweep starts 27.3)'),
 ('gear_beeps',28.3,-10,1.0,1,'gear + progress beeps (progress bar 28.3-29.3)'),('ding',29.3,-8,1.0,1,'success ding (result at 29.3)'),('bass_drop',29.75,-7,1.0,1,'bass drop impact'),
 ('chair_creak',30.0,-11,1.0,1,'chair creak'),('swish',30.1,-11,0.4,1,'head-whip swish'),('swish',30.6,-11,0.4,1,'head-whip swish'),
 ('phone_taps',32.8,-10,1.2,1,'phone typing taps (typing 32.8-34.0)'),('send_whoosh',34.0,-10,0.9,1,'send whoosh (message sent at 34.0)'),('notif',34.3,-12,0.35,1,'soft ping')]
json.dump([dict(file=s[0],time=s[1],gain_db=s[2],max_dur=s[3],tempo=s[4],note=s[5]) for s in SFX],open(A+'/sfx_schedule.json','w'),indent=1)
ins=[];fc=[];lab=[]
def add(path,t,gain,dur,tempo=1,extra=''):
    i=len(ins)//2;ins.extend(['-i',path]);ms=int(round(t*1000))
    ch=f"[{i}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    if tempo!=1:ch+=f",atempo={tempo}"
    if dur:ch+=f",atrim=0:{dur},afade=t=out:st={max(dur-.1,0):.3f}:d=0.1"
    if extra:ch+=","+extra
    ch+=f",volume={gain}dB,adelay={ms}|{ms}[a{i}]";fc.append(ch);lab.append(f"[a{i}]")
for l in V:
    extra=''
    if l['speaker']=='mum' and l['id']==3: extra='lowpass=f=3200,volume=-1.5dB'  # off-screen, slightly muffled
    add(A+'/'+l['file'],l['start'],0,None,1,extra)
for f,t,g,d,tp,_ in SFX: add(f"{A}/sfx/{f}.mp3",t,g,d,tp)
fc.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad=whole_dur=35,atrim=0:35[mix]")
def run(filt,out):
    cmd=['ffmpeg','-y','-loglevel','info' if 'print_format' in filt else 'error']+ins+['-filter_complex',';'.join(fc+[filt]),'-map','[o]']+out
    return subprocess.run(cmd,capture_output=True,text=True)
# pass 1: measure
p=run("[mix]loudnorm=I=-14:TP=-1.7:LRA=11:print_format=json[o]",['-f','null','-'])
print(p.stderr[-600:]) if '{' not in p.stderr else None
txt=p.stderr[p.stderr.rfind('{'):p.stderr.rfind('}')+1]
m=json.loads(txt)
ln=f"loudnorm=I=-14:TP=-1.7:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
p=run(f"[mix]{ln},aresample=48000,aformat=channel_layouts=stereo,volume=enable='gte(t,34.7)':volume=0,atrim=0:35,asetpts=N/SR/TB[o]",['-ar','48000','-c:a','pcm_s16le',A+'/mixed_master.wav'])
print(p.stderr or 'mix ok',m['input_i'])
