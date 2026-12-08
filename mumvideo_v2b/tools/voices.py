#!/usr/bin/env python3
"""Trim pauses, speed-fit and place the 17 voice lines. Writes audio/voice_proc/*.wav, audio/voice_timings.json, src/shared/timings.js
Lines are placed at their window start (or right after the previous line if that one overran), tempo is fitted to the window (cap CAP)."""
import subprocess, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A='audio'; P=f'{A}/voice_proc'; os.makedirs(P, exist_ok=True)
def sh(*a): subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
CAP=1.42; NEXT=0.05
FAST={7,8,9,13,14,15,16,17}  # packed exchanges: cap 1.5
MINT={14:1.5,16:1.5}
EARLY={7:9.95,13:29.3,14:30.1,15:31.2,16:32.0,17:32.7}  # may start a hair before the window if the previous line ended early
# id, speaker, file, text, window(start,end), words(ElevenLabs timestamps, bracket tags removed)
L=[
 (1,'narrator','01_narrator','This is Dima. He believes this is a secret.',(0.2,3.0),[('This', 0, 0.24), ('is', 0.32, 0.48), ('Dima.', 0.56, 1.2), ('He', 1.44, 1.6), ('believes', 1.68, 2.16), ('this', 2.32, 2.48), ('is', 2.52, 2.56), ('a', 2.64, 2.8), ('secret.', 3.08, 3.68)]),
 (2,'mama','02_mum',"How's the essay?",(3.2,4.2),[("How's", 0, 0.279), ('the', 0.348, 0.43), ('essay?', 0.511, 1.161)]),
 (3,'dima','03_dima','Done.',(4.4,5.1),[('Done.',.32,.96)]),
 (4,'mama','04_mum',"The cutout doesn't have a mouth, Dima.",(5.5,7.7),[('The', 0, 0.163), ('cutout', 0.221, 0.65), ("doesn't", 0.697, 0.987), ('have', 1.022, 1.184), ('a', 1.219, 1.254), ('mouth,', 1.324, 1.637), ('Dima.', 1.672, 2.322)]),
 (5,'mama','05_mum','Put the controller down.',(8.2,9.3),[('Put', 0, 0.221), ('the', 0.255, 0.325), ('controller', 0.383, 0.894), ('down.', 0.964, 1.393)]),
 (6,'dima','06_dima','How?!',(9.4,9.9),[('How?!',1.147,1.6)]),
 (7,'mama','07_mum',"I'm in aisle 6. I can feel it.",(10.0,11.4),[("I'm", 0, 0.163), ('in', 0.221, 0.29), ('aisle', 0.383, 0.615), ('6.', 0.662, 1.115), ('I', 1.358, 1.416), ('can', 1.509, 1.649), ('feel', 1.707, 1.927), ('it.', 1.974, 2.368)]),
 (8,'narrator','08_narrator','Dima had become a box.',(11.6,12.8),[('Dima', 0, 0.48), ('had', 0.64, 0.8), ('become', 0.88, 1.12), ('a', 1.16, 1.2), ('box.', 1.28, 2.08)]),
 (9,'mama','09_mum','The box is breathing.',(13.0,14.0),[('The', 0, 0.174), ('box', 0.244, 0.511), ('is', 0.58, 0.673), ('breathing.', 0.743, 1.533)]),
 (10,'dima','10_dima',"...It's asking me questions.",(17.0,19.2),[("It's",.08,.32),('asking',.4,.72),('me',.8,.96),('questions.',1.04,1.9)]),
 (11,'dima','11_dima','Fine.',(20.2,20.7),[('Fine.',1.04,1.6)]),
 (12,'narrator','12_narrator','For once, he forgot to hide.',(23.0,24.8),[('For',.162,.322),('once,',.402,.962),('he',1.122,1.282),('forgot',1.482,1.682),('to',1.762,1.842),('hide.',2.042,2.55)]),
 (13,'mama','13_mum',"Where's the lie?",(29.4,30.2),[("Where's", 0, 0.325), ('the', 0.372, 0.464), ('lie?', 0.534, 1.115)]),
 (14,'dima','14_dima',"There isn't one.",(30.3,31.0),[('There',.56,.72),("isn't",.8,1.12),('one.',1.2,1.75)]),
 (15,'mama','15_mum','...Who are you?',(31.4,32.2),[('Who', 0, 0.569), ('are', 0.639, 0.766), ('you?', 0.824, 1.3)]),
 (16,'dima','16_dima','Your son.',(32.4,32.9),[('Your',.24,.48),('son.',.64,1.2)]),
 (17,'mama','17_mum',"Tamara. He's being honest. Call the police.",(33.2,34.9),[('Tamara.', 0, 0.615), ("He's", 0.859, 1.01), ('being', 1.068, 1.265), ('honest.', 1.324, 1.707), ('Call', 1.73, 1.904), ('the', 1.962, 2.032), ('police.', 2.09, 2.833)]),
]
for _i,_l in enumerate(L):
    _w=list(_l[5]); a,b=_w[-1][1],_w[-1][2]
    if b-a>0.62: _w[-1]=(_w[-1][0],a,a+0.62)
    L[_i]=_l[:5]+(_w,)
