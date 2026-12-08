#!/usr/bin/env python3
# Builds audio/mixed_master.wav from voice_proc/*.wav + sfx/*.mp3 (+ optional ElevenLabs music) . Writes audio/sfx_schedule.json
import json,subprocess,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=R+'/audio'
V=json.load(open(A+'/voice_timings.json'))['lines']
# (file, time, gain_dB, max_dur, tempo, note)  -- times in FINAL-video seconds; SFX sit 6-10 dB under the voices
SFX=[('clock',0.0,-10,1.0,1,'wall clock ticking'),('whoosh_zoom',0.1,-10,.5,1,'slow push-in whoosh'),('shh',1.0,-13,1.0,1,'whispered shh'),('riser',2.5,-10,.55,1,'rumble riser'),
 ('cutout_scrape',3.0,-9,1.2,1,'cutout scrape'),('creak',3.2,-11,1.0,1,'door creak'),('radar',5.2,-14,.9,1,'radar ping (Mum notices)'),('record_scratch',7.6,-8,.9,1,'record scratch'),
 ('phone_ring',8.0,-10,1.0,1,'phone ring'),('pa_ding',8.1,-12,1.3,1,'store PA ding'),('thud',10.1,-8,.4,1,'impact thud (aisle 6 slam)'),('rustle',9.9,-13,.8,1,'cardboard rustle'),
 ('rustle',11.5,-14,.8,1,'small rustle'),('thud',12.1,-8,.4,1,'impact thud (box)'),('door_swing',12.8,-10,.9,1,'door swing'),('box_wheeze',13.1,-13,.9,1,'wheezy breathing in a box'),
 ('trombone',13.8,-12,1.2,1,'sad trombone'),('thud',13.9,-8,.4,1,'impact thud (glasses zoom)'),
 ('click',14.2,-10,.3,1,'laptop click'),('bubble_pop',14.4,-12,.4,1,'Carnile panel pop'),('keyboard',14.5,-11,1.0,1,'keyboard burst'),('bubble_pop',15.6,-9,.5,1,'request bubble'),('typing_dots',15.65,-12,.35,1,'typing dots'),('notif',15.9,-10,.9,1,'notification ping'),
 ('whoosh_zoom',19.6,-10,.4,1,'whoosh to next scene'),
 ('keyboard',20.8,-11,1.2,1,'slow keyboard'),('dog_bark',22.0,-11,.5,1,'flashback dog bark'),('dog_whine',22.3,-11,.8,1,'dog whine'),('notif',22.8,-10,.9,1,'second question ping'),('keyboard',23.0,-12,1.5,1.35,'faster keyboard'),('radar',24.5,-15,.9,1,'faint radar'),
 ('door_slam',25.0,-7,1.0,1,'door slam'),('mag_swoosh',26.5,-9,.8,1,'magnifier swoosh'),('gear_beeps',28.0,-10,1.0,1,'gear and beeps'),('ding',29.0,-8,1.0,1,'success ding'),('bass_drop',29.1,-7,1.0,1,'bass drop'),
 ('chair_creak',31.0,-11,1.0,1,'chair creak'),('swish',31.1,-10,.4,1,'head swish'),('phone_swish',32.65,-10,.5,1,'phone swish (phone raised)'),('phone_buzz',34.6,-10,.1,1,'phone buzz')]
json.dump([dict(file=s[0],time=s[1],gain_db=s[2],max_dur=s[3],tempo=s[4],note=s[5]) for s in SFX],open(A+'/sfx_schedule.json','w'),indent=1)
EXTRA={2:'lowpass=f=1500,volume=-1dB',3:'asetrate=38400,aresample=48000,atempo=1.25,volume=1dB',5:'highpass=f=300,lowpass=f=3400,volume=2dB',7:'highpass=f=300,lowpass=f=3400,volume=2dB',17:'highpass=f=300,lowpass=f=3400,volume=2dB'}
ins=[];fc=[];lab=[]
def add(path,t,gain,dur,tempo=1,extra='',pre=''):
    i=len(ins)//2;ins.extend(['-i',path]);ms=int(round(t*1000))
    ch=f"[{i}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo"
    if tempo!=1:ch+=f",atempo={tempo}"
    if dur:ch+=f",atrim=0:{dur},afade=t=out:st={max(dur-.1,0):.3f}:d=0.1"
    if extra:ch+=","+extra
    ch+=f",volume={gain}dB,adelay={ms}|{ms}[a{i}]";fc.append(ch);lab.append(f"[a{i}]");return i
for l in V: add(A+'/'+l['file'],l['start'],0,None,1,EXTRA.get(l['id'],''))
for f,t,g,d,tp,_ in SFX: add(f"{A}/sfx/{f}.mp3",t,g,d,tp)
# ---- optional music bed (ElevenLabs): A tense 0-14.5, B calm pad 14-25.5, C fast 25-34.7, ducked -8 dB under voices
music=[(f"{A}/music/music_{k}.mp3",a,b) for k,a,b in (('A',0,14.6),('B',14.0,25.6),('C',25.0,34.7)) if os.path.exists(f"{A}/music/music_{k}.mp3")]
MV=-17  # music base level (dB) before ducking
if music:
    duck='+'.join(f"between(t,{l['start']-.05:.2f},{l['end']+.15:.2f})" for l in V)
    mlab=[]
    for (p,a,b) in music:
        i=len(ins)//2;ins.extend(['-i',p]);ms=int(round(a*1000));d=b-a
        fc.append(f"[{i}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,atrim=0:{d},afade=t=in:st=0:d=0.6,afade=t=out:st={d-.8:.2f}:d=0.8,adelay={ms}|{ms}[m{i}]");mlab.append(f"[m{i}]")
    fc.append(''.join(mlab)+f"amix=inputs={len(mlab)}:normalize=0:duration=longest,apad=whole_dur=35,atrim=0:35,volume='pow(10,({MV}-8*min(1,{duck}))/20)':eval=frame,afade=t=out:st=33.9:d=0.8[music]")
    lab.append('[music]')
fc.append(''.join(lab)+f"amix=inputs={len(lab)}:normalize=0:duration=longest,apad=whole_dur=35,atrim=0:35[mix]")
def run(filt,out):
    cmd=['ffmpeg','-y','-loglevel','info' if 'print_format' in filt else 'error']+ins+['-filter_complex',';'.join(fc+[filt]),'-map','[o]']+out
    return subprocess.run(cmd,capture_output=True,text=True)
p=run("[mix]loudnorm=I=-14:TP=-1.7:LRA=11:print_format=json[o]",['-f','null','-'])
print(p.stderr[-600:]) if '{' not in p.stderr else None
txt=p.stderr[p.stderr.rfind('{'):p.stderr.rfind('}')+1]
m=json.loads(txt)
ln=f"loudnorm=I=-14:TP=-1.7:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true"
p=run(f"[mix]{ln},aresample=48000,aformat=channel_layouts=stereo,volume=enable='gte(t,34.7)':volume=0,atrim=0:35,asetpts=N/SR/TB[o]",['-ar','48000','-c:a','pcm_s16le',A+'/mixed_master.wav'])
print(p.stderr or 'mix ok',m['input_i'],'music' if music else 'no music')
