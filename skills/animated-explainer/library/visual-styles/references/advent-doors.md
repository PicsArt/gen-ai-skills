# Advent Doors

Design a countdown where viewers can see which surprises are still hidden. Use three events, gifts or clues. A gingerbread figure, a parcel and a bearded holiday visitor illustrate one Christmas sequence. Other uses include product drops and daily challenges.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#144239` |
| Field | `#9D243E` |
| Ink and line | `#FFF2CA` |
| Accent for the active latch | `#F4B644` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Scale strokes with the object. Hide the next change behind a closed door. Never replace a gift in the open.

For copy use bold serif numerals on each door. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw a recess and a dated rectangular cover for each compartment. Group the numerals with the cover and
rotate it about its bottom edge using rotationX. Draw its inner face after the edge-on pose. Move the gift
up and forward only once the shelf clears it. Reverse those keys to close. Check the date moves with the
door.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `pop` in the module, read it from `params` and set
`content.parameters.pop` to `1` on that layer for the example. Compute each pose from time `t`.

### Build the shot

1. Construct a shallow cabinet with three real recesses. Inset the artwork on the back walls. Repeat a small painted motif on the front trim so the compartments belong together.
2. Draw one date per door in a wreath of leaves and snowflakes. Use cream on cranberry or dark green, a warm brass latch and one pair of hinges per door. Make the printed face a child of its door.
3. Set the pivot along the bottom edge. Rotate each panel forward to form a shelf. Once clear, bring the surprise towards the viewer with a small rotational overshoot. Stagger the doors by 2.42 s and hold all three open.
4. Reverse the order when closing. Retreat behind each shutter before the hinge crosses its original plane. Leave the camera high enough to see the changing angle.

### Acting and checks

Keep the three dates editable on the moving faces. `pop` controls the overshoot from 0.1 to 1.35. Review the folded panel, the first unobstructed pose, the full set at 9 s and the final closure. Keep the three silhouettes distinct when reduced to thumbnail size.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.5, 4, 6.8, 9, 11.5, 11.96 s for the 12 s example. Check the seam and silhouettes at tile size.

**Proven on** the 12 s Advent Doors preview at 960 × 540. **Not proven** for a second row of working doors.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
