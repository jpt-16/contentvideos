#!/usr/bin/env python3
# Builds audio/mixed_master.wav from voice_proc/*.wav + sfx/*.mp3 (+ optional ElevenLabs music) . Writes audio/sfx_schedule.json
import json,subprocess,sys,os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=R+'/audio'
V=json.load(open(A+'/voice_timings.json'))['lines']
# (file, time, gain_dB, max_dur, tempo, note)  -- times in FINAL-video seconds; SFX sit 6-10 dB under the voices
SFX=[('clock',0.0,-10,1.0,1,'wall clock ticking'),('whoosh_zoom',0.1,-10,.5,1,'zoom snap whoosh'),('shh',0.7,-13,1.0,1,'whispered shh (glances)'),('riser',2.5,-10,.55,1,'riser into the window glint'),
 ('cutout_scrape',3.0,-9,1.2,1,'cutout scrape'),('creak',3.25,-11,1.0,1,'door creak (Mama legs at doorway)'),('radar',5.45,-14,.9,1,'radar ping (Mama notices)'),('record_scratch',7.6,-8,.9,1,'record scratch'),
 ('phone_ring',8.0,-10,1.0,1,'phone ring'),('pa_ding',8.1,-12,1.3,1,'store PA ding'),('swish',8.4,-11,.4,1,'whip pan to aisle 6'),('swish',9.3,-11,.4,1,'whip pan back'),('swish',10.0,-11,.4,1,'whip pan to aisle 6'),
 ('rustle',11.3,-13,.8,1,'cardboard rustle'),('swish',11.5,-11,.4,1,'whip pan to the room'),('thud',11.55,-8,.4,1,'impact thud (Dima becomes a box)'),('door_swing',12.5,-10,.9,1,'door swing (Mama enters)'),('box_wheeze',13.1,-13,.9,1,'wheezy breathing in a box'),
 ('trombone',13.8,-12,1.2,1,'sad trombone'),
 ('click',14.8,-10,.3,1,'bookmark click'),('bubble_pop',14.85,-12,.4,1,'Carnile panel pop'),('keyboard',15.2,-11,.9,1,'typing the request'),('bubble_pop',16.0,-9,.5,1,'request bubble'),('typing_dots',16.2,-12,.35,1,'typing dots'),('notif',17.0,-10,.9,1,'reply ping'),
 ('whoosh_zoom',19.6,-10,.4,1,'whoosh to next scene'),
 ('keyboard',20.8,-11,1.3,1,'typing the answer'),('send_whoosh',22.15,-12,.5,1,'send'),('whoosh_zoom',22.3,-10,.4,1,'iris close'),('dog_bark',22.6,-11,.5,1,'flashback dog bark'),('dog_whine',22.9,-11,.8,1,'dog whine'),('whoosh_zoom',23.4,-10,.4,1,'iris close'),('notif',23.9,-10,.9,1,'second question ping'),('keyboard',23.95,-12,1.0,1.35,'faster keyboard'),('radar',24.5,-15,.9,1,'faint radar'),
 ('door_slam',25.4,-7,1.0,1,'door slam'),('mag_swoosh',26.5,-9,.8,1,'magnifier swoosh'),('mag_swoosh',27.3,-11,.8,1,'second sweep'),('gear_beeps',27.7,-10,1.2,1,'scanner gears and beeps'),('ding',29.0,-8,1.0,1,'success ding'),('bass_drop',29.05,-7,1.0,1,'bass drop (100% ORIGINAL)'),
 ('chair_creak',31.0,-11,1.0,1,'chair creak'),('swish',31.25,-10,.4,1,'head swish'),('squelch',31.4,-13,.4,1,'bun slips'),('phone_swish',32.85,-10,.5,1,'phone swish (phone raised)'),('phone_buzz',34.6,-10,.1,1,'phone buzz')]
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
