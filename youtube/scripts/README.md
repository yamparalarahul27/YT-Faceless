# Local voice generation

The owner confirmed using their own voice through Chatterbox. The existing model cache was found, but an executable runner was not recovered. An isolated Python 3.11 environment was created at `~/.venvs/yrahulyt-chatterbox-runtime` with `chatterbox-tts==0.1.2`.

A 12-second original speech sample was found in the owner's November 7 video project's Voice-review folder. A mono 24 kHz WAV conversion and machine-specific configuration live in ignored `youtube/local/`. The source recording was preserved. Listen to the reference and output when judging identity and quality; filenames and transcripts alone cannot verify a voice match.

## Run

From repository root:

```sh
~/.venvs/yrahulyt-chatterbox-runtime/bin/python youtube/scripts/generate_voice.py \
  --config youtube/local/voice-config.json \
  --text youtube/local/voice-test.txt \
  --output youtube/local/audio/voice-test.wav
```

Configuration fields: `model_dir` (cached checkpoint directory), `reference` (local voice WAV), optional `device` (`mps` or `cpu`), and `seed`. The runner uses local cached weights and does not upload the reference. Paragraphs generate separately, with 180 ms gaps. It writes WAV chunks, a joined WAV, and duration metadata. Chatterbox's watermarking remains enabled.

The isolated runtime needed compatible pins for NumPy, ONNX, ml-dtypes, s3tokenizer, and setuptools. Exact installed versions are recorded in `voice-requirements.txt`. Install those in a Python 3.11 virtual environment if rebuilding. Local paths and voice recordings stay outside Git.

The story text is a draft. Generating a voice preview does not mean the reporting, pronunciation, or final publication has been approved.

## Initial validation

The opening question and series signature generated successfully as a 4.34-second WAV at 24 kHz on MPS. Local Whisper transcription matched both requested lines. This checks intelligibility only; owner review of likeness, naturalness, and pronunciation is still needed.

The full first-story draft generated successfully at `youtube/local/audio/episode-001-draft.wav`: **50.44 seconds**, 24 kHz, nine separately generated paragraphs including the signature. This is a narration preview, not a rendered Short.

## Approved revision 2

Revision 2 was generated as episode-001-v2 chunks, corrected for a duplicated question and Reuters pronunciation, then assembled with deliberate gaps into the first visual cut. The final video is 47.87 seconds. See ../videos/jensen-huang-comeback/README.md for the audio assembly and export commands.
