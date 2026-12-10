import json, os, re, csv
D = os.path.dirname(__file__); T = json.load(open(os.path.join(D, '..', 'audio', 'voice_timings.json')))
KEYS = {'BARELYPASSINGBRIAN', '3', 'PERCENT', 'SHARPIE', 'PAPER', 'ORANGE', 'JUICE', 'CARNILE', 'SANDWICHES', 'SANDWICH', 'FIRE', 'SIXTY-ONE', 'GENIUS'}
FPS = 30
words = [dict(w, line=L['line']) for L in T['lines'] for w in L['words']]
groups, cur = [], []
for w in words:
    cur.append(w); t = w['text']
    if len(cur) == 3 or re.search(r'[.,?!]$', t) or len(t) > 12 or (len(cur) == 2 and len(' '.join(x['text'] for x in cur)) > 14):
        groups.append(cur); cur = []
if cur: groups.append(cur)
def ts(s): h = int(s//3600); m = int(s%3600//60); return f'{h}:{m:02d}:{s%60:05.2f}'
hdr = """[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\nStyle: Cap,Inter ExtraBold,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,1,0,0,0,100,100,0,0,1,8,2,2,90,90,470,1\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n"""
ev, srt, js = [], [], []
for i, g in enumerate(groups):
    s = g[0]['start'] if i else 0.0
    e = groups[i+1][0]['start'] if i+1 < len(groups) else T['total']
    txt = ' '.join(x['text'].upper().rstrip('.,?!') + ('' if x['text'][-1] not in '?!' else x['text'][-1]) for x in g)
    ass = ' '.join(('{\\c&H3FD2FF&\\t(0,70,\\fscx118\\fscy118)\\t(70,140,\\fscx100\\fscy100)}%s{\\c&HFFFFFF&}' % x['text'].upper().rstrip('.,').replace(',', '')) if x['text'].upper().rstrip('.,?!') in KEYS else x['text'].upper().rstrip('.,') for x in g)
    ev.append(f'Dialogue: 0,{ts(s)},{ts(e)},Cap,,0,0,0,,{ass}')
    srt.append(f'{i+1}\n{ts(s).replace(".", ",")[:-1]} --> {ts(e).replace(".", ",")[:-1]}\n{txt}\n'); js.append(dict(text=txt, start=round(s, 3), end=round(e, 3), line=g[0]['line']))
open(os.path.join(D, '..', 'captions', 'captions.ass'), 'w').write(hdr + '\n'.join(ev) + '\n')
open(os.path.join(D, '..', 'captions', 'captions.srt'), 'w').write('\n'.join(srt)); json.dump(js, open(os.path.join(D, '..', 'captions', 'captions.json'), 'w'), indent=1)
with open(os.path.join(D, '..', 'shot_list.csv'), 'w', newline='') as f:
    c = csv.writer(f); c.writerow(['shot', 'start_s', 'end_s', 'duration_s', 'frames', 'voice_line'])
    for L in T['lines']:
        c.writerow([f"shot_{L['line']:02d}", L['start'], L['end'], round(L['end']-L['start'], 3), round((L['end']-L['start'])*FPS), ' '.join(w['text'] for w in L['words'])])
print(len(groups), 'caption groups', round(len(words)/T['total'], 2), 'words/s')
