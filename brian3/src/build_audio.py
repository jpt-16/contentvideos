# Builds per-video tightened/faster voice track, timings, captions (ass/srt/json), shot_list.csv, sfx_cues.json and a rough sfx_track.wav.
#   python3 src/build_audio.py        (needs ffmpeg; reads audio/vNN/voice/NN.mp3 and audio/sfx/*.mp3)
import os, re, json, csv, subprocess, sys
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); A = os.path.join(ROOT, 'audio'); TOTAL = 45.0
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from voice_lines import LINES, CUES
def run(*a): return subprocess.run(a, capture_output=True, text=True)
def dur(f): return float(run('ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f).stdout)
def spans(f):
    r = run('ffmpeg', '-i', f, '-af', 'silencedetect=noise=-38dB:d=0.12', '-f', 'null', '-').stderr
    st = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', r)]; en = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', r)]
    D = dur(f); sp, t = [], 0.0
    for s, e in zip(st, en):
        if s - t > 0.05: sp.append((t, s))
        t = e
    if D - t > 0.05 and (not st or len(en) >= len(st)): sp.append((t, D))
    return sp or [(0, D)]
def tight(f, out, gap=0.04):
    sp = spans(f); fc = ''; ins = ''
    for i, (s, e) in enumerate(sp):
        fc += f'[0:a]atrim={max(0, s-0.02):.3f}:{e+0.02:.3f},asetpts=PTS-STARTPTS[a{i}];'; ins += f'[a{i}]'
        if i < len(sp)-1: fc += f'anullsrc=r=44100:cl=mono,atrim=0:{gap},asetpts=PTS-STARTPTS[g{i}];'; ins += f'[g{i}]'
    fc += f'{ins}concat=n={2*len(sp)-1}:v=0:a=1[o]'; run('ffmpeg', '-y', '-i', f, '-filter_complex', fc, '-map', '[o]', '-ar', '44100', '-ac', '1', out)
