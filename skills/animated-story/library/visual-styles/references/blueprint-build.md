# Blueprint Build

An engineering drawing lifts off the sheet and demonstrates what the object does. In the example, an enamel desk lamp pivots on a bolted arm. The drawing, wireframe and finished lamp share the same geometry.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#123D79` |
| Field | `#2662A0` |
| Ink and line | `#E1F5FF` |
| Accent for the working joint | `#FFAC2E` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Use the same outline for the plan and the rising solid. Keep the hinge fixed.

For copy use technical capitals aligned to the grid. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Trace the base, arm and shade as separate outline groups over a grid. Put matching colored shapes under
the outlines and reveal them with a traveling mask. Leave dashed plans behind as the arm pivots up from
its base. Swing the shade about the moving elbow and update its leader endpoint. Check the base and arm
share a joint throughout.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `swing` in the module, read it from `params` and set
`content.parameters.swing` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A folding stool that locks open.
- A hinged bridge lifting for a boat.
- A lens barrel extending to focus.

### Build the shot

1. Set a thin white grid on deep blue paper. Add a heavier line every fifth square and soften a few folds with narrow changes of value.
2. Reserve a quiet corner for the part name. Use an inset for a joint and another for a plan view. Avoid fabricated dimensions.
3. Model each moving part around its real pivot. Give the base a footprint, the link a spring and the hinge a cap. Use a strong accent on the functional end.
4. Extract edges from the solids. Add longitudinal strokes to cylindrical parts so they read from the side. Retain dashed lines behind the form. Project leaders from local points after moving the camera.
5. Animate depth and rotation together. Pass a clipping plane from the foot to the head. Keep the unfilled edges legible above the material boundary.

### Timing and framing

The nine-second loop opens on a finished lamp. The shade swings and the assembly settles into its plan. From about four seconds, the drafting lines build from the base up. The drawing rises, then enamel, steel and the bulb appear in sequence.

### Controls and checks

Set `content.parameters.swing` between 0 and 1 to change the shade travel. Zero keeps the drawing and material reveal active. The preview uses 1.

Scrub through the joint at both extremes. Make sure no leader crosses its own text and the plan is still readable when the cut passes the shade.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.8, 4.05, 6.3, 8.1, 8.96 s for the 9 s example. Check the seam and silhouettes at tile size.

**Proven on** the 9 s Blueprint Build preview at 960 × 540. **Not proven** for a linkage with many independent axes.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
