"""Local alternate narrator for the portrait-first cut; no cloned voice input."""
from pathlib import Path
import json
import soundfile as sf
from kokoro_onnx import Kokoro
P=Path(__file__).resolve().parent
out=P.parents[1]/'local/audio/narrator-v3';out.mkdir(parents=True,exist_ok=True)
cache=Path.home()/'.cache/hyperframes/tts'
engine=Kokoro(str(cache/'models/kokoro-v1.0.onnx'),str(cache/'voices/voices-v1.0.bin'))
lines=[
"NVIDIA said no. Jensen Huang wasn't coming back.",
"Six days later, he was CEO again.",
"So, what changed?",
"He had resigned amid a personal-conduct controversy. The board ruled out rehiring him.",
"Then pressure built. Reuters reported support from investors, industry leaders, and President Trump.",
"The board reversed course. It cited renewed confidence in Huang, and U.S. government input on national-security risk.",
"The stock jumped thirty-one and a half percent that day.",
"A comeback? Yes. A clean slate? No.",
"NVIDIA said its independent investigation would continue.",
"Now, he has to deliver on NVIDIA's promises, and rebuild trust.",
"He got his job back. The questions didn't disappear.",
"That's the why behind tech."
]
metadata=[]
for i,text in enumerate(lines):
    audio,sr=engine.create(text,voice='am_michael',speed=1.10,lang='en-us')
    file=out/f'line-{i+1:02}.wav';sf.write(file,audio,sr)
    metadata.append({'text':text,'duration':len(audio)/sr,'file':str(file),'voice':'am_michael','speed':1.10})
    print(i+1,round(len(audio)/sr,2),text,flush=True)
(out/'metadata.json').write_text(json.dumps({'engine':'Kokoro-82M','voice':'am_michael','chunks':metadata},indent=2))
# Keep a contrasting opening sample for an optional future A/B review.
audio,sr=engine.create(lines[0]+' '+lines[1],voice='af_sky',speed=1.06,lang='en-us')
sf.write(out/'alternate-opening-af-sky.wav',audio,sr)
