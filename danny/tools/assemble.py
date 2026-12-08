#!/usr/bin/env python3
"""Assemble: concat 7 clips + mixed audio -> captionless_audio, burn captions -> FINAL; stills, contact sheet, shotlist.csv."""
import os, subprocess, json, csv, glob
from PIL import Image, ImageDraw, ImageFont
D = '/home/user/contentvideos/danny'; A = '/home/user/contentvideos/audio'
PKG = D + '/package'; DATE = '2026-12-08'
SHOTS = [('shot_01_hook', 6.0, 180, 'Danny sprawled on the couch tossing a tennis ball; red-circled calendar; impact shake and 6 badge at 4.3-4.6s; slow push-in', '01'),
 ('shot_02_shrug', 5.0, 150, 'Danny shrugs with a thumbs up, says it is only 650 words; slow zoom into the laptop: "Ever since" and a blinking cursor', '02,03'),
 ('shot_03_tabs', 5.0, 150, 'Night, Day 3, 2 AM: tired face lit by the laptop, six generic tabs pop in, clock 2:00, pull-back to a wide room', '04'),
 ('shot_04_sample-essay', 5.0, 150, 'Copying a sample essay doc "How Soccer Taught Me Leadership"; ghost copies fan out and fade into the dark; impact at 3.2s', '05'),
 ('shot_05_carnile', 9.0, 270, 'Bookmark click, Carnile chat pops in; Carnile asks two short questions, Danny types one short answer', '06,07'),
 ('shot_06_writing', 5.0, 150, 'Danny writes fast; Your draft counter 0 to 650/650; check pop; tennis ball forgotten in the foreground', '08'),
 ('shot_07_twist', 6.0, 180, '4 AM: application page with an unclicked Submit button, Danny rubs his eyes and looks to camera; last 12 frames frozen', '09,10')]
def sh(c): subprocess.run(c, shell=True, check=True)
for d in ('final', 'audio', 'shots', 'stills', 'src'): os.makedirs(f'{PKG}/{d}', exist_ok=True)
os.makedirs(D + '/build', exist_ok=True)
with open(D + '/build/concat.txt', 'w') as f:
    for s, *_ in SHOTS: f.write(f"file '{D}/out/{s}.mp4'\n")
for s, *_ in SHOTS: sh(f'cp {D}/out/{s}.mp4 {PKG}/shots/')
# 1) captionless with audio
CL = f'{PKG}/final/final_captionless_audio.mp4'
sh(f'ffmpeg -v error -y -f concat -safe 0 -i {D}/build/concat.txt -i {A}/mixed_master.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 41.0 -movflags +faststart {CL}')
# 2) captions
FIN = f'{PKG}/final/{DATE}_seniorcore01_danny-doesnt-care_FINAL.mp4'
sh(f'ffmpeg -v error -y -f concat -safe 0 -i {D}/build/concat.txt -framerate 30 -i {D}/build/captions/frame_%04d.png -i {A}/mixed_master.wav '
   f'-filter_complex "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset veryfast -crf ${{CRF:-18}} -pix_fmt yuv420p -r 30 -c:a aac -b:a 192k -ar 48000 -ac 2 -t 41.0 -movflags +faststart {FIN}'.replace('${CRF:-18}', os.environ.get('CRF', '18')))
# 3) stills + contact sheet + shotlist
fnt = ImageFont.truetype('/usr/share/fonts/truetype/montserrat/Montserrat-ExtraBold.ttf', 56)
tiles = []; rows = []; t0 = 0.0
for i, (s, dur, fr, desc, lines) in enumerate(SHOTS, 1):
    still = f'{PKG}/stills/{s}_mid.png'
    sh(f'ffmpeg -v error -y -i {D}/out/{s}.mp4 -vf "select=eq(n\\,{fr // 2})" -frames:v 1 {still}')
    tiles.append((i, Image.open(still).convert('RGB')))
    rows.append([i, s + '.mp4', f'{t0:g}', f'{dur:g}', fr, 30, '1080x1920', desc, lines]); t0 += dur
tw, th = 540, 960
sheet = Image.new('RGB', (tw * 4, th * 2), (20, 20, 20))
for i, im in tiles:
    t = im.resize((tw, th)); d = ImageDraw.Draw(t); d.rectangle((0, 0, 90, 80), fill=(0, 0, 0)); d.text((18, 6), str(i), font=fnt, fill=(255, 212, 0))
    sheet.paste(t, (((i - 1) % 4) * tw, ((i - 1) // 4) * th))
sheet.save(f'{PKG}/contact_sheet.png')
with open(f'{PKG}/shotlist.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['shot', 'filename', 'start_time_in_final', 'duration_s', 'frames', 'fps', 'resolution', 'description', 'audio_lines']); w.writerows(rows)
print('assembled')
