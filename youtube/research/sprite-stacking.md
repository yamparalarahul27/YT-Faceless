# Sprite-stacking for explanatory videos

Inspected: 2026-12-07. Source: [upstream README](https://github.com/danielwh2/sprite-stacking/blob/main/README.md). This is a documentation assessment; the tool has not been installed or run here.

## Documented capabilities

- Builds a voxel volume from top, side, front, and back pixel-art views, then cuts it into horizontal sprite layers.
- Produces rotatable fake-3D objects by rotating and vertically offsetting the layers.
- Provides a standalone HTML viewer with turntable, slice scan, exploded view, scenes, and interactive modes.
- Exports a 16-direction PNG sprite sheet. Its README does not document direct MP4 export.
- Requires Python 3, Pillow, and NumPy for slicing.

## Proposed uses for this channel

- Reuse a small cast of objects, such as computers, servers, routers, or storage devices.
- Reveal layers progressively while explaining a mechanism.
- Rotate an object to maintain continuity between narration beats.
- Place objects in simple scenes to show relationships.

Pixel-art objects are illustrative. They do not establish technical accuracy; explain logical systems with labeled diagrams when physical objects would mislead.

## Small feasibility test to do next

After a topic or sample object is selected: create one original four-view asset, slice it, inspect rotation and exploded layers, and test getting a short deterministic clip into the chosen video compositor. Save inputs, commands, tool revision, outputs, and observations. Check legibility at final viewing size before scaling up.

## Attribution and scope

The repository is MIT licensed; inspect and retain its [license](https://github.com/danielwh2/sprite-stacking/blob/main/LICENSE) when copying or distributing its code. Check the provenance of separately sourced art. Credit Daniel White's implementation where appropriate. Sprite stacking itself predates this repository, as upstream acknowledges.

No performance benchmark, video export, or end-to-end production compatibility has been verified locally.

## Local validation — 2026-12-07

The first Short now uses the actual upstream slicer at commit 9cdad390731c235c1fab6f743f5e1c0d6647e23d. Original chair/server view sheets were carved into 56-layer strips, inspected in upstream seam previews, and integrated into a deterministic canvas renderer. The chair lower geometry was repaired after carving. HyperFrames exported a 47.87-second vertical MP4 with narration, music, effects, captions and branding. See ../videos/jensen-huang-comeback/README.md. Earlier notes about untested runtime describe the initial documentation assessment, not the current state.
