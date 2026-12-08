#!/usr/bin/env python3
# Builds audio/mixed_master.wav from voice_proc/*.wav + sfx/*.mp3 (no music). Writes audio/sfx_schedule.json.
import json,subprocess,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=R+'/audio'
V=json.load(open(A+'/voice_timings.json'))['lines']
# (file, time, gain_dB, max_dur, tempo, note)
SFX=[('clock',0.0,-10,1.0,1,'wall clock ticking'),('thud',0.3,-8,0.4,1,'paper slap on desk'),('riser',1.6,-10,1.0,1,'ominous rumble'),
 ('stinger',3.1,-9,1.0,1,'flashback sting'),('chair_creak',4.2,-11,1.0,1,'chair creak'),('gulp',5.9,-9,0.8,1,'Leo gulp'),('creak',6.9,-12,1.0,1,'floorboard creak'),('clock',7.2,-12,1.0,1,'clock tick'),('riser',7.5,-10,0.7,1,'tension riser into montage'),
 ('whoosh_zoom',8.3,-9,0.5,1,'Mum hand grabs phone'),('thud',9.5,-8,0.4,1,'CONFISCATED stamp'),('thud',9.85,-9,0.4,1,'frame hits wall'),('ding',11.6,-10,1.0,1,'frame shine'),
 ('vent',13.0,-9,1.0,1,'long inhale'),('riser',13.2,-11,0.9,1,'sigh gust builds'),('vent',13.85,-8,1.0,1,'sigh exhale'),
 ('click',14.4,-9,0.4,1,'laptop click'),('bubble_pop',15.2,-9,0.5,1,'chat panel pop'),('typing_dots',16.45,-10,1.0,1,'typing dots'),('notif',17.4,-10,0.9,1,'Carnile question ping'),
 ('stinger',17.75,-9,0.8,1,'imagination flash'),('whoosh_zoom',17.72,-10,0.4,1,'flash whoosh'),
 ('keyboard',19.5,-11,1.5,1,'typing'),('dog_bark',21.2,-11,0.5,1,'flashback dog bark'),('dog_whine',21.7,-11,1.0,1,'dog whine'),('notif',22.0,-10,0.9,1,'second Carnile question'),('keyboard',23.0,-11,1.5,1.35,'faster typing'),
 ('radar',24.2,-15,0.9,1,'faint radar'),('radar',24.6,-15,0.9,1,'faint radar'),('door_slam',25.0,-7,1.0,1,'door slam'),('mag_swoosh',27.3,-9,0.8,1,'magnifier swoosh'),
 ('gear_beeps',28.3,-10,1.0,1,'gear beeps'),('ding',29.3,-8,1.0,1,'success ding'),('bass_drop',29.75,-7,1.0,1,'bass drop'),
 ('chair_creak',30.1,-11,1.0,1,'chair creak'),('gulp',33.7,-9,0.8,1,'Leo gulp'),('ding',34.0,-12,0.6,1,'soft ding')]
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
    if l['speaker']=='mum' and l['id']==999: extra='lowpass=f=3200,volume=-1.5dB'  # off-screen, slightly muffled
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
