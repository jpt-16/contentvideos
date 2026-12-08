#!/usr/bin/env python3
"""Final mix: tight voice (pauses cut using ElevenLabs word timings), word-accurate captions, SFX, music."""
import subprocess, os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
A, M = 'audio', 'build/mix'; os.makedirs(M, exist_ok=True)
FONT = '/usr/share/fonts/opentype/inter/Inter-Black.otf'
def sh(*a):
    subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
# word timings (spoken words only; direction tags removed) from ElevenLabs
W = {
 'vo1': [('Two',.24,.4),('students.',.56,1.16),('One',2.16,2.32),('essay.',2.4,3.2),('Same',3.68,3.92),('deadline.',4,4.8)],
 'vo2': [('Dylan',0,.4),('has',.48,.56),('a',.64,.72),('plan:',.8,1.28),('panic.',1.92,2.88),('Jason',3.44,3.84),('has',3.92,4.08),('a',4.133,4.187),('different',4.24,4.56),('plan.',4.76,5.28)],
 'vo3': [('Dylan',.16,.48),('writes',.64,.8),('the',.84,.88),('essay...',.96,1.8),('every',2.24,2.48),('student',2.56,2.88),('writes.',3.12,3.76)],
 'vo4': [('Jason',.32,.72),('just',.8,1.12),('answers',1.2,1.52),('a',1.68,1.72),('question.',1.76,2.64)],
 'vo5': [('Then',.24,.56),('another',.8,1.12),('question.',1.2,1.76),('Then',2.72,2.88),('another.',2.96,3.76)],
 'vo6': [('Dylan',0,.4),('submits',.52,.96),('at',1.04,1.2),('3am.',1.28,2.08),('Jason...',3.28,3.97),('sleeps.',4.48,5.44)],
 'vo7': [('The',.16,.24),('counselor',.28,.72),('has',.8,.96),('read',1.12,1.28),('six',1.44,1.68),('of',1.76,1.84),('these',1.96,2.08),('today.',2.28,2.88)],
 'vo8_counselor': [('Dylan,',.15,.76),('this',.96,1.04),('is',1.12,1.28),('the',1.4,1.52),('sixth',1.68,2.08),('soccer-resilience',2.16,3.04),('essay',3.12,3.44),('today...',3.52,4.04),('Jason,',5.04,5.72),('this',5.92,6.08),('sounds',6.2,6.32),('exactly',6.56,7.12),('like',7.2,7.36),('you.',7.52,7.84)],
 'vo8_dylan': [('What',.48,.64),('did',.72,.88),('you',.96,1.04),('use?',1.2,1.84)],
 'vo8_jason': [('It',.16,.4),('just',.48,.72),('asked',.96,1.2),('me',1.28,1.36),('questions.',1.44,2.48)],
}
TEMPO = {'vo1':1.12,'vo2':1.12,'vo3':1.1,'vo4':1.1,'vo5':1.12,'vo6':1.1,'vo7':1.1,'vo8_counselor':1.15,'vo8_dylan':1.05,'vo8_jason':1.05}
GAP, BREAK = 0.14, 0.28   # kept pause between phrases; any gap longer than BREAK gets cut to GAP
PAD_A, PAD_B = 0.03, 0.04
def tighten(name):
    ws = W[name]; groups = [[ws[0]]]
    for w in ws[1:]:
        (groups[-1].append(w) if w[1] - groups[-1][-1][2] <= BREAK else groups.append([w]))
    sil = f'{M}/sil.wav'; sh('ffmpeg','-y','-f','lavfi','-i','anullsrc=r=44100:cl=mono','-t',str(GAP),sil)
    parts, newtimes, off = [], [], 0.0
    for gi, g in enumerate(groups):
        s, e = max(0, g[0][1]-PAD_A), g[-1][2]+PAD_B
        p = f'{M}/{name}_g{gi}.wav'
        sh('ffmpeg','-y','-i',f'{A}/{name}.mp3','-ss',f'{s}','-to',f'{e}','-ar','44100','-ac','1',p)
        parts += [p] + ([sil] if gi < len(groups)-1 else [])
        for w in g: newtimes.append((w[0], off + w[1]-s, off + min(w[2], e)-s))
        off += (e - s) + (GAP if gi < len(groups)-1 else 0)
    lst = f'{M}/{name}_list.txt'; open(lst,'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
    out = f'{M}/{name}.wav'
    sh('ffmpeg','-y','-f','concat','-safe','0','-i',lst,'-af',f'atempo={TEMPO[name]}',out)
    t = TEMPO[name]
    return out, off / t, [(w, s/t, e/t) for w, s, e in newtimes]
V = {n: tighten(n) for n in W}
for n,(f,d,_) in V.items(): print(n, round(d,2))
# timeline: every shot is re-timed (sped up / held) to its voice line so there is no dead air
ORIG = [3,5,6,5,5,6,5,5]            # original shot lengths (s)
SHOTLINE = ['vo1','vo2','vo3','vo4','vo5','vo6','vo7']
LEAD, TAIL = 0.03, 0.04
shot_start, shot_dur, starts, t0 = [], [], {}, 0.0
for i in range(7):
    d = V[SHOTLINE[i]][1] + LEAD + TAIL
    shot_start.append(t0); shot_dur.append(d); starts[SHOTLINE[i]] = t0 + LEAD; t0 += d
c0 = t0 + LEAD
starts['vo8_counselor'] = c0
starts['vo8_dylan'] = c0 + V['vo8_counselor'][1] + 0.12
starts['vo8_jason'] = starts['vo8_dylan'] + V['vo8_dylan'][1] + 0.1
END = starts['vo8_jason'] + V['vo8_jason'][1] + 0.4
shot_start.append(t0); shot_dur.append(END - t0)
FACT = [ORIG[i]/shot_dur[i] for i in range(8)]; FACT[7] = 1.0
print('shot_dur', [round(x,2) for x in shot_dur], 'speed', [round(x,2) for x in FACT], 'END', round(END,2))
def T(i, local): return shot_start[i] + local / FACT[i]   # map a time inside original shot i to the final timeline
# synthesized SFX
def lav(out, src, af): sh('ffmpeg','-y','-f','lavfi','-i',src,'-af',af,out)
lav(f'{M}/boom.wav','sine=f=60:d=0.6','afade=t=out:st=0:d=0.6,volume=2')
lav(f'{M}/crack.wav','anoisesrc=d=0.08:c=white:a=0.8','highpass=f=1800,afade=t=out:st=0:d=0.08')
lav(f'{M}/pop.wav','sine=f=880:d=0.12','afade=t=out:st=0:d=0.12')
lav(f'{M}/tick.wav','sine=f=1200:d=0.05','afade=t=out:st=0:d=0.05')
lav(f'{M}/thud.wav','anoisesrc=d=0.5:c=pink:a=0.9','lowpass=f=300,afade=t=out:st=0:d=0.5,volume=2.5')
lav(f'{M}/slam.wav','anoisesrc=d=0.4:c=white:a=0.7','afade=t=out:st=0:d=0.4,volume=1.2')
sh('ffmpeg','-y','-f','lavfi','-i',f'sine=f=55:d={END}','-f','lavfi','-i',f'sine=f=82.5:d={END}','-filter_complex',f'[0][1]amix=inputs=2,tremolo=f=0.25:d=0.5,volume=0.05,afade=t=in:d=2,afade=t=out:st={END-3}:d=3',f'{M}/music.wav')
ev = [(V[n][0], starts[n], 1.0) for n in W]
ev += [(f'{M}/boom.wav',0.0,.8),(f'{M}/crack.wav',T(1,2.05),.9),(f'{M}/pop.wav',T(3,2.0),.4),(f'{M}/pop.wav',T(4,2.2),.4),(f'{M}/thud.wav',T(6,0.3),.9),(f'{M}/slam.wav',T(5,3.3),.7),(f'{M}/boom.wav',T(5,3.3),.9),(f'{M}/music.wav',0,1)]
ev += [(f'{M}/tick.wav',T(5,l),.5) for l in (1.0,1.4,1.8,2.2,2.6,3.0)]
args, fc = [], ''
for i,(f,st,v) in enumerate(ev):
    args += ['-i', f]; ms = int(st*1000); fc += f'[{i+1}:a]adelay={ms}|{ms},volume={v}[a{i}];'
fc += ''.join(f'[a{i}]' for i in range(len(ev))) + f'amix=inputs={len(ev)}:normalize=0,alimiter=limit=0.95,atrim=0:{END:.2f}[aout]'
# captions: exactly the spoken words, grouped into short phrases, shown while spoken
caps = []
for n,(f,d,words) in V.items():
    st = starts[n]; phrases, cur = [], []
    for w in words:
        cur.append(w)
        if w[0][-1] in '.,:?!' or w[0].endswith('...') or len(cur) >= 5: phrases.append(cur); cur = []
    if cur: phrases.append(cur)
    for i,p in enumerate(phrases):
        a = st + p[0][1]; b = (st + phrases[i+1][0][1]) if i+1 < len(phrases) else st + p[-1][2] + 0.3
        caps.append((' '.join(w[0] for w in p).rstrip(':'), a, min(b, a + 3.0) if i+1 < len(phrases) else b))
from PIL import ImageFont
# emphasis: word -> (colour, pop). Names carry their character colour; key beats get a colour + pop-out.
RED,BLUE,YEL,TEAL,GRN,ORG='#ff3b30','#4aa3ff','#ffd60a','#2ee6c8','#34e07a','#ff9f0a'
EMPH = {'dylan':(BLUE,False),'jason':(YEL,False),'panic':(RED,True),'deadline':(RED,True),'3am':(ORG,True),'sleeps':(GRN,True),
        'sixth':(RED,True),'six':(RED,True),'question':(TEAL,True),'questions':(TEAL,True),'another':(TEAL,True),'exactly':(YEL,True),
        'essay':(YEL,False),'one':(YEL,True),'same':(RED,True),'plan':(ORG,False),'use':(TEAL,True)}
def key(w): return ''.join(c for c in w.lower() if c.isalnum())
BASE, MAXW = 76, 980
vf = ''; wi = 0; capjson = []
for i,(t,a,b) in enumerate(caps):
    names = t.split(' ')
    # find the matching word timings (spoken start of each word) for pop timing
    tm = next(w for n,(f,d,words) in V.items() for w in [words] if ' '.join(x[0] for x in words).find(t) >= 0)
    idx = ' '.join(x[0] for x in tm).find(t); pre = len(' '.join(x[0] for x in tm)[:idx].split()) if idx > 0 else 0
    owner = next(n for n,(f,d,words) in V.items() if ' '.join(x[0] for x in words).find(t) >= 0)
    wt = [(w[0], starts[owner] + w[1]) for w in V[owner][2][pre:pre+len(names)]]
    size = BASE
    def width(sz): 
        f = ImageFont.truetype(FONT, sz); return sum(f.getlength(w) for w in names) + f.getlength(' ')*(len(names)-1)
    while width(size) > MAXW: size -= 2
    f = ImageFont.truetype(FONT, size); x = (1080 - width(size))/2
    for w,(wtxt,wst) in zip(names, wt):
        e = EMPH.get(key(w)); col, pop = (e if e else ('white', False))
        open(f'{M}/w{wi}.txt','w').write(w)
        start = max(a, wst - 0.02) if pop else a
        if pop:
            k = f"(1+0.55*max(0\\,1-(t-{start:.2f})/0.2))"
            fs = f"{size}*{k}"; y = f"1330-{size}*0.4*(max(0\\,1-(t-{start:.2f})/0.2))*0.55"
            xx = f"{x:.0f}-{f.getlength(w)*0.55/2:.0f}*max(0\\,1-(t-{start:.2f})/0.2)"
        else: fs, y, xx = str(size), '1390', f'{x:.0f}'
        vf += f"drawtext=fontfile={FONT}:textfile={M}/w{wi}.txt:fontsize='{fs}':fontcolor={col}:borderw=8:bordercolor=black:x='{xx}':y='{y}':y_align=baseline:enable='between(t,{start:.2f},{b:.2f})',"
        x += f.getlength(w + ' '); wi += 1
vf = vf.rstrip(',')
json.dump([{'text':t,'start':round(a,2),'end':round(b,2)} for t,a,b in caps], open('overlay_text_spoken.json','w'), indent=1)
shots = sorted(f for f in os.listdir('out') if f.startswith('shot_0') and f.endswith('.mp4'))
parts = []
for i,f in enumerate(shots):
    o = f'{M}/shot{i}.mp4'
    if i < 7: vfx = f'setpts=PTS/{FACT[i]:.4f},fps=30,trim=duration={shot_dur[i]:.3f},setpts=PTS-STARTPTS'
    else: vfx = f'tpad=stop_mode=clone:stop_duration={max(0.0, shot_dur[7]-5):.3f},trim=duration={shot_dur[7]:.3f},setpts=PTS-STARTPTS'
    sh('ffmpeg','-y','-i',f'out/{f}','-vf',vfx,'-an','-c:v','libx264','-crf','16','-pix_fmt','yuv420p','-r','30',o); parts.append(o)
open(f'{M}/list.txt','w').write(''.join(f"file '{os.path.abspath(x)}'\n" for x in parts))
sh('ffmpeg','-y','-f','concat','-safe','0','-i',f'{M}/list.txt','-vf',vf,'-an','-c:v','libx264','-crf','18','-pix_fmt','yuv420p','-r','30',f'{M}/video.mp4')
sh('ffmpeg','-y','-i',f'{M}/video.mp4',*args,'-filter_complex',fc,'-map','0:v','-map','[aout]','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','out/groupprojecthell_with-vs-without-carnile_FINAL.mp4')
print('done', round(END,2), len(caps), 'captions')