KEYS = {'BARELYPASSINGBRIAN', 'FUCKING', 'FUCK', 'SHIT', 'SHITTY', 'GODDAMN', 'ASSHOLES', 'MOTHERFUCKERS', 'GENIUS', 'SIXTY-TWO', 'SIXTY-ONE', 'FISH', 'SOUP', 'TACOS', 'TOO', 'DELICIOUS', 'ERROR', 'HAWAII', 'DETENTION', 'ROBOT', 'KEVIN', 'CHAD', 'PLANE', 'TOILET', 'GLOWING', 'FORTY', 'SLIDES'}
def ts(s): return f'{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}'
def main():
    for v in ('v01', 'v02', 'v03'):
        os.makedirs(f'{ROOT}/captions/{v}', exist_ok=True); os.makedirs(f'{ROOT}/audio/{v}/work', exist_ok=True); L = LINES[v]; tl = []
        for i, txt in enumerate(L, 1): tl.append(f'{ROOT}/audio/{v}/work/t{i:02d}.wav'); tight(f'{ROOT}/audio/{v}/voice/{i:02d}.mp3', tl[-1])
        d0 = [dur(f) for f in tl]; T = min(1.6, max(1.0, sum(d0)/(TOTAL-0.15)))
        ds = [d/T for d in d0]; sp_ = [], 
        fl = ''.join(f'[{i}:a]atempo={T:.4f}[s{i}];' for i in range(len(tl))); fc = fl + ''.join(f'[s{i}]' for i in range(len(tl))) + f'concat=n={len(tl)}:v=0:a=1,apad=whole_dur={TOTAL}[o]'
        cmd = ['ffmpeg', '-y']; [cmd.extend(['-i', f]) for f in tl]; cmd += ['-filter_complex', fc, '-map', '[o]', '-t', str(TOTAL), '-ar', '44100', f'{ROOT}/audio/{v}/voice_{v}.wav']; run(*cmd)
        run('ffmpeg', '-y', '-i', f'{ROOT}/audio/{v}/voice_{v}.wav', '-b:a', '192k', f'{ROOT}/audio/{v}/voice_{v}.mp3')
        lines, t = [], 0.0
        for i, (txt, d) in enumerate(zip(L, ds), 1):
            ws = txt.split(); wt = [len(re.sub(r'\W', '', w))+2+(4 if re.search(r'[.!?]$', w) else 0) for w in ws]; tot = sum(wt); c = t; words = []
            for w, k in zip(ws, wt): words.append(dict(text=w, start=round(c, 3), end=round(c+d*k/tot, 3))); c += d*k/tot
            lines.append(dict(line=i, start=round(t, 3), end=round(t+d, 3), text=txt, words=words)); t += d
        lines[-1]['end'] = TOTAL
        json.dump(dict(video=v, total=TOTAL, tempo=round(T, 3), note='word times are estimated proportionally inside each line (ElevenLabs line audio was re-cut/sped up); line start/end are exact.', lines=lines), open(f'{ROOT}/audio/{v}/voice_timings.json', 'w'), indent=1)
        words = [dict(w, line=l['line']) for l in lines for w in l['words']]; groups, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) == 3 or re.search(r'[.,?!]$', w['text']) or len(w['text']) > 12 or (len(cur) == 2 and len(' '.join(x['text'] for x in cur)) > 14): groups.append(cur); cur = []
        if cur: groups.append(cur)
        hdr = "[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Cap,Inter ExtraBold,88,&H00FFFFFF,&H000000FF,&H00000000,&H64000000,-1,0,0,0,100,100,0,0,1,7,2,2,60,60,470,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"
        ev, srt, js = [], [], []
        for i, g in enumerate(groups):
            s = g[0]['start'] if i else 0.0; e = groups[i+1][0]['start'] if i+1 < len(groups) else TOTAL
            clean = lambda x: x['text'].upper().rstrip('.,?!;:')
            txt = ' '.join(clean(x) + (x['text'][-1] if x['text'][-1] in '?!' else '') for x in g)
            ass = ' '.join(('{\\c&H3FD2FF&\\t(0,70,\\fscx118\\fscy118)\\t(70,140,\\fscx100\\fscy100)}%s{\\c&HFFFFFF&}' % clean(x)) if clean(x) in KEYS else clean(x) for x in g)
            ev.append(f'Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{ass}'); srt.append(f'{i+1}\n{ts(s).replace(".", ",")}0 --> {ts(e).replace(".", ",")}0\n{txt}\n'); js.append(dict(text=txt, start=round(s, 3), end=round(e, 3), line=g[0]['line']))
        open(f'{ROOT}/captions/{v}/captions.ass', 'w').write(hdr + '\n'.join(ev) + '\n'); open(f'{ROOT}/captions/{v}/captions.srt', 'w').write('\n'.join(srt)); json.dump(js, open(f'{ROOT}/captions/{v}/captions.json', 'w'), indent=1)
        with open(f'{ROOT}/captions/{v}/shot_list.csv', 'w', newline='') as f:
            c = csv.writer(f); c.writerow(['shot', 'start_s', 'end_s', 'duration_s', 'frames_30fps', 'voice_line', 'keyframes', 'sfx'])
            for l in lines: c.writerow([f"shot_{l['line']:02d}", l['start'], l['end'], round(l['end']-l['start'], 3), round((l['end']-l['start'])*30), l['text'], CUES[v][l['line']]['frames'], ' + '.join(f"{x[1]} {x[0]}" for x in CUES[v][l['line']]['sfx'])])
        # sfx cues + rough sfx stem
        cues, ins, fl2 = [], [], ''; n = 0
        for l in lines:
            st, en = l['start'], l['end']; c = CUES[v][l['line']]; dd = en-st
            for k, (word, fn) in enumerate(c['sfx']):
                at = st+min(dd*0.18+k*dd*0.38, dd-0.3); cues.append(dict(shot=l['line'], comic_word=word, file=f'audio/sfx/{fn}.mp3', at_s=round(at, 3), gain=0.55))
            if l['line'] > 1: cues.append(dict(shot=l['line'], comic_word=None, file='audio/sfx/whoosh.mp3', at_s=round(st-0.05, 3), gain=0.3, note='cut whoosh'))
        for cu in cues:
            ins += ['-i', f'{ROOT}/{cu["file"]}']; ms = int(max(0, cu['at_s'])*1000); fl2 += f'[{n}:a]volume={cu["gain"]},adelay={ms}|{ms},apad=whole_dur={TOTAL}[x{n}];'; n += 1
        fl2 += ''.join(f'[x{i}]' for i in range(n)) + f'amix=inputs={n}:normalize=0,atrim=0:{TOTAL}[o]'
        run('ffmpeg', '-y', *ins, '-filter_complex', fl2, '-map', '[o]', '-ar', '44100', f'{ROOT}/audio/{v}/sfx_track_{v}.wav')
        json.dump(dict(video=v, note='comic SFX words are shown IN the 3D scene (not as captions). Times are suggested placements; the friend can nudge to the animation.', cues=cues), open(f'{ROOT}/audio/{v}/sfx_cues.json', 'w'), indent=1)
        print(v, 'tempo', round(T, 3), 'raw tight', round(sum(d0), 2), 'dur', round(dur(f'{ROOT}/audio/{v}/voice_{v}.wav'), 2), 'cues', len(cues))
main()
