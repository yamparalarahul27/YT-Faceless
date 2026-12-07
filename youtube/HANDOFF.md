# Agent handoff

Updated: 2026-12-07

## Owner direction

Faceless YouTube Shorts in English, explaining the WHY behind tech. Use the owner's own cloned voice through local Chatterbox and use danielwh2/sprite-stacking for visuals. Channel: https://www.youtube.com/channel/UCoACCH1y8abRcXLLlkTB25w. Legacy app cleanup remains deferred.

## Current result

EP-001 explains Jensen Huang's comeback, using the approved highs-and-lows revision in episodes/jensen-huang-comeback/SCRIPT.md. The first visual cut is rendered at videos/jensen-huang-comeback/renders/jensen-huang-comeback-v1.mp4: 47.87s, 1080×1920, 30fps. Preview: http://localhost:3002/#project/jensen-huang-comeback. Source is in that project's README.md, SPEC.md and REVIEW.md.

The video uses 56-layer chair/server props made through the supplied repo's actual carving workflow and an original stacked question-mark signature. Narration, music, light effects and captions are assembled. Owner chose subtle tension music plus light effects. Ending: THE WHY BEHIND TECH / “That’s the why behind tech.”

## Local voice setup

Runner rebuilt in ~/.venvs/yrahulyt-chatterbox-runtime with recovered Chatterbox weights. A 12-second Original-voice-sample.m4a from the November 7 media project is the reference. Private config, converted reference, audio chunks, local transcripts and logs remain under ~/.cache/yrahulyt-production/local, linked at youtube/local and excluded from Git. Video assets/audio and renders also remain local. See scripts/README.md and the video README for reproduction. Do not push voice samples or narration into Git.

## Next action

Owner reviews the rendered first cut for voice likeness, visual style, pacing and ending. Iterate on the specific feedback. The chair's cushion texture is the weakest visual; a simpler art pass is possible. Refresh reporting before publication. Do not present this cut as already published.

## Validation

HyperFrames check passed with zero errors. Phone-size beat frames, cut strips and exported frames were inspected. Final narration transcribed in sequence without the earlier repeated question. Export has H.264/AAC and measured audio levels; the agent did not hear the audio. Read REVIEW.md for retained warnings.
