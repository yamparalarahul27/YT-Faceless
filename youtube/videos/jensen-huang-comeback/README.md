# EP-001 — Jensen Huang comeback

First visual cut: **47.87 seconds**, **1080×1920**, **30 fps**, H.264 video with AAC stereo audio. Local output: `renders/jensen-huang-comeback-v1.mp4`.

Contains the owner's Chatterbox narration of the approved revision 2, an original quiet synth tension bed, light bundled click/whoosh effects, captions, actual sprite-stacked props, and the recurring question-mark signature.

## Preview or render

From this folder:

```sh
npx hyperframes preview --background
npx hyperframes preview --status
npx hyperframes check --json
npx hyperframes render --quality high --fps 30 --output renders/jensen-huang-comeback-v1.mp4
```

The local preview uses port 3002 on this machine. Source files are editable in HyperFrames. The audio and render are deliberately excluded from Git; they remain on the owner's MacBook.

## Actual use of sprite-stacking

Upstream: https://github.com/danielwh2/sprite-stacking
Pinned commit: `9cdad390731c235c1fab6f743f5e1c0d6647e23d`.

1. Generated original orthographic chair and server sheets. The first chair top view was incorrect; `source/chair-views-v2.png` is the corrected selected input. The original is retained.
2. `prepare_sprites.py` resamples to art resolution and invokes upstream `views_to_slices.py` with 56 layers, reading order, 24 colors, and the native top-down axis.
3. Reviewed the upstream eight-angle previews. `refine_chair.py` repairs the lower 25 layers of underconstrained pedestal/seat geometry while keeping the carved upper layers. `source/chair-carved.png` preserves the unmodified result.
4. `assets/stack-renderer.js` draws each layer bottom to top with a common rotation, 0.75 vertical squash, per-layer lift, nearest-neighbor pixels, and one final alpha outline. Entrances reveal the layers progressively. These are layered volumes, not single-image translations.
5. The original question-mark logo is a twelve-layer extrusion generated in `build_video.py`.

The compiled slice strips are committed, so the preview can use them without rerunning the slicer. To rebuild:

```sh
# From repository root; the clone lives in ignored local storage.
git clone https://github.com/danielwh2/sprite-stacking.git youtube/local/sprite-stacking
git -C youtube/local/sprite-stacking checkout 9cdad390731c235c1fab6f743f5e1c0d6647e23d
~/.venvs/yrahulyt-chatterbox-runtime/bin/python youtube/videos/jensen-huang-comeback/prepare_sprites.py
~/.venvs/yrahulyt-chatterbox-runtime/bin/python youtube/videos/jensen-huang-comeback/refine_chair.py
```

Upstream MIT notice: `source/SPRITE-STACKING-LICENSE`. Animation runtime: vendored GSAP 3.15.0, with its license notice retained in the distributed file header. The local HyperFrames registry caption example was consulted for text hierarchy; the film's captions are adapted to vertical framing and the approved script.

## Voice and composition reproduction

See `../../scripts/README.md`. Local Chatterbox chunks and machine configuration are available through the ignored `youtube/local` link. The repeated question was trimmed to its first complete utterance; Reuters was regenerated with pronunciation spelling while captions retain its canonical name. The source sample was preserved.

`build_video.py` assembles corrected chunks, inserts deliberate pauses, normalizes narration, composes the original music, aligns approved caption wording to local Whisper word times, and writes the editable HTML/timing files. Run with the Chatterbox runtime Python. It expects the existing private local audio chunks; it does not synthesize or upload them itself.

Private local cache: `~/.cache/yrahulyt-production/local`, linked as `youtube/local`. Generated HyperFrames state stays inside `.hyperframes/` for its locking protocol; it is ignored by Git and source line checks. Authored video code keeps the repository's 700-line cap.

## Verification and review

Read `REVIEW.md`. Exported video frames were inspected. FFprobe confirmed dimensions, duration and audio; the mix measured -13.8 LUFS integrated and -1.1 dBFS true peak. The agent measured and transcribed sound, but did not hear it. Review voice likeness, music balance, pacing and reporting before publication.
