# Tighten the 11 ElevenLabs lines (cut inter-sentence gaps, join back to back, speed up to hit ~45 s), emit voice_track.wav + voice_timings.json
import subprocess, json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from voice_words import LINES
A = os.path.join(os.path.dirname(__file__), '..', 'audio'); TARGET = float(sys.argv[1]) if len(sys.argv) > 1 else 45.0
GAP_KEEP, PAD, TAIL = 0.06, 0.03, 0.05
inputs, chains, concat_in, plan, t = [], [], [], [], 0.0   # t = running time before tempo
lines_out = []
for n, words in LINES.items():
    f = os.path.join(A, 'voice', f'{n:02d}.mp3'); inputs += ['-i', f]
    dur = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
    # pieces: split at gaps > 0.12
    pieces, cur_s, cur_words = [], max(0, words[0][1]-PAD), []
    for i, (w, s, e) in enumerate(words):
        cur_words.append((w, s, e))
        nxt = words[i+1][1] if i+1 < len(words) else None
        if nxt is None or nxt - e > 0.12:
            pe = min(dur, e + (PAD if nxt is not None else TAIL)); pieces.append((cur_s, pe, cur_words))
            if nxt is not None: cur_s, cur_words = nxt - PAD, []
    line_start = t; wl = []
    for k, (ps, pe, ws) in enumerate(pieces):
        chains.append(f'[{len(lines_out)}:a]atrim={ps:.3f}:{pe:.3f},asetpts=PTS-STARTPTS[p{n}_{k}]'); concat_in.append(f'[p{n}_{k}]')
        for (w, s, e) in ws: wl.append((w, t + (s - ps), t + (e - ps)))
        t += pe - ps
    lines_out.append(dict(line=n, start=line_start, end=t, words=wl))
tempo = min(1.15, max(1.0, t / TARGET))
fc = ';'.join(chains) + ';' + ''.join(concat_in) + f'concat=n={len(concat_in)}:v=0:a=1,atempo={tempo:.4f}[o]'
out = os.path.join(A, 'voice_track.wav')
subprocess.check_call(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', fc, '-map', '[o]', '-ar', '48000', '-ac', '1', out])
for L in lines_out:
    L['start'] = round(L['start']/tempo, 3); L['end'] = round(L['end']/tempo, 3)
    L['words'] = [dict(text=w, start=round(s/tempo, 3), end=round(e/tempo, 3)) for (w, s, e) in L['words']]
json.dump(dict(tempo=round(tempo, 4), total=round(t/tempo, 3), lines=lines_out), open(os.path.join(A, 'voice_timings.json'), 'w'), indent=1)
print('tempo', round(tempo, 3), 'total', round(t/tempo, 2)); [print(L['line'], L['start'], L['end'], round(L['end']-L['start'], 2)) for L in lines_out]
