# Agent handoff

Updated: 2026-12-07

## Owner direction

Faceless YouTube Shorts in English, explaining the WHY behind tech. Use the owner's own cloned voice through local Chatterbox and use danielwh2/sprite-stacking for visuals. Channel: https://www.youtube.com/channel/UCoACCH1y8abRcXLLlkTB25w. Legacy app cleanup remains deferred.

## Current result

EP-001 explains Jensen Huang's comeback, using the approved highs-and-lows revision in episodes/jensen-huang-comeback/SCRIPT.md. The portrait-first Michael-narrator cut is rendered at videos/jensen-huang-comeback/renders/jensen-huang-comeback-v7.mp4: approximately 44s, 1080×1920, 30fps. Preview: http://localhost:3002/#project/jensen-huang-comeback. Source is in that project's README.md, SPEC.md and REVIEW.md.

The current revision adds a Jensen caricature with leather and navy return-jacket states, a sourced NVIDIA logo, and imagined campus/boardroom/server-hall sets. It uses a hybrid character rig (lower-body layers plus an identity/wardrobe decal) and actual upstream VoxelVolume-generated environment strips, alongside carved servers and the original signature. Narration, music, light effects and captions are assembled. Owner chose subtle tension music plus light effects. Ending: THE WHY BEHIND TECH / “That’s the why behind tech.”

## Local voice setup

Runner rebuilt in ~/.venvs/yrahulyt-chatterbox-runtime with recovered Chatterbox weights. A 12-second Original-voice-sample.m4a from the November 7 media project is the reference. Private config, converted reference, audio chunks, local transcripts and logs remain under ~/.cache/yrahulyt-production/local, linked at youtube/local and excluded from Git. Video assets/audio and renders also remain local. See scripts/README.md and the video README for reproduction. Do not push voice samples or narration into Git.

## Next action

Owner reviews the rendered first cut for voice likeness, visual style, pacing and ending. Iterate on the specific feedback. Review the new character style, wardrobe chronology, camera/environment changes and badge timing. Refresh reporting before publication. Do not present this cut as already published.

## Validation

HyperFrames check passed with zero errors. Phone-size beat frames, cut strips and exported frames were inspected. Final narration transcribed in sequence without the earlier repeated question. Export has H.264/AAC and measured audio levels; the agent did not hear the audio. Read REVIEW.md for retained warnings.

## Latest direction

Owner says the voice/vibe still needs a stronger hook and authorizes replacing the clone. Owner also requires full-portrait-focused graphics and motion. Next version uses a local alternate narrator and a portrait-first camera/layout; preserve v1/v2 for comparison.

## Current selected voice and framing

Owner listened to Michael/Sky opening tests and selected “Michael — direct documentary delivery.” Current narration is local Kokoro am_michael at speed 1.10, replacing the clone for v3. User explicitly wants full 9:16 frame use for Instagram and YouTube, with captions lower rather than reserving large areas for hypothetical descriptions/UI. Titles begin near y=162; captions near y=1450. Environment fills the frame, character is larger, and pressure props reveal vertically on narrator word cues. Build picks local/audio/narrator-v3/metadata.json when it exists. Current script is SCRIPT.md; older clone wording is preserved as SCRIPT-v2.md.

V4 supersedes v3 blocking after owner feedback: actor stays centered at one scale, no repeated entrances/exits or closing doors. Fixed centered unobscured NVIDIA logo, aligned pressure rows, dimmed backgrounds. See SPEC.md V4 correction.

V5 supersedes the static actor in v4: articulated shoulder/hip/knee movement, approach-and-stop, single flashback departure, sit on board reversal, stand for final challenge. Rig is a frontal texture cutout in the same canvas; sets/chair are sprite stacks. SPEC.md records timing. User wants physical acting on meaningful story actions, with proper contact and spacing.

V6 is current: foreground table correctly occludes seated actor, profile departure turns face/body toward motion, no translucent turn blend, tightened43.7s pacing via pitch-preserving1.08 tempo. build_video.py scales caption recognition offsets and gaps; original narration chunks stay private and unchanged. Direction extraction script is tracked.

## Articulated volume test

User requested a short turn/walk/sit/stand proof before rebuilding the episode. New project videos/huang-volume-test uses upstream VoxelVolume/export_part/rig manifest and a shared world-space renderer with actual rigid volume joints.12s silent portrait export: renders/huang-articulated-test-v1.mp4. Preview http://localhost:3003/#project/huang-volume-test. This is awaiting the owner's motion/contact review; do not claim the finished reference quality has been reached. The episode v6 remains separate. Read test README/SPEC/REVIEW for exact geometry and limitations.

## V7 combination

Current episode integrates the full-volume rig with more detailed identity-informed face/hair and rounded jacket/limbs. Source: build_volume_assets.py, assets/volume-data.js, assets/volume-renderer.js. Do not re-enable the earlier flat actor implementation. Art direction preserves old environments/pressure visuals, Michael voice and original end branding. Review the v7 export for character likeness and story motion; the separate12s test remains unchanged.
