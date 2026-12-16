# Wild Stride

Follow one determined runner through a changing landscape. A fox gallops past pines, lifts over a stump and lands in a spray of dust. Adapt it to an animal adventure, a race, a delivery or a mascot overcoming a setback.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#FFDA9E` |
| Field | `#376861` |
| Ink and line | `#222943` |
| Accent for the runner | `#F26026` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Pass behind a trunk to change terrain. Never cut while the feet are finding the ground.

For copy use heavy italic sans above the path. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Make a side-view cutout with jointed legs, separate tail and scarf. Offset near and far legs by half a
stride. Scroll the path and stump together and move the trees more slowly. Compress the stance, arc the
body over the stump, tuck the paws and release dust on landing. Check a planted paw moves with the path.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `leap` in the module, read it from `params` and set
`content.parameters.leap` to `1` on that layer for the example. Compute each pose from time `t`. Use a typed pixel buffer as a texture for the drawn artwork.

### Build the shot

1. Reserve the centre for a bold profile with a large tail or trailing ribbon. Paint a warm distant sky and break the horizon into several cool shapes. Use real tree geometry at several distances. Keep foreground detail below the eyes.
2. Draw the far legs in a darker colour. Put the tail behind the trunk, then near limbs, scarf and face. Animate bent knees and paw targets separately. Plant the foot during stance and lift it through the return. Let the head lead, then let the tail and scarf follow.
3. Move the ground and stump at the same speed. Drive all recycling from world distance. Track the runner with a perspective camera. Raise the camera by only part of the jump so the silhouette clearly gains height against the horizon.
4. Take off near 4 s. Extend the body and fold the feet at the apex near 5 s. Land just after 6 s and restart the dust only when the feet reach the path.

### Acting and checks

Set `leap` from 0.81 to 1.13. Check the hind feet against the obstacle, both sides of the landing and the fastest background layer. Recalculate the path for a new obstacle. The sample uses 16 cycles over ten seconds and an authored jump.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 3.9, 4.5, 5, 5.8, 6.1, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Wild Stride preview at 960 × 540. **Not proven** for a turn straight towards camera.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
