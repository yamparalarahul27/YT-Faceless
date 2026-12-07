"""Assemble approved voice chunks, captions, music and editable HyperFrames files."""
from pathlib import Path
import html
import json
import math
import shutil
import subprocess
import numpy as np
import soundfile as sf
from PIL import Image, ImageDraw

P = Path(__file__).resolve().parent
LOCAL = P.parents[1] / 'local'
ASSETS = P / 'assets'
ALTERNATE = LOCAL / 'audio/narrator-v3/metadata.json'
META = json.loads((ALTERNATE if ALTERNATE.exists() else LOCAL / 'audio/episode-001-v2.json').read_text())
PLAYBACK_RATE = 1.08
GAPS = [g/PLAYBACK_RATE for g in [.12, .20, .08, .12, .12, .15, .12, .15, .10, .12, .15, .60]]
HEADLINES = ['NO COMEBACK.', "HE'S BACK.", 'WHAT CHANGED?', 'THE EXIT.',
             'PRESSURE.', 'THE REVERSAL.', '+31.5%', 'A COMEBACK?<br>CLEAN SLATE?',
             'STILL UNDER<br>SCRUTINY.', 'DELIVER.<br>REBUILD TRUST.',
             'JOB BACK.<br>QUESTIONS STAY.', 'THE <b>WHY</b><br>BEHIND TECH']
LABELS = ['JENSEN HUANG · NVIDIA', 'SIX DAYS LATER · NOV 23', 'THE REVERSAL',
          'THE DEPARTURE', 'REUTERS REPORTING', 'COMPANY STATEMENT',
          'RETURN-DAY CLOSING CHANGE', 'A TURN IN THE STORY', 'COMPANY STATEMENT',
          'WHAT TO WATCH · ANALYSIS', 'THE TAKEAWAY', 'A SERIES BY RAHUL']
parts, chapters = [], []
clock = 0.0
for i, chunk in enumerate(META['chunks']):
    file = Path(chunk['file']) if ALTERNATE.exists() else LOCAL / f'audio/episode-001-v2-{i+1:02}.wav'
    if i in [2, 4] and not ALTERNATE.exists():
        repair = LOCAL / f'audio/episode-001-v2-repair-{1 if i == 2 else 2:02}.wav'
        if repair.exists(): file = repair
    paced=LOCAL/f'audio/paced-{i:02}.wav'
    subprocess.run(['ffmpeg','-y','-v','error','-i',str(file),'-af',f'atempo={PLAYBACK_RATE}',str(paced)],check=True)
    pcm, sr = sf.read(paced, dtype='float32')
    chapter = {'index':i, 'start':round(clock,3), 'speech_duration':len(pcm)/sr,
               'text':chunk['text'], 'headline':HEADLINES[i], 'label':LABELS[i]}
    parts += [pcm, np.zeros(round(GAPS[i]*sr),dtype='float32')]
    clock += len(pcm)/sr+GAPS[i]
    chapter['end']=round(clock,3)
    chapters.append(chapter)
DURATION = round(clock,3)
AUDIO = ASSETS / 'audio'
AUDIO.mkdir(parents=True,exist_ok=True)
sf.write(AUDIO/'narration-raw.wav',np.concatenate(parts),sr)
subprocess.run(['ffmpeg','-y','-v','error','-i',str(AUDIO/'narration-raw.wav'),
                '-af','loudnorm=I=-16:TP=-1.5:LRA=7','-ar','48000',str(AUDIO/'narration.wav')],check=True)
# Original, quiet A-minor synth score. This is composed here, not copied from a track.
rate=24000; n=round(DURATION*rate); t=np.arange(n)/rate
music=np.zeros(n)
beat=60/88
notes=[110,164.8138,130.8128,146.8324,110,164.8138,130.8128,164.8138]
for k, at in enumerate(np.arange(0,DURATION,beat)):
    start=round(at*rate); size=min(round(beat*1.8*rate),n-start)
    tt=np.arange(size)/rate; freq=notes[k%len(notes)]
    env=(1-np.exp(-tt*80))*np.exp(-tt*3.2)
    music[start:start+size] += env*(np.sin(2*np.pi*freq*tt)+.18*np.sin(2*np.pi*freq*2*tt))*.09
pad=(np.sin(2*np.pi*55*t)+.25*np.sin(2*np.pi*82.4069*t))*.025
mix=(music+pad)*np.minimum(t/1.3,1)*np.minimum((DURATION-t)/1.8,1)
# Pull the score back at the investigation turn; the narration stays dominant.
turn=chapters[8]['start']
mix*=np.where((t>=turn)&(t<chapters[10]['start']),.45,1)
sf.write(AUDIO/'tension-score.wav',mix,rate)
# Original brand mark: twelve stacked extrusions of a pixel question mark.
W,H,N=48,54,12
strip=Image.new('RGBA',(W*N,H))
for z in range(N):
    im=Image.new('RGBA',(W,H)); d=ImageDraw.Draw(im)
    color=(int(190+z*5.8),int(116+z*6),int(40+z*4.1),255)
    for box in [(12,3,35,8),(6,9,11,20),(36,9,41,26),(30,27,35,32),(24,33,29,38),(24,45,29,50)]:d.rectangle(box,fill=color)
    strip.paste(im,(z*W,0))
