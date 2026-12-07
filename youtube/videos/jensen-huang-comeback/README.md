# EP-001 — Jensen Huang comeback

Current portrait/narrator revision (v3): **43.67 seconds**, **1080×1920**, **30 fps**, H.264 video with AAC stereo audio. Local output: `renders/jensen-huang-comeback-v7.mp4`. The v1 and v2 clone-based renders are preserved.

Contains the owner-selected Michael narration of the approved reversal story, an original quiet synth tension bed, light bundled click/whoosh effects, captions, actual sprite-stacked props, and the recurring question-mark signature.

## Preview or render

From this folder:

```sh
npx hyperframes preview --background
npx hyperframes preview --status
npx hyperframes check --json
npx hyperframes render --quality high --fps 30 --output renders/jensen-huang-comeback-v7.mp4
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

## Character-led revision (v2)

Jensen now leads the scene in two consistent outfit states: signature leather before the return, and a navy collared jacket after. A hybrid rig combines source-carved lower-body layers with an upper-body identity/wardrobe decal, keeping face and clothing clear. The avatar is not a fully articulated 3D model. The official NVIDIA mark is a sourced SVG decal. The campus, boardroom, server aisle and pressure/investigation props are original illustrative sets.

Rebuild the additional artwork (from this directory, with the private local upstream clone available):

```sh
~/.venvs/yrahulyt-chatterbox-runtime/bin/python prepare_character.py
~/.venvs/yrahulyt-chatterbox-runtime/bin/python build_environment.py
~/.venvs/yrahulyt-chatterbox-runtime/bin/python build_video.py
```

See source/ASSET-NOTES.md for outfit references, generated artwork and logo provenance. source/*-check.png shows raw carve previews; delivery includes documented texture/rig corrections. The reference photo itself stays local and is not rendered or committed.

## Portrait / narrator revision (v3)

Owner selected Michael after hearing local opening samples. generate_narrator.py uses installed Kokoro-82M am_michael at speed 1.10; no reference voice is supplied for this version. Build automatically prefers its ignored local metadata/chunks when available. Run it with ~/.venvs/prempta-voice/bin/python, then run build_video.py with the Chatterbox runtime Python (its soundfile/NumPy/Pillow environment is reused for assembly).

The frame is now composed for Instagram Reels and YouTube Shorts using the full 9:16 area: larger foreground character, full-height architecture, overlay titles and captions around y=1450. Pressure reveals are arranged vertically. User explicitly requested this layout rather than large reserved UI/description areas; safe-zone annotations record that deliberate choice. Actual text clipping and contrast checks still run.

Narrator word times drive pressure, government-input and clean-slate cues. Local audio and previous MP4 versions remain excluded from Git.

## V7 integrated articulated cut

Build volume geometry with `python build_volume_assets.py` before building the video. It imports the upstream VoxelVolume/export_part API, exports strips and normal maps into assets/volume/stacks, and greedily meshes the same occupied voxels into assets/volume-data.js for arbitrary rigid joint rotation. Head is double-density and scaled to character world units in the mesh output; raw head slice export is higher resolution. The active renderer is assets/volume-renderer.js, called by stack-renderer.js for actor/furniture shots.

Original identity artwork informs the head surface colors; no flat face decal is composited onto the character. A rounder skull at double density, sculpted nose/glasses/mouth, swept silver-hair colors, rounded limbs and tapered jacket combine the early character direction with continuous 3D motion. Head leads pelvis yaw, walking uses stance/swing foot targets, and table/chair/hand/pelvis contacts share world coordinates. Intro/flashback jacket uses black coloration; return uses navy. Existing pressure props, environments, narrator, score, lower captions and branding remain. V6 and the motion test are preserved.
