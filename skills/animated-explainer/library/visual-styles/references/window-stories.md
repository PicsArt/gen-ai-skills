# Window Stories

Use a visible gap between two lives. A rabbit launches a folded plane from a warmly lit room. A cat catches it, shows a heart and sends the same plane back. Adapt this to an invitation, a long-distance friendship or a wordless apology.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#192344` |
| Field | `#C56A43` |
| Ink and line | `#FFEAC1` |
| Accent for the reply heart | `#FF5067` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Follow the shared prop across the gap in a single shot.

For copy use rounded sans tucked under a sill. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Layer two illustrated rooms behind the sills. Give each animal separate eye, ear and paw shapes. Key a
single paper plane along a curved path between paw positions. Delay the receiver’s dip until the catch,
then reveal the heart. Reverse the plane at the paw and send it back. Check both grips on the contact
frames.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `arc` in the module, read it from `params` and set
`content.parameters.arc` to `1` on that layer for the example. Compute each pose from time `t`. Use a typed pixel buffer as a texture for the drawn artwork.

### Build the shot

1. Frame two openings of equal visual weight. Give each a deep sill, a recessed amber room, book spines, a curtain and a foreground plant. Keep the street between them dark. Use separate depth planes for the distant roofs, walls, characters and prop.
2. Draw each animal as a set of poses on a transparent RGBA surface. Build the torso first, then the head, lid and pupil patches, and a separate arm for the exchange. Keep the near paw anchored under the prop. Use the free paw for a wave. Tilt ears and brows before moving the torso.
3. Use a single folded 3D plane. Fly from the first grip around 2.3 s to the opposite grip at 5.3 s. Let the receiver dip under its weight. Show the heart only after the catch. Turn the plane before the return at 8.1 s. Meet the first paw at 10.8 s.
4. Lead with the eyes. Leave time to understand the response before moving the prop again. Preserve the same screen direction across a longer sequence.

### Acting and checks

Adjust `arc` from 0.65 to 1.24 for flight height. Hold both endpoints fixed. Check the releases, both contacts and the answer at 6.3 s. Keep both faces visible at tile size. Use different objects for a different story and change the hands to match their size.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.3, 4, 5.35, 6.4, 9.5, 10.8, 11.96 s for the 12 s example. Check the seam and silhouettes at tile size.

**Proven on** the 12 s Window Stories preview at 960 × 540. **Not proven** for an exchange between three windows.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
