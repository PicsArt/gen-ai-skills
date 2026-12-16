# Screen Face

Make a mascot communicate without speech. An enamel robot spots a butterfly. Its eyes track the flight, cross toward the antenna, turn into hearts on contact and close into happy arcs as a hand waves goodbye. Use it for a welcome, a tiny product story, a mood or a tutorial companion.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#174C64` |
| Field | `#F9E0AF` |
| Ink and line | `#092537` |
| Accent for the heart eyes | `#FF4966` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Cut on a blink after attention changes. Keep the face registered in profile.

For copy use compact sans on a chest badge. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Stack shaded housing shapes, a dark inset and a group of eye drawings on one head pivot. Track the visitor
with two pupil offsets, swap in hearts at the perch and close them into arcs for the wave. Key the antenna
and visitor to the same moving point during the landing. Check the eyes never slide off the panel.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `tilt` in the module, read it from `params` and set
`content.parameters.tilt` to `1` on that layer for the example. Compute each pose from time `t`. Use a typed pixel buffer as a texture for the drawn artwork.

### Build the character

1. Give the housing a strong readable outline. Keep the face panel nearly flat and leave space around it for large eye shapes. Use a dark inset, warm shell, bright trim, two ear discs, an antenna and separate shoulders. Put the pivots at the neck and shoulders.
2. For a reusable shell see `scene-3d-authoring`, `references/model-from-script.md`. Size the boxes before beveling. Check that the screws meet the corners and leave a blank panel for expression.
3. Group head, torso and arm meshes independently. Draw the face in a separate pixel buffer on a panel parented to the head. Bind the butterfly landing to the transformed tip of the antenna. Draw wings around the body pivot. Keep the flight trail behind the visitor.
4. Animate attention first, then surprise and delight. Hit the perch at 4 s, delay the hearts to 4.5 s, lift off at 6 s and wave between 7 and 9 s. Move the butterfly back outside the crop before resetting it.

### Acting and checks

Set `tilt` from 0.12 to 1.5. Attach the badge text to the torso. Check a three-quarter turn for floating eyes, the antenna contact, the hand silhouette and the view from a small tile. The screen drives emotion. Use a new face language for each new character.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2, 4, 5, 7.5, 9.5, 10.96 s for the 11 s example. Check the seam and silhouettes at tile size.

**Proven on** the 11 s Screen Face preview at 960 × 540. **Not proven** for a speaking mouth on a steep head turn.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
