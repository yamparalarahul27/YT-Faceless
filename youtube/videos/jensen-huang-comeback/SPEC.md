# Jensen Huang comeback — character-led visual revision

1080×1920, 30fps, approximately 47-second composition. Approved English reversal story, music, effects and series ending are retained. Owner selected local Michael narration after A/B samples.

## Character and outfit chronology

A recognizable pixel-art Jensen Huang leads the story: silver hair, rectangular glasses, black trousers, and two jacket states. Earlier/flashback scenes use his signature leather look. The comeback and subsequent scenes switch to a matte navy collared jacket, based on the return-day photo linked in source/ASSET-NOTES.md. This is an illustrated character, not a claim to reconstruct his private conduct or literal movements that day.

Both states were carved from original four-view art using the supplied sprite-stacking repo at commit 9cdad390731c235c1fab6f743f5e1c0d6647e23d. Each source volume has 96 slices. The delivery rig is hybrid: lower-body slices supply depth and walking motion, while a frontal upper-body decal preserves face, glasses, collar and zipper readability. Head/body drift and duplicate face/hand artifacts are removed. This tradeoff is intentional; do not describe the character as a fully articulated 3D model.

## Environments and props

Imagined campus pavilion, boardroom and server hall replace the empty plinth. They are illustrative settings, not architectural replicas of NVIDIA facilities. Pavilion, table, planter, investor coins, industry chip, civic-building symbol and investigation folder are authored with the upstream VoxelVolume API and rendered from exported slice strips. Rows of the original carved servers define the factory aisle.

A sourced NVIDIA eye/wordmark is mounted as a clean decal. It is not generated or redrawn. The character and setting share ground contact, shadows, gentle camera pushes, room perspective and deterministic motion. The exit pulls away; the comeback moves forward and changes wardrobe; pressure accumulates through three distinct props; scrutiny returns to the boardroom; delivery stakes use the server hall.

## Layout and identity

Palette: charcoal #141715, off-white #F5F1E7, amber #FFBB59, NVIDIA green on company assets, cooler slate/teal rooms. Headlines remain in the upper safe band; captions near y=1170. Essential copy avoids YouTube's lower/right controls. Archivo Black headings and Inter labels/captions.

The final amber pixel question mark and THE WHY BEHIND TECH signature are retained. No company logo replaces the series identity.

BANNED: fake documentary scenes, invented market graphs, generated corporate logos, noisy facial projection, detached head/hand planes, duplicate limbs, arbitrary wardrobe changes, blurred pixel art, and long subscribe screens.

## Evidence and scope

Follow ../../episodes/jensen-huang-comeback/SCRIPT.md. The 31.5% figure is return-day closing change. Company rationale and external reporting stay labeled separately. Refresh reporting before publication.

## Full portrait layout, per owner direction

Use the full 1080×1920 canvas for Instagram and YouTube. Scene architecture extends top to bottom; camera scale is around 1.7 for hero shots, with a larger foreground avatar. Overlaid headlines begin around y=162, source labels around y=96, captions around y=1450. No large empty header/footer is reserved for descriptions. User-requested safe-zone placement is annotated on text; this does not waive actual clipping or contrast errors. Pressure imagery moves down the vertical composition instead of forming a horizontal row.

Narrator: Kokoro-82M am_michael, speed 1.10, explicitly selected by the owner. Twelve speech chunks plus short editorial pauses; measured timing drives scene changes. The clean-slate badge and government-input/pressure reveals follow word timestamps.

## V4 blocking correction

Supersedes v3 staging: fixed centered actor at x540, baseline1345, scale9. No walking entrances/exits, door-closing animation, lateral camera drift or rack oscillation. One centered logo at x465/y325 (y355 for the market headline); no background logo decals. Consistent character scale across matching cuts, jacket switches on the cut. Pressure props use aligned icon/label rows at y730/985/1240. Background dressing is dimmed to preserve foreground silhouette. Captions remain y1450.

## V5 character acting

Supersedes static v4 blocking. Identity artwork is articulated into head/torso, independent shoulders, hips, knees and feet inside the same canvas renderer. Environments and chair remain upstream sprite stacks. Opening: small skeptical head/torso take. Return at3.405s: diagonal approach for1.65s, arm/leg gait settles at center. Flashback departure starts9.025s, walks off right over3.1s. Board reversal20s: lower onto chair over1.1s, knees bend, feet share floor baseline1345. Investigation: seated hold. Challenge37.085s: lean forward and rise over1.1s, then a restrained arm gesture. No gratuitous jump for stock price. No door animation. Logo and caption bounds retained.

## V6 direction, depth and pace

Profile/back textures extracted from the original four-view assets with prepare_direction_views.py. Departure uses a frontal anticipation, opaque directional-pose change, then right-facing profile gait; no crossfade ghosting. Foreground table is drawn after actor/chair, at baseline1290 with vertical projection0.55 to reveal seated torso while occluding lap. Folder lies on tabletop. Boardroom holds this depth order through the final stand. Narration receives pitch-preserving atempo1.08, all gaps and word timings scale by1/1.08; build duration43.661s. Michael voice and factual wording retained.

## V7 integrated character

Supersedes all cutout-rig stages. Fully occupied volume head/torso/limb parts, rendered as external voxel surfaces with rigid transforms. Head52×44×54voxels mapped into26×22×27world units with modest1.10× head-width styling. Identity skin/hair colors are projected onto voxels; glasses/nose/mouth occupy geometry. Capsule limbs and tapered torso replace rectangular blocks. Hero camera azimuth−0.12,scale9; board camera−0.28,scale8.1; shared directional lighting with0.57ambient. Table width compressed0.85 in world geometry to preserve portrait clearance. Tabletop47,palm bottom47,cushion27,pelvis bottom27. Original scene gradients reduced to0.28opacity below actor to preserve leg detail. Original44s Michael/audio/captions/branding retained.
