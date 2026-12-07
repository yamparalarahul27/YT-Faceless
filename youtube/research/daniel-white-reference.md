# Daniel White reference review

Local supplied reference: Daniel White Transformers opening blackout recreation,24.042s,1920×1080,60fps. Reviewed full one-second contact sheet and250ms transformation sequence8.5–11.5s. No source-code provenance can be proved from the rendered video alone; end credit visibly identifies sprite-stacking.

## What creates the quality

- Consistent elevated three-quarter scene view and scale. Mostly stable framing; quality is not dependent on camera tricks.
- Objects retain depth and silhouettes as components turn. Transformation unfolds in staggered parts rather than switching flat views.
- Background people and vehicles respond, with trajectories and spacing in the same ground plane.
- Light pools, coherent shadows, cyan emissive surfaces and explosions share the scene.
- Strong anticipation, sequential action, settling and aftermath. Foreground/background occlusion is consistent.
- Detail is sized to the wide scene. Our oversized frontal face magnifies every seam.60fps helps but cannot repair geometry or contact.

## Current episode mismatch

The upstream carve/export tools are used in prepare_character.py,prepare_sprites.py and build_environment.py; volume props/sets/chair are drawn in one canvas. Huang animation remains a custom frontal/profile cutout hybrid. That shortcut is the cause of discrete turns, seams and contact issues; using the repository does not automatically confer the reference production quality.

## Revised implementation direction

Build a genuinely articulated volume character with separate head/torso/upper arms/forearms/thighs/shins, one joint hierarchy and continuous yaw. Use the upstream VoxelVolume/export_part and articulated-rig approach, with normals/lighting rather than stretching texture slices. Keep a consistent elevated portrait camera and stage the boardroom as one depth-sorted set. Seat, tabletop and hands need coordinates in the same world; solve feet/hand contact before cinematics. Test a short turn→walk→sit→stand scene before replacing the whole episode. Retain narration and44s pacing while correcting the visual foundation.

## Rejected experiment

A cylindrical front/profile texture reprojection distorted the nose and trailed an arm. It is archived privately under local/experiments/v7-rejected and removed from the active preview. V6 remains the last exported cut; no new completed cut is claimed by this reference review.
