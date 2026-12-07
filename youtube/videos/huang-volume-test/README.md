# Huang articulated volume motion test

12-second portrait test. The head, glasses, nose, hair, torso, pelvis, upper/lower arms, hands, thighs, shins and shoes are occupied voxels. Build uses upstream sprite-stacking VoxelVolume/export_part/write_rig_manifest APIs; strips and normals are in assets/stacks. The renderer meshes those same volumes into exterior quads for arbitrary joint rotation, then sorts character and furniture surfaces in shared world depth. No image switching or texture morphing.

## Sequence

0–1.8s: head leads a continuous quarter-turn.1.8–4.8s: walk to chair.4.9–5.65s: turn toward desk.5.8–7.45s: sit with feet fixed.7.45–8.7s: hold palm contact.8.7–10.5s: rise and release hands.10.5–12s: settle.

World contacts: cushion top27, seated pelvis bottom27. Tabletop47, palms bottom47. Standing hips46, seated hips31, feet2; shoe soles0. Spine moves forward during standing. Two-bone IK and wrist rotation connect contact targets to rigid volume parts.

## Run

Use Python with Pillow/NumPy and the existing upstream repo under youtube/local/sprite-stacking.

```sh
python build_assets.py
npx hyperframes preview --background
npx hyperframes check --json
npx hyperframes render --quality high --fps 30 --output renders/huang-articulated-test-v1.mp4
```

Preview: http://localhost:3003/#project/huang-volume-test

This test is silent and uses a fixed elevated camera. The reference is the standard for continuous geometry, staging and contact. This is a motion/rig proof, not a claim of matching its finished asset detail, lighting or effects. The likeness is still stylized. The prior episode remains available.
