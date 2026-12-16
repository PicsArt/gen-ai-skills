# Product Teardown

Open a familiar object along its assembly axis, pause to identify the pieces, then seat every part again. The sample takes apart the lens of a compact camera. The small aperture changes while the pieces are separated.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F3E5D4` |
| Field | `#384451` |
| Ink and line | `#172638` |
| Accent for the outer shell | `#FF7124` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Move back along the same axis to close the assembly. Keep every component visible until occluded.

For copy use neutral sans aligned with leaders. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Build a camera from a shell, rings and glass drawn as shaded shapes. Register every part on one oblique
lens axis. Key a different travel distance along that line for each part, keeping the front ring nearest
the viewer. Draw leaders and labels at full separation and retract them before reversing the keys. Check
that each ring seats inside the next.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `spread` in the module, read it from `params` and set
`content.parameters.spread` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- An earbud breakdown with a shell, driver, mesh and soft tip.
- A skincare bottle opening into its cap, pump, stem and reservoir.
- A lesson on a bicycle hub with bearings, axle and outer shell.

### Build the shot

1. Choose the smallest assembly that answers the question. Draw two poses, assembled and spaced apart. Keep a common axis and give each moving group a pivot at its centre.
2. Make the housing identifiable from a distance. The sample uses burnt orange leather, a pale metal top, a dark grip and a shutter button. Adapt the silhouette to the subject.
3. Give polished metal broad pale reflections and narrow dark bands. Use shallow ridges on the focus ring, holes through collars and curved blue glass with a moving highlight. Use a warm accent on the part that explains the function.
4. Keep a pale blue-grey studio backdrop with soft shadows below the floating parts. Rotate the object into a three-quarter view as it separates. Keep gaps wide enough to follow the assembly order.
5. Use short bold labels in a dark sans. Project part anchors into the picture on each frame, then connect each to an uncluttered screen position. Fade the callouts before the parts overlap.

### Timing and framing

Begin on the open pose for the picker. Pull the rings inward, linger on the assembled camera and reverse into the labeled view. For a longer explanation, begin assembled, draw out one group at a time and demonstrate a function before returning home. For example, the iris can change its opening while the optical axis stays fixed.

### Controls and checks

Set `content.parameters.spread` from 0 to 1. The sample uses 1. The labels are tied to the fully separated pose and disappear at smaller settings. This illustration simplifies the optics. It is suitable for explaining relationships, and actual part order should be verified against the product for a factual tutorial.

At the widest pose, check margins, label anchors and the gaps between adjacent rings. At the closed pose, look for floating pieces. Keep all callout placement proportional when changing the reference canvas from 960 × 540.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.2, 2.7, 4.2, 5.4, 5.96 s for the 6 s example. Check the seam and silhouettes at tile size.

**Proven on** the 6 s Product Teardown preview at 960 × 540. **Not proven** for a verified internal layout for a real product.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