strip.save(ASSETS/'sprites/question.png')
(ASSETS/'chapters.json').write_text(json.dumps(chapters,indent=2))
(P/'compositions').mkdir(exist_ok=True)
# Use measured Whisper word times when available; otherwise show short phrase estimates.
transcript=LOCAL/('audio/narrator-v3-final-transcript.json' if ALTERNATE.exists() else 'audio/episode-001-v2-final-transcript.json')
captions=[]
if transcript.exists():
    import difflib
    import re
    def norm(text):
        return re.sub(r'[^a-z0-9]', '', text.lower().replace('’', "'"))
    recognized=[]
    for seg in json.loads(transcript.read_text())['transcription']:
        text=seg['text'].strip()
        if text and not text.startswith('['):
            recognized.append({'text':text,'start':seg['offsets']['from']/1000/PLAYBACK_RATE,'end':seg['offsets']['to']/1000/PLAYBACK_RATE})
    for ch in chapters:
        expected=ch['text'].split()
        heard=[r for r in recognized if ch['start'] <= (r['start']+r['end'])/2 < ch['start']+ch['speech_duration']]
        aligned=[None]*len(expected)
        matcher=difflib.SequenceMatcher(None,[norm(w) for w in expected],[norm(w['text']) for w in heard],autojunk=False)
        for tag,a,b,c,d in matcher.get_opcodes():
            if tag=='insert':continue
            if tag=='equal':
                for k in range(b-a):aligned[a+k]=[heard[c+k]['start'],heard[c+k]['end']]
            else:
                lo=heard[c]['start'] if c<len(heard) else ch['start']+ch['speech_duration']
                hi=heard[d-1]['end'] if d>c else lo+.12
                for k in range(b-a):aligned[a+k]=[lo+(hi-lo)*k/max(1,b-a),lo+(hi-lo)*(k+1)/max(1,b-a)]
        group=[]
        for k,w in enumerate(expected):
            times=aligned[k] or [ch['start']+ch['speech_duration']*k/len(expected),ch['start']+ch['speech_duration']*(k+1)/len(expected)]
            lo=max(ch['start'],times[0]);hi=min(ch['start']+ch['speech_duration'],times[1])
            group.append({'text':w,'start':lo,'end':max(lo+.03,hi)})
            if len(group)>=4 or w.endswith(('.', '?', '!')):
                captions.append({'text':' '.join(x['text'] for x in group),'start':group[0]['start'],'end':group[-1]['end']+.08});group=[]
        if group:captions.append({'text':' '.join(x['text'] for x in group),'start':group[0]['start'],'end':group[-1]['end']+.08})

else:
    for ch in chapters:
        words=ch['text'].split(); length=len(words)
        for start in range(0,length,4):
            end=min(start+4,length)
            captions.append({'text':' '.join(words[start:end]),'start':ch['start']+ch['speech_duration']*start/length,
                             'end':ch['start']+ch['speech_duration']*end/length})
if transcript.exists():
    def cue(chapter,word,default):
        matches=[r['start']-chapter['start'] for r in recognized
                 if chapter['start']<=r['start']<chapter['end'] and norm(r['text'])==word]
        return max(0,matches[0]-.1) if matches else default
    chapters[4]['pressureCues']=[cue(chapters[4],word,1+j*1.1) for j,word in enumerate(['investors','industry','trump'])]
    chapters[5]['govAt']=cue(chapters[5],'government',chapters[5]['speech_duration']*.62)
    chapters[7]['cleanAt']=cue(chapters[7],'clean',chapters[7]['speech_duration']*.55)
    chapters[7]['noAt']=cue(chapters[7],'no',chapters[7]['speech_duration']*.84)
    (ASSETS/'chapters.json').write_text(json.dumps(chapters,indent=2))
for i,c in enumerate(captions):
    c['end']=min(c['end'],captions[i+1]['start'] if i+1<len(captions) else DURATION)
