# Living Layers

Connect a visible event above ground to a process hidden beneath it. A miniature landscape receives rain. Moving blue paths lead into a cutaway of soil and saturated ground.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#DDECEF` |
| Field | `#975836` |
| Ink and line | `#2C302B` |
| Accent for the active water path | `#168CFF` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Follow the front of the flow into the next level. Avoid unrelated cutaways.

For copy use humanist sans beside the cut face. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Stack the surface and soil bands, with roots crossing the upper edge. Move short rain strokes down to the
surface. Reveal blue paths from the impact points through progressively deeper masks and advance a dot
down each path. Fill the lower band last. Check that each label appears beside the active depth.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `rain` in the module, read it from `params` and set
`content.parameters.rain` to `1` on that layer for the example. Compute each pose from time `t`.

### What to make

A groundwater lesson, garden irrigation explainer or a diagram of layers in a building. Supply the three key concepts and the path that connects them.

### Art direction

Build a small three-dimensional landscape on a cutaway block. Draw the face on a pixel surface with distinct materials, fine roots and irregular pebbles. Use bright blue for moving water and a warm marker for the current step. Reserve the right third for three short screen-space labels. Attach their leaders to projected points on the model.

### Build the shot

1. Make the top a small physical landscape with a simple landmark, trees and an uneven meadow. Keep the dense details out of the leader area.
2. Paint the earth face separately. Place roots near the upper boundary, then show grains and rock fragments. Carry the blue tint between the particles in the saturated band.
3. Place moving paths on a second transparent surface just above the cut face. Keep the paths registered with the block as it turns.
4. Project the three anchors after updating the camera. Draw the words in a separate overlay so type stays upright. Highlight only the active step.

### Timing and controls

Move a cloud over the planting. Show some rain entering the surface, trace its downward path and pick out the saturated material at depth. Advance the emphasis in the labels with the action. Orbit slowly without losing sight of the open face. Let the traces fade before the loop repeats.

Keep **Step 1 · Step 2 · Step 3** editable. **Rain intensity** controls `rain`. Use 0.12 to 1.27 on the scene reference. The preview uses 1.

The control adjusts the rain streaks. Editing the labels leaves the sample terrain and paths in place. This example illustrates one possible route through soil to groundwater, with time and scale compressed. See [USGS on groundwater storage](https://www.usgs.gov/water-science-school/science/groundwater-storage-and-water-cycle).

### Frame checks

Check that all three labels fit, the active point matches the process and the surface stays legible. Avoid representing an aquifer as a hollow underground lake. Use an appropriate source before adding any measured depths or rates.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Living Layers preview at 960 × 540. **Not proven** for quantitative flow or real time scales.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
