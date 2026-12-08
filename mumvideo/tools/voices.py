#!/usr/bin/env python3
"""Trim pauses, speed-fit and place every voice line. Writes audio/voice_proc/*.wav and audio/voice_timings.json"""
import subprocess, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A='audio'; P=f'{A}/voice_proc'; os.makedirs(P, exist_ok=True)
def sh(*a): subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
# id, speaker, file, text, window(start,end), place_start, tempo, words(from ElevenLabs word timestamps, tags removed)
L=[
 (1,'narrator','01_narrator','Leo has one rule: Mum cannot find out.',(0.2,2.9),0.2,1.25,[('Leo',.08,.32),('has',.4,.64),('one',.72,.88),('rule:',.96,1.52),('Mum',1.68,1.92),('cannot',2.08,2.48),('find',2.56,2.72),('out.',2.8,3.36)]),
 (2,'narrator','02_narrator','Fake studying. Five decoy textbooks.',(3.1,5.8),3.1,1.12,[('Fake',.08,.24),('studying.',.32,1.0),('Five',1.2,1.44),('decoy',1.52,1.84),('textbooks.',1.92,2.88)]),
 (3,'mum','03_mum',"How's the essay?",(6.0,6.9),6.0,1.3,[("How's",.08,.32),('the',.36,.4),('essay?',.48,1.12)]),
 (4,'leo','04_leo','Done!',(7.0,7.6),7.0,1.25,[('Done!',.32,.96)]),
 (5,'narrator','05_narrator','Mum has found out about everything. Every time.',(8.2,11.0),8.2,1.2,[('Mum',.16,.32),('has',.4,.48),('found',.6,.72),('out',.8,.88),('about',1.04,1.2),('everything.',1.28,2.04),('Every',2.24,2.56),('time.',2.8,3.28)]),
 (6,'narrator','06_narrator','Leo opens one chat.',(14.3,15.8),14.3,1.2,[('Leo',.08,.32),('opens',.4,.72),('one',.8,.96),('chat.',1.04,1.68)]),
 (7,'narrator','07_narrator','He forgot to hide.',(22.4,24.0),22.4,1.1,[('He',.08,.16),('forgot',.24,.56),('to',.64,.72),('hide.',.92,1.52)]),
 (8,'mum','08_mum','Hand it over.',(25.2,26.6),25.3,1.05,[('Hand',.16,.4),('it',.52,.64),('over.',.72,1.44)]),
 (9,'narrator','09_narrator','Mum scans it like a detective. Nothing.',(27.2,29.9),27.2,1.15,[('Mum',.08,.32),('scans',.4,.72),('it',.8,.88),('like',.96,1.04),('a',1.067,1.093),('detective.',1.12,2.08),('Nothing.',2.32,2.96)]),
 (10,'mum','10_mum','Who wrote this?',(30.0,31.0),30.0,1.2,[('Who',.08,.24),('wrote',.28,.56),('this?',.72,1.12)]),
 (11,'leo','11_leo','I did.',(31.0,31.8),31.0,1.15,[('I',.432,.48),('did.',.68,1.12)]),
 (12,'mum','12_mum','Nothing. What did you use?',(31.75,33.4),31.78,1.32,[('Nothing.',.16,.84),('What',1.04,1.2),('did',1.28,1.36),('you',1.44,1.52),('use?',1.72,2.08)]),
 (13,'leo','13_leo','It just asked me questions.',(33.3,34.7),33.34,1.3,[('It',.16,.32),('just',.4,.56),('asked',.64,.84),('me',.88,.96),('questions.',1.04,1.84)]),
]
GAP=0.12; BREAK=0.2; PA=0.03; PB=0.06
out=[]
for (i,spk,f,text,win,start,T,words) in L:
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
    lst=f'{P}/{f}_list.txt'; open(lst,'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    ofile=f'{P}/{f}.wav'
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-af',f'atempo={T}',ofile)
    dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',ofile]))
    words_final=[{'w':w,'start':round(start+a/T,3),'end':round(start+b/T,3)} for (w,a,b) in nw]
    end=round(start+dur,3)
    out.append({'id':i,'speaker':spk,'text':text,'file':f'voice_proc/{f}.wav','window':list(win),'start':start,'end':end,'tempo':T,
        'inside_window': win[0]-0.001<=start and end<=win[1]+0.001,'words':words_final})
json.dump({'lines':out},open(f'{A}/voice_timings.json','w'),indent=1)
js='window.VT='+json.dumps([{ 'speaker':o['speaker'],'start':o['words'][0]['start'],'end':o['words'][-1]['end'],'id':o['id']} for o in out])+';\n'
open('src/shared/timings.js','w').write(js)
for o in out: print(o['id'],o['speaker'],o['start'],o['end'],o['window'],'OK' if o['inside_window'] else 'OUTSIDE')