(ASSETS/'captions.json').write_text(json.dumps(captions,indent=2))
shots='\n'.join(f'''<section id="shot-{i}" class="clip shot" data-start="{c['start']}" data-duration="{c['end']-c['start']:.3f}" data-track-index="2" data-beat="{c['start']}">
<p class="eyebrow" data-layout-allow-safe-zone="true">{c['label']}</p><h1 data-layout-allow-safe-zone="true" class="headline {'market' if i==6 else 'brand' if i==11 else 'compact' if i in [7,8,9,10] else ''}">{c['headline']}</h1>
</section>''' for i,c in enumerate(chapters))
story=f'''<template>
<style>
#root {{position:absolute;inset:0;font-family:Inter;color:#F5F1E7;}}
#story-ground {{position:absolute;inset:0;background:#141715;}}
#stack-canvas {{position:absolute;inset:0;width:1080px;height:1920px;}}
.shot {{position:absolute;inset:0;}}
.eyebrow {{position:absolute;top:96px;left:110px;margin:0;width:800px;font:600 29px Inter;letter-spacing:3px;color:#C2CABB;text-align:center;}}
.headline {{position:absolute;top:162px;left:105px;width:810px;font:84px/1.02 'Archivo Black';letter-spacing:-3px;text-align:center;margin:0;}}
.market {{font-size:170px;color:#8DCE49;top:160px;}}
.compact {{font-size:68px;top:145px;line-height:1.03;}}
.brand {{top:855px;font-size:76px;line-height:1.13;letter-spacing:-2px;}}
.brand b {{color:#FFBB59;}}
</style>
<div id="root" data-composition-id="story" data-width="1080" data-height="1920">
<div id="story-ground" class="clip" data-start="0" data-duration="{DURATION}" data-track-index="0"></div>
<canvas id="stack-canvas" class="clip" data-start="0" data-duration="{DURATION}" data-track-index="1" width="1080" height="1920" data-layout-ignore="true"></canvas>
{shots}
</div>
<script>
window.__hf=window.__hf||{{}};window.__hf.buildReady=window.__hf.buildReady||{{}};
window.__hf.buildReady.story=document.fonts.ready.then(()=>window.initStackScene(document.getElementById('stack-canvas'),{json.dumps(chapters)},{DURATION})).then(renderAt=>{{
 const state={{t:0}};const tl=gsap.timeline({{paused:true}});
 tl.to(state,{{t:{DURATION},duration:{DURATION},ease:'none',onUpdate:()=>renderAt(state.t)}},0);
 window.__timelines.story=tl;
}});
</script>
</template>'''
(P/'compositions/story.html').write_text(story)
caphtml='\n'.join(f'<div id="cap-{i}" class="clip caption" data-layout-allow-safe-zone="true" data-layout-allow-caption-zone="true" data-start="{c["start"]:.3f}" data-duration="{max(.02,c["end"]-c["start"]):.3f}" data-track-index="0"><span>{html.escape(c["text"])}</span></div>' for i,c in enumerate(captions))
(P/'compositions/captions.html').write_text(f'''<template><style>
#root {{position:absolute;inset:0;color:#F5F1E7;font-family:Inter;}}
.caption {{position:absolute;left:110px;top:1450px;width:800px;text-align:center;font:600 54px/1.16 Inter;}}
.caption span {{background:#141715;padding:10px 14px;box-decoration-break:clone;-webkit-box-decoration-break:clone;}}
</style><div id="root" data-composition-id="captions" data-width="1080" data-height="1920">{caphtml}</div>
<script>const tl=gsap.timeline({{paused:true}});tl.to({{}},{{duration:{DURATION}}},0);window.__timelines.captions=tl;</script></template>''')
sfx='\n'.join(f'<audio id="sfx-{i}" class="clip" src="assets/sfx/{kind}.mp3" data-start="{at:.3f}" data-duration="{dur}" data-volume="{volume}" data-track-index="4"></audio>' for i,(at,kind,dur,volume) in enumerate([
    (chapters[1]['start'],'whoosh',.6,.10),(chapters[3]['start']+1.8,'click',.4,.13),
    (chapters[5]['start'],'whoosh',.6,.08),(chapters[7]['start']+chapters[7].get('noAt',chapters[7]['speech_duration']*.84),'click',.4,.12),
    (chapters[11]['start']+.35,'click',.4,.15)]))
(P/'index.html').write_text(f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080,height=1920">
<title>Why NVIDIA brought Jensen Huang back — The WHY Behind Tech</title>
<script src="assets/gsap.min.js"></script><script src="assets/environment-meta.js"></script><script src="assets/volume-data.js"></script><script src="assets/volume-renderer.js"></script><script src="assets/stack-renderer.js"></script>
<style>*{{box-sizing:border-box}}html,body{{margin:0;width:1080px;height:1920px;overflow:hidden;background:#141715}}#root{{position:relative;width:1080px;height:1920px}}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DURATION}" data-width="1080" data-height="1920" data-fps="30">
<div id="story" class="clip" data-composition-id="story" data-composition-src="compositions/story.html" data-start="0" data-duration="{DURATION}" data-width="1080" data-height="1920" data-track-index="0" data-track-kind="graphics"></div>
<div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DURATION}" data-width="1080" data-height="1920" data-track-index="1" data-track-kind="captions"></div>
<audio id="narration" class="clip" src="assets/audio/narration.wav" data-start="0" data-duration="{DURATION}" data-volume="1" data-track-index="2"></audio>
<audio id="score" class="clip" src="assets/audio/tension-score.wav" data-start="0" data-duration="{DURATION}" data-volume="0.65" data-fade-in="0.3" data-fade-out="1" data-track-index="3"></audio>
{sfx}</div><script>window.__timelines=window.__timelines||{{}};const tl=gsap.timeline({{paused:true}});tl.to({{}},{{duration:{DURATION}}},0);window.__timelines.main=tl;</script></body></html>''')
print(f'Built {DURATION:.3f}s, {len(chapters)} story beats, {len(captions)} caption groups')
