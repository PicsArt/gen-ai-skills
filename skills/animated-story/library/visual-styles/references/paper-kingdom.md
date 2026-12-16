# Pop-Up Storybook

Turn one illustrated page and let the page itself fold the scenery. A castle, balloon and drawbridge close against the daytime side while a ship, waves and moon unfold on the night side.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F8E6BD` |
| Field | `#36528F` |
| Ink and line | `#392749` |
| Accent for the moving paper tab | `#DA5238` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Scale strokes with the object. Fold scenery under the leaf and carry the new spread on its back. Avoid any scene swap in view.

For copy use book serif printed on a flat margin. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Keep the book and page stacks fixed. Give one page group a pivot on the spine and key rotationY
through a half turn. Attach the front print and reversed back print to that hinge. Switch prints only
when the leaf is edge-on to the shot’s camera. Project its four corners in winding order through the
current camera. The sign of the signed area selects the visible face, with the starting sign for the
front. Find the zero crossing during each turn and key that pose on a frame boundary. Cut between
prints there without a fade. An off-center spine or a moving camera shifts the crossing, so check the
frames on both sides in both directions.

Split the castle and ship cards along their creases. Anchor each outer edge to
its page. At each angle key the two halves to meet at one shared crease, flattening the castle as the ship
opens. Reverse the same keys on the return. Check both glue lines at 45° and 135°.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `fold` in the module, read it from `params` and set
`content.parameters.fold` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A bedtime story that travels from a forest to a lighthouse.
- A travel invitation with a new destination on the reverse of a map.
- A habitat lesson that moves from a meadow to an underwater world.

### Build the shot

1. Keep the cloth cover, page stacks, spine and ribbon visible on a warm desk. Print the first setting on the left page and front of the leaf. Print the second on its back and on the right page.
2. Make one rigid leaf with two printed faces. Place the pivot on the spine. At rest the upper face should line up with its matching spread.
3. Split every layer of artwork into two clipped halves. Give each row its own crease and glue angle. One half stays attached to the fixed page. The other follows the turning leaf. Mirror that attachment for the second spread.
4. Compute the two openings from the leaf angle and its supplement. Build each card plane from the glue direction and shared crease. Reduce card thickness near closure. Keep both sets visible through the turn until the relevant fold is shut.
5. Let the drawbridge tuck in as the sheet lifts. Give the balloon and ship small local movements. Widen the camera during the lift so the outer corner stays visible.

### Timing and framing

At the default setting, the castle is open for about 1.5 seconds. The leaf crosses the spine between 1.5 and 4 seconds. Let the viewer read the night scene until 6.5 seconds, then turn that same sheet back by 9 seconds. The remaining second reconnects the daylight scene to the start of the ten-second loop.

### Controls and checks

Set `content.parameters.fold` between 0 and 1. It changes the time spent turning each leaf from 1.6 to 2.46 seconds. Both spreads always use the same underlying hinge angle. The preview uses 1.

Scrub the turn in both directions at 45, 90 and 135 degrees. Look for slipping bases, scenery that vanishes before the page moves, a split along the centre or a clipped corner. The example uses a geometric V-fold with thin clipped meshes. It is a visual model and does not calculate paper stresses or collisions.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Pop-Up Storybook preview at 960 × 540. **Not proven** for a continuous sequence of three spreads.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
