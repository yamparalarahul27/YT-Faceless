"""Generate local narration with the owner's Chatterbox reference voice."""
import argparse
import json
import os
from pathlib import Path

os.environ.setdefault('HF_HUB_OFFLINE', '1')
os.environ.setdefault('PYTORCH_ENABLE_MPS_FALLBACK', '1')

import soundfile as sf
import torch
from chatterbox.tts import ChatterboxTTS

parser = argparse.ArgumentParser()
parser.add_argument('--config', type=Path, required=True)
parser.add_argument('--text', type=Path, required=True)
parser.add_argument('--output', type=Path, required=True)
args = parser.parse_args()
config = json.loads(args.config.read_text())
torch.manual_seed(config.get('seed', 42))
torch.set_num_threads(6)
device = config.get('device', 'mps' if torch.backends.mps.is_available() else 'cpu')
print(f'Loading cached Chatterbox on {device}', flush=True)
model = ChatterboxTTS.from_local(config['model_dir'], device=device)
model.prepare_conditionals(config['reference'], exaggeration=0.35)
chunks = [s.strip() for s in args.text.read_text().split('\n\n') if s.strip()]
parts = []
metadata = []
for i, text in enumerate(chunks):
    print(f'Generating {i + 1}/{len(chunks)}: {text}', flush=True)
    wav = model.generate(text, exaggeration=0.35, cfg_weight=0.5)
    pcm = wav.squeeze().cpu().numpy()
    parts.append(pcm)
    metadata.append({'text': text, 'duration': len(pcm) / model.sr})
    part_path = args.output.with_name(f'{args.output.stem}-{i + 1:02}.wav')
    part_path.parent.mkdir(parents=True, exist_ok=True)
    sf.write(part_path, pcm, model.sr)
import numpy as np
silence = np.zeros(int(model.sr * 0.18), dtype=np.float32)
joined = np.concatenate([piece for i, part in enumerate(parts)
                         for piece in ([silence, part] if i else [part])])
sf.write(args.output, joined, model.sr)
args.output.with_suffix('.json').write_text(json.dumps({
    'engine': 'chatterbox-tts 0.1.2', 'device': device,
    'sample_rate': model.sr, 'duration': len(joined) / model.sr,
    'chunks': metadata}, indent=2))
print(f'Wrote {args.output}; {len(joined) / model.sr:.2f}s', flush=True)
