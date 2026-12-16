# Pencil Sketch

Show a design taking shape on a spiral-bound page. The example brings a city bicycle into focus with graphite tyres, a red frame, turning pedals and a basket of flowers.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F3EBD8` |
| Field | `#A19B92` |
| Ink and line | `#4F4A48` |
| Accent for the frame tubing | `#D63232` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Hold graphite contours for two frames. |

Use a seeded two-frame boil on hand contours only. Stop on the final pose. Keep label strokes constant on screen as the camera moves. Erase back to construction marks before starting the next study.

For copy use hand lettering on the sheet. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw faint construction circles and center lines, then reveal doubled graphite strokes over them using
short moving masks. Add groups of hatching and bring in the red frame last. Rotate spokes and rims
together about the two hubs. Check the axle marks stay registered as the spokes turn.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `pressure` in the module, read it from `params` and set
`content.parameters.pressure` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A wind-up clock with labelled hands and gears.
- A study of a mechanical pencil advancing its lead.
- A botanical page showing a flower opening.

### Build the shot

1. Draw light construction circles, long guide strokes, binding loops and a streaky contact shadow on warm paper. Use a fixed grain pattern.
2. Build the mechanism in depth. Give the main contour more pressure than internal detail. Use a light diagonal stroke in the half-tones, then overlap it with a second angle in the shadows.
3. Keep a faint version of the subject visible. Move a slightly uneven boundary through model space to bring in darker marks. Use the red pencil for one assembly and its callouts.
4. Project the endpoints of the note leaders from local coordinates and keep the words fixed on the sheet. Let the notes return as the relevant parts darken.

### Timing and framing

In eight seconds, the finished study passes back through a pale underdrawing. Dark strokes return across the wheels and frame. Two turns of the crank correspond to six wheel turns in the sample. The shallow camera arc reveals the basket, spokes and separate chain lines.

### Controls and checks

Set `content.parameters.pressure` from 0.3 to 1.43. A lower value suggests harder lead. A high value gives the study a softer, darker stroke. The preview uses 1.

Check for flicker in the spokes and make sure the leaders meet the correct parts at both ends of the arc. Keep the red accent legible on the paper without losing its hatch pattern.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.6, 3.6, 5.6, 7.2, 7.96 s for the 8 s example. Check the seam and silhouettes at tile size.

**Proven on** the 8 s Pencil Sketch preview at 960 × 540. **Not proven** for fine type on a moving sheet.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
