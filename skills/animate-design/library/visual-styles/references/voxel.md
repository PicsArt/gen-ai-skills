# Voxel

Build a miniature world from small blocks. In the preview, rain falls over a garden, sunflowers grow from a raised bed and a bee investigates the blooms.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#9EDFFF` |
| Field | `#469B58` |
| Ink and line | `#294345` |
| Accent for the fresh bloom | `#FFC234` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Snap new blocks to the grid. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Build or remove a full row of cubes to open the next view.

For copy use square capitals on a block face. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw each block with a diamond top and two differently shaded side faces. Place blocks on a common
isometric grid in back-to-front order. Grow the garden in whole layers from soil to stem to bloom and move
a striped block bee across it. Check that each new block has a visible supporting face.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `growth` in the module, read it from `params` and set
`content.parameters.growth` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A city block assembling around a new train station.
- An island changing with the seasons.
- A garden showing the stages from seedling to flower.

### Build the shot

1. Fix the cell size first. Block out the largest masses and use negative space to keep their silhouettes distinct from the normal viewing angle.
2. Cut away the front of the base to show soil or structure. Place a simple nameplate there. The sample spells GROW in cream cubes.
3. Instance one bevelled cell with very small colour differences and narrow gaps. Separate the static ground, scheduled growth and moving visitors so the base can stay still.
4. Assign an arrival time to each plant cell. Offset the neighbours slightly. Bring the stem up before the leaves, then fill the centre and petals. Animate the bee and wings as independent clusters.

### Timing and framing

The nine-second orbit starts with flowers in full bloom. The old plants clear, rain falls and a new generation grows. Use the last seconds to let the bee reach the open flowers. Keep the front of the bed visible and the horizon clear.

### Controls and checks

Set `content.parameters.growth` between 0.01 and 1 to limit which growth stages can appear. Values near 0.35 keep the later details from opening. The preview uses 1.

Review at thumbnail size. A petal should still look like a group of blocks. Keep the visitor away from the lettering and use a fixed seed so the blocks retain their colour.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.8, 4.05, 6.3, 8.1, 8.96 s for the 9 s example. Check the seam and silhouettes at tile size.

**Proven on** the 9 s Voxel preview at 960 × 540. **Not proven** for a moving multi-jointed figure.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
