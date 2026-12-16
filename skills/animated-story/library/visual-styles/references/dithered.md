# Dithered

Make a small working instrument in a two-colour desktop window. A satellite passes a ringed planet, tilts its panels and transmits signals across a star field.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F4E9C8` |
| Field | `#17243F` |
| Ink and line | `#17243F` |
| Accent | Reverse the two colours on the signal arcs |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Snap samples to whole pixels. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Close the window or wipe by pixel rows. Keep the two ink values fixed.

For copy use bitmap capitals on the pixel grid. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw the satellite from two ink values and fill shadow shapes with repeating dot and checker patterns of
different densities. Attach the patterns to their panels. Key the silhouette in whole pixel steps and swap
banked poses while signal rings expand behind it. Keep the window fixed. Check that there is no gray
gradient in the artwork.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `bank` in the module, read it from `params` and set
`content.parameters.bank` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A submarine sweeping a sonar display.
- A weather station tracking a storm.
- A desktop timer with moving clockwork.

### Build the shot

1. Choose a strong silhouette with a few broad highlights. The sample separates the dark solar cells from the bright supports and models the dish as a curved surface with three struts.
2. Light the geometry before converting it to pixels. Render to a 480 × 270 target for the 960 × 540 preview and use nearest-neighbour sampling.
3. Apply an 8 × 8 Bayer threshold pattern to the light levels. Translate the pattern in whole pixels with the subject. Compare neighbouring samples to catch bright edges. Choose one navy ink and one cream paper value.
4. Draw a striped title bar and one status strip. Threshold those graphics too. Leave open space between the dish and its target for the expanding arcs.

### Timing and framing

One simulated pass takes eight seconds. The satellite banks, its wings turn and its dish sends a repeated pulse. The meter and angle follow the same phase. These are illustrative values. Supply real readings if a factual measurement is needed.

### Controls and checks

Set `content.parameters.bank` from 0 to 1.1 to control the side-to-side roll. The dish and panels still move at zero. The preview uses 1.

Inspect the pixel grid at native size and again in the picker. The source shader outputs two colours. Video compression and scaling may soften them. Keep the thinnest functional details at least one cell wide.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.6, 3.6, 5.6, 7.2, 7.96 s for the 8 s example. Check the seam and silhouettes at tile size.

**Proven on** the 8 s Dithered preview at 960 × 540. **Not proven** for a small portrait reduced to the same grid.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
