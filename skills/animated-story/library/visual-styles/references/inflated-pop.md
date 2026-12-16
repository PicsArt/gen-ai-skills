# Inflated Pop

Turn a simple silhouette into joined chambers of glossy vinyl. Each one catches the same rectangular studio lights. The shape bends in a traveling wave, then springs back. The main read is a soft, buoyant object with a clear attitude.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#D3C2FF` |
| Field | `#FF408D` |
| Ink and line | `#321832` |
| Accent for the centre chamber | `#FFCA15` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Pass a bulge from chamber to chamber. Never melt the seams away.

For copy use round bold letters in the clear margin. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Group each chamber with a welded seam, side shading and a curved white glint. Key a small stretch followed
by a wider squash at each root, delaying neighboring chambers in sequence. Keep their joins covered by the
center disk. Check the glints follow the bending forms and the seams stay closed.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `puff` in the module, read it from `params` and set
`content.parameters.puff` to `1` on that layer for the example. Compute each pose from time `t`.

### When to use it

Use for playful launches, reactions, celebrations, music stings and friendly icons. In the sample a flower looks around and blinks. A word, fruit, mascot or cluster of notification symbols can take its place. Leave faces off objects unless expression matters.

### Palette and light

- **Hot pink #FF408D** carries the largest silhouette. Sun yellow #FFCA15 marks its centre.
- Mint #25E6AD, tangerine #FF6729 and violet #8552FF belong to secondary shapes. Keep the darkest plum #321832 for expression or type.
- Use a periwinkle-to-blush sweep behind the subject. Keep the pale area behind darker edges.
- Place a broad white rectangular reflection high on the left and a narrow rim opposite. Darken the roots of overlapping chambers. Add a fine welded seam near the side of each inflated form.

### Build and stage

1. Start with a silhouette that reads in one colour. Break it at the natural joints. For a word, each stroke can be a separate chamber.
2. Pinch the attached end of each chamber and round its free end. Nest the roots under a cap so the joints stay closed through the largest bend.
3. Fill about three quarters of the frame height with the main object. Crop two related forms at opposite corners. Reserve clear pockets for a few coils, beads and glints.
4. Reuse the vinyl shader across the set. Deform the geometry beneath the highlights so the room appears stationary.

### Motion and type

Send one inflation wave around the silhouette in three seconds. Stretch by a factor of s along the chamber and scale both transverse axes by 1/√s. Give the whole object a smaller yaw and a delayed nod. If it has eyes, compress them briefly once per loop. Roll the surrounding coils in depth at different phases.

For text use a rounded heavy sans with open counters. Keep flat words clear of the moving silhouette. A large chamber crossing the lens can carry a cut.

### Suggested control

Set `content.parameters.puff` on the scene reference. Use 0 for a rigid flower, 1 for the sample or up to 1.3 for stronger flex. The face, camera and floating accents keep their own motion. Reuse the material and replace the petal pivots with the joints of the new object.

### Frame checklist

- The object reads at 240 pixels wide, with no loose joints or exposed holes.
- Bright reflections travel across the skin. The main colour stays saturated.
- At full stretch the centre still covers the roots and the eyes stay on the face.
- Glints and coils frame the expression. They never pass over the eyes.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 0.6, 1.35, 2.1, 2.7, 2.96 s for the 3 s example. Check the seam and silhouettes at tile size.

**Proven on** the 3 s Inflated Pop preview at 960 × 540. **Not proven** for a long word inflating in sequence.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
