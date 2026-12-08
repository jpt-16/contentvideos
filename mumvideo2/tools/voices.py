#!/usr/bin/env python3
"""Trim pauses, speed-fit and place every voice line. Writes audio/voice_proc/*.wav and audio/voice_timings.json"""
import subprocess, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A='audio'; P=f'{A}/voice_proc'; os.makedirs(P, exist_ok=True)
def sh(*a): subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
# id, speaker, file, text, window(start,end), place_start, tempo, words(from ElevenLabs word timestamps, tags removed)
L=[
 (1,'narrator','01_narrator','One bad grade. Mum had a conversation.',(0.2,3.0),0.2,1.15,[('One',0,.32),('bad',.48,.72),('grade.',.88,1.36),('Mum',2,2.24),('had',2.32,2.4),('a',2.48,2.52),('conversation.',2.56,3.68)]),
 (2,'mum','02_mum','We need to talk about your future.',(3.3,6.0),3.4,1.0,[('We',.16,.32),('need',.4,.48),('to',.56,.64),('talk',.76,.88),('about',.96,1.12),('your',1.24,1.36),('future.',1.6,2.08)]),
 (3,'narrator','03_narrator',"Phone confiscated. Cousin's perfect grades, framed. One very long sigh.",(8.2,13.95),8.2,1.22,[('Phone',0,.32),('confiscated.',.48,1.56),("Cousin's",1.84,2.32),('perfect',2.56,2.8),('grades,',2.88,3.64),('framed.',3.84,4.88),('One',4.96,5.2),('very',5.44,5.76),('long',5.92,6.24),('sigh.',6.4,7.2)]),
 (4,'narrator','04_narrator','Another essay. Another bad grade. What would happen?',(14.2,18.6),14.2,1.0,[('Another',0,.48),('essay.',.56,1.32),('Another',1.6,2),('bad',2.16,2.4),('grade.',2.56,3.04),('What',3.6,3.76),('would',3.84,3.92),('happen?',4,4.72)]),
 (5,'leo','05_leo',"It's about my dog.",(19.7,21.9),19.8,1.0,[("It's",.48,.72),('about',.88,1.04),('my',1.12,1.28),('dog.',1.36,2)]),
 (6,'narrator','06_narrator','He wrote every word himself.',(22.3,24.9),22.4,1.0,[('He',0,.16),('wrote',.24,.56),('every',.64,.88),('word',1.04,1.36),('himself.',1.48,2.4)]),
 (7,'mum','07_mum','Hand it over.',(25.2,26.6),25.3,1.05,[('Hand',.16,.4),('it',.52,.64),('over.',.72,1.44)]),
 (8,'narrator','08_narrator','Mum reads. Every. Single. Word.',(27.0,30.0),27.0,1.1,[('Mum',0,.4),('reads.',.48,1.2),('Every.',1.44,2.08),('Single.',2.16,2.88),('Word.',3.12,3.68)]),
 (9,'mum','09_mum','Who taught you to write like this?',(30.4,33.2),30.5,1.0,[('Who',.24,.48),('taught',.56,.8),('you',.88,.96),('to',1.04,1.12),('write',1.2,1.44),('like',1.52,1.68),('this?',1.76,2.32)]),
 (10,'leo','10_leo','Me?',(33.3,34.7),33.4,1.0,[('Me?',.32,1.04)]),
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
js+='window.VW='+json.dumps([dict(id=o['id'],speaker=o['speaker'],w=w['w'],start=w['start'],end=w['end']) for o in out for w in o['words']])+';\n'
open('src/shared/timings.js','w').write(js)
for o in out: print(o['id'],o['speaker'],o['start'],o['end'],o['window'],'OK' if o['inside_window'] else 'OUTSIDE')
