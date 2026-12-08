#!/usr/bin/env python3
"""Measure the trimmed voice lines and write audio/voice_timings.json (final-video seconds)."""
import json, subprocess, os
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V=R+'/audio/voice/'
# id, file, speaker, text, start, window(start,end)
L=[(1,'01_narrator','narrator',"Your friend Danny doesn't care about his Common App essay. It's due in six days.",0.30,(0.3,5.8)),
(2,'02_danny','danny',"It's 650 words. Relax.",6.20,(6.4,7.7)),
(3,'03_narrator','narrator',"So far, he has written two.",8.45,(8.2,10.6)),
(4,'04_narrator','narrator',"By day three, he had six tabs open. None were the essay.",11.20,(11.2,15.4)),
(5,'05_narrator','narrator',"The sample essay had been written by four thousand other seniors.",16.40,(16.3,20.5)),
(6,'06_danny','danny',"Fine. Just to see.",21.30,(21.3,22.7)),
(7,'07_danny','danny',"...I fixed my little brother's bike.",25.60,(25.6,28.2)),
(8,'08_narrator','narrator',"That was the first honest sentence he wrote all month.",30.50,(30.4,34.4)),
(9,'09_danny','danny',"Is 'fixed' too confident?",35.30,(35.3,36.9)),
(10,'10_narrator','narrator',"Danny doesn't care. He has read it eleven times.",37.20,(37.2,40.8))]
out=[]; prev=0
for i,f,sp,t,s,w in L:
    d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V+f+'.wav']))
    e=round(s+d,3)
    ok = w[0]-0.25<=s and e<=w[1]+0.001
    out.append(dict(id=i,file='voice/'+f+'.wav',text=t,speaker=sp,start=s,end=e,duration=round(d,3),window=list(w),inside_window=bool(w[0]<=s and e<=w[1]+0.001),overlap=bool(s<prev)))
    prev=e
json.dump(out,open(R+'/audio/voice_timings.json','w'),indent=1)
for o in out: print(o['id'],o['speaker'],o['start'],o['end'],'in-window' if o['inside_window'] else 'OUTSIDE window',o['overlap'] and 'OVERLAP' or '')
