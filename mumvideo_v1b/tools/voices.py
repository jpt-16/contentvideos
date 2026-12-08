#!/usr/bin/env python3
"""Trim pauses, speed-fit and place the 17 voice lines. Writes audio/voice_proc/*.wav, audio/voice_timings.json, src/shared/timings.js
Lines are placed at their window start (or right after the previous line if that one overran), tempo is fitted to the window (cap CAP)."""
import subprocess, json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A='audio'; P=f'{A}/voice_proc'; os.makedirs(P, exist_ok=True)
def sh(*a): subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
CAP=1.42; NEXT=0.05
FAST={7,8,9,13,14,15,16,17}  # packed exchanges: cap 1.5
MINT={13:1.4,14:1.5,15:1.4,16:1.5,17:1.5}
EARLY={7:9.95,13:29.3,14:30.1,15:31.2,16:32.0,17:32.7}  # may start a hair before the window if the previous line ended early
# id, speaker, file, text, window(start,end), words(ElevenLabs timestamps, bracket tags removed)
L=[
 (1,'narrator','01_narrator','This is Leo. He believes this is a secret.',(0.2,3.0),[('This',.52,.56),('is',.64,.72),('Leo.',.8,1.68),('He',1.76,1.92),('believes',2.04,2.32),('this',2.4,2.48),('is',2.56,2.64),('a',2.88,3.04),('secret.',3.2,3.68)]),
 (2,'mum','02_mum',"How's the essay?",(3.2,4.2),[("How's",.08,.32),('the',.36,.4),('essay?',.48,1.12)]),
 (3,'leo','03_leo','Done.',(4.4,5.1),[('Done.',.32,.96)]),
 (4,'mum','04_mum',"The cutout doesn't have a mouth, Leo.",(5.5,7.7),[('The',.081,.241),('cutout',.321,.721),("doesn't",.841,1.121),('have',1.201,1.281),('a',1.361,1.441),('mouth,',1.641,1.881),('Leo.',1.921,2.4)]),
 (5,'mum','05_mum','Put the controller down.',(8.2,9.3),[('Put',.16,.32),('the',.4,.48),('controller',.8,1.12),('down.',1.36,1.8)]),
 (6,'leo','06_leo','How?!',(9.4,9.9),[('How?!',1.147,1.6)]),
 (7,'mum','07_mum',"I'm in aisle 6. I can feel it.",(10.0,11.4),[("I'm",.16,.24),('in',.32,.4),('aisle',.48,.72),('6.',.88,1.64),('I',1.92,2),('can',2.08,2.32),('feel',2.4,2.56),('it.',2.64,3.0)]),
 (8,'narrator','08_narrator','Leo had become a box.',(11.6,12.8),[('Leo',.624,.72),('had',.8,.96),('become',1.04,1.28),('a',1.44,1.6),('box.',1.76,2.2)]),
 (9,'mum','09_mum','The box is breathing.',(13.0,14.0),[('The',.24,.28),('box',.32,.72),('is',.88,1.04),('breathing.',1.12,1.9)]),
 (10,'leo','10_leo',"...It's asking me questions.",(17.0,19.2),[("It's",.08,.32),('asking',.4,.72),('me',.8,.96),('questions.',1.04,1.9)]),
 (11,'leo','11_leo','Fine.',(20.2,20.7),[('Fine.',1.04,1.6)]),
 (12,'narrator','12_narrator','For once, he forgot to hide.',(23.0,24.8),[('For',.162,.322),('once,',.402,.962),('he',1.122,1.282),('forgot',1.482,1.682),('to',1.762,1.842),('hide.',2.042,2.55)]),
 (13,'mum','13_mum',"Where's the lie?",(29.4,30.2),[("Where's",.24,.48),('the',.56,.64),('lie?',.72,1.35)]),
 (14,'leo','14_leo',"There isn't one.",(30.3,31.0),[('There',.56,.72),("isn't",.8,1.12),('one.',1.2,1.75)]),
 (15,'mum','15_mum','...Who are you?',(31.4,32.2),[('Who',.72,.96),('are',1.04,1.28),('you?',1.36,1.8)]),
 (16,'leo','16_leo','Your son.',(32.4,32.9),[('Your',.24,.48),('son.',.64,1.2)]),
 (17,'mum','17_mum',"Karen. He's being honest. Call the police.",(33.2,34.9),[('Karen.',.453,.72),("He's",.96,1.2),('being',1.32,1.44),('honest.',1.52,2.32),('Call',2.44,2.56),('the',2.6,2.64),('police.',2.72,3.2)]),
]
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
    T=round(max(MINT.get(i,1.0),min(1.5 if i in FAST else CAP,nat/max(.3,win[1]-start))),2)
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
