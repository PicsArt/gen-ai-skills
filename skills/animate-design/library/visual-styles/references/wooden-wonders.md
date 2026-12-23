# Wooden Wonders

Choose one cause a child could point to. A carved bird tips forward and strikes a brass bell. The bell trembles and three drawn notes float out. This works for a nursery rhyme, a pull toy, a wooden animal cast, a clock, a shape sorter or an object that demonstrates a simple action.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F4D09C` |
| Field | `#137879` |
| Ink and line | `#522F25` |
| Accent for the striking part | `#E43C30` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Cut on the bell strike. Let the notes clear the axle before resetting.

For copy use round slab on the cart. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw the bird, wing, brass pin and bell as separate shaded shapes. Pin the bird group to the axle and
rotate the beak through wind-up, contact and rebound. Use the contact frame to start a diminishing bell
wobble and release three note shapes from the rim. Parent the grain strokes to the moving wood. Check that
the beak meets the bell exactly once per tap.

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

### Build the toy

1. Draw the side view first. Mark the axle, the resting beak and the bell button. Sweep the beak around the axle to find contact. Leave the support and the wheels attached to the base.
2. Use thick maple parts, cherry rails, dark end grain, painted teal wings, inset cream cheeks, a round brass pin and red lacquer. Let a few edges show bare wood. Run long grain along each part and rings across a cut end. Carry the texture in local space so it rotates with the piece.
3. Group the moving parts at the axle. For a reusable model see `scene-3d-authoring`, `references/model-from-script.md`. A script for `picsart_scene_build_model` uses one operation per line. Check the beak taper and the bottom of each wheel.
4. Light the cart on a plank floor, with block stacks behind it. Place the notes at the bell and let them drift free after impact.

### Acting and checks

Use four 60-frame beats. Hold back for 15 frames, hit on frame 22 of the zero-based beat, lift off by 29, and settle by 44. The axle is at (−1.15, 2.15, 0) in scene units. Turn the rigid assembly from a 10° wind-up to −29.65°. Delay the bell vibration until contact. Tie each wheel angle to travel divided by its radius. Vary `swing` from 0.25 to 1.45 to change anticipation and rebound while preserving the strike.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 0.63, 0.92, 1.5, 4, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Wooden Wonders preview at 960 × 540. **Not proven** for a toy with multiple linked axles.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
