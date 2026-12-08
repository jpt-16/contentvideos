#!/usr/bin/env python3
"""Build audio/mixed_master.wav: voices + SFX (-9 dB) + music (ducked -8 dB under voices), loudnorm -14 LUFS / -1.5 dBTP, 41.0 s, last 0.5 s silent."""
import json, subprocess, os
R = '/home/user/contentvideos/audio'
T = 41.0
V = json.load(open(R + '/voice_timings.json'))
# (file, start, trim_seconds or None, gain_dB)
SFX = [('ball_thud', t, 0.6, 0) for t in (0.5, 1.5, 2.5, 3.5, 4.3)] + [
 ('impact', 4.6, 0.8, 0), ('shrug_swish', 6.2, 1.0, 0), ('key_taps', 9.0, 0.3, 0), ('key_taps', 9.4, 0.3, 0),
 ('record_scratch', 10.7, 0.9, 0), ('clock_ticking', 11.0, 2.0, 0)] + \
 [('tab_click', round(12.0 + 0.2 * i, 2), 0.25, 0) for i in range(7)][:6] + [
 ('drone_swell', 13.5, 1.0, 0), ('copy_paste', 16.8, 0.6, 0), ('paper_whoosh', 17.5, 1.0, 0), ('impact', 19.2, 0.8, 0),
 ('laptop_click', 21.0, 0.5, 0), ('bubble_pop', 22.5, 0.7, 0), ('ping', 22.9, 1.2, -3), ('warm_pad', 23.0, 3.0, -3),
 ('typing_dots', 24.0, 1.0, -2), ('typing_dots', 24.8, 1.0, -2), ('bubble_pop', 28.3, 0.7, 0),
 ('keyboard_typing', 30.5, 3.0, 0), ('keyboard_typing', 33.2, 0.9, 0), ('success_ping', 34.2, 1.0, 0), ('warm_pad', 34.4, 2.5, -2),
 ('mouse_click', 36.5, 0.5, 0), ('clock_tick', 38.0, 0.6, 0)]
SFX_DB = -9
cmd = ['ffmpeg', '-v', 'error', '-y']
fc = []; labels = []; n = 0
def add(path, pre, start, label_gain):
    global n
    cmd.extend(['-i', path])
    ms = int(start * 1000)
    fc.append(f'[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,{pre}adelay={ms}|{ms},volume={label_gain}dB[a{n}]')
    labels.append(f'[a{n}]'); n += 1
voice_idx = []
for v in V:
    voice_idx.append((len(labels)))
    add(f'{R}/{v["file"]}', '', v['start'], 0)
vlabels = [labels[i] for i in voice_idx]
sfx_labels_start = len(labels)
for name, t, d, g in SFX:
    pre = f'atrim=0:{d},afade=t=out:st={max(d-0.08,0)}:d=0.08,'
    add(f'{R}/sfx/{name}.mp3', pre, t, SFX_DB + g)
# room tone loop
cmd.extend(['-stream_loop', '-1', '-i', f'{R}/sfx/room_tone.mp3'])
fc.append(f'[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:40.5,volume=-26dB[room]'); n += 1
# music: loop, warmer/fuller from 21, duck -8 dB while any voice plays, fade out to 40.5
cmd.extend(['-stream_loop', '-1', '-i', f'{R}/music/lofi_loop.mp3'])
duck = '*'.join(f"(1-0.6*between(t,{v['start']-0.05:.2f},{v['end']+0.15:.2f}))" for v in V)  # ~ -8 dB
duck = '*'.join(f"if(between(t,{v['start']-0.05:.2f},{v['end']+0.15:.2f}),0.398,1)" for v in V)
fc.append(f"[{n}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:40.5,volume=-22dB,"
          f"volume='if(gte(t,21),1.41,1)':eval=frame,volume='{duck}':eval=frame,"
          f"afade=t=in:st=0:d=1,afade=t=out:st=38.5:d=2[mus]"); n += 1
allv = ''.join(labels) + '[room][mus]'
cnt = len(labels) + 2
fc.append(f'{allv}amix=inputs={cnt}:normalize=0:duration=longest,apad=whole_dur={T},atrim=0:{T}[mix]')
fc.append('[mix]anull[pre]')
base = list(cmd)
def run(last, outp, extra_map='[pre]'):
    c = base + ['-filter_complex', ';'.join(fc + [last]), '-map', '[out]'] + (['-f','null','-'] if outp is None else ['-ar','48000','-ac','2','-c:a','pcm_s16le',outp])
    return subprocess.run(c, capture_output=True, text=True)
import re, json as _j
base[2] = 'info'
r = run('[pre]loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json[out]', None)
base[2] = 'error'
m = _j.loads(r.stderr[r.stderr.rfind('{'):r.stderr.rfind('}')+1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
      f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
r = run(f"[pre]{ln},aresample=48000,atrim=0:{T},volume='if(gte(t,40.5),0,1)':eval=frame[out]", R + '/mixed_master.wav')
assert r.returncode == 0, r.stderr
print('ok')