GAP=0.06; BREAK=0.16; PA=0.03; PB=0.05
out=[]; prev_end=0
for (i,spk,f,text,win,words) in L:
    groups=[[words[0]]]
    for w in words[1:]:
        (groups[-1].append(w) if w[1]-groups[-1][-1][2]<=BREAK else groups.append([w]))
    sil=f'{P}/sil.wav'; sh('ffmpeg','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(GAP),sil)
    parts=[]; nw=[]; off=0.0
    for gi,g in enumerate(groups):
        s=max(0,g[0][1]-PA); e=g[-1][2]+PB; p=f'{P}/{f}_g{gi}.wav'
        sh('ffmpeg','-y','-i',f'{A}/voice/{f}.mp3','-ss',f'{s}','-to',f'{e}','-ar','44100','-ac','1',p)
        parts+= [p]+([sil] if gi<len(groups)-1 else [])
        for w in g: nw.append((w[0],off+w[1]-s,off+min(w[2],e)-s))
        off+=(e-s)+(GAP if gi<len(groups)-1 else 0)
    nat=off
    start=max(EARLY.get(i,win[0]),prev_end+NEXT) if i in EARLY else max(win[0],prev_end+NEXT if prev_end>win[0]-NEXT else win[0])
    T=round(max(MINT.get(i,1.0),min(1.7 if i in FAST else CAP,nat/max(.3,win[1]-start))),2)
    lst=f'{P}/{f}_list.txt'; open(lst,'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    ofile=f'{P}/{f}.wav'
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-af',f'atempo={T}',ofile)
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',ofile]))
    words_final=[{'w':w,'start':round(start+a/T,3),'end':round(start+b/T,3)} for (w,a,b) in nw]
    end=round(start+dur,3); prev_end=end
    out.append({'id':i,'speaker':spk,'text':text,'file':f'voice_proc/{f}.wav','window':list(win),'start':round(start,3),'end':end,'tempo':T,
        'inside_window': win[0]-0.001<=start and end<=win[1]+0.001,'words':words_final})
json.dump({'lines':out},open(f'{A}/voice_timings.json','w'),indent=1)
js='window.VT='+json.dumps([{ 'speaker':o['speaker'],'start':o['words'][0]['start'],'end':o['words'][-1]['end'],'id':o['id']} for o in out])+';\n'
js+='window.VW='+json.dumps([dict(id=o['id'],speaker=o['speaker'],w=w['w'],start=w['start'],end=w['end']) for o in out for w in o['words']])+';\n'
open('src/shared/timings.js','w').write(js)
for o in out: print(o['id'],o['speaker'],o['start'],o['end'],o['window'],'T=%.2f'%o['tempo'],'OK' if o['inside_window'] else 'OUTSIDE(+%.2f)'%(o['end']-o['window'][1]))
