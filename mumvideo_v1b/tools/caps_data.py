import json,os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
V=json.load(open('audio/voice_timings.json'))['lines'];O=json.load(open('overlay_text.json'))
narr=[dict(id=l['id'],text=l['text'],start=l['start'],end=l['end'],words=l['words']) for l in V if l['id'] in (1,8,12)]
open('src/shared/caps_data.js','w').write('window.CAPS='+json.dumps(dict(narr=narr,ov=O['captions'],imp=O['impact_flash_times']))+';')
