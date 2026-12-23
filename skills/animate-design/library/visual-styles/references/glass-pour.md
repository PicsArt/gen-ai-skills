# Glass Pour

Use a clear vessel as the diagram. Show how much goes in, where it settles and what changes next. The sample turns a berry base into a sparkling citrus drink.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#FEE7C9` |
| Field | `#FFAD18` |
| Ink and line | `#552235` |
| Accent for the syrup layer | `#D91345` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Let the meniscus settle before changing vessels. Keep the liquid inside the rim.

For copy use narrow numerals beside the graduations. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw the front rim and graduations over a glass-shaped mask. Keep syrup at the bottom and raise the top
liquid band and its elliptical surface together. Shorten the falling stream as the surface rises. Trigger
expanding ripple rings and bubbles at impact. Check the stream ends on the liquid throughout the pour.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `fill` in the module, read it from `params` and set
`content.parameters.fill` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A recipe card where espresso pours over milk and a darker band forms at the top.
- A classroom demonstration where oil settles above coloured water.
- A comparison of two drink recipes using matching glasses and different fill levels.

### Build the shot

1. Turn a thin outline around the vertical axis to make the glass. Model the lip and heavy foot separately. Use bright vertical reflections, a fine dark edge and a transparent centre.
2. Frame it against a luminous teal wall with a darker counter. Keep the camera high enough to see an ellipse of liquid. Put the two quieter ingredient bottles behind it, then identify the flavour with sliced fruit and a garnish.
3. Use raspberry #D91345 below amber #FFAD18. Darken the body through the centre, brighten the edges and add a narrow highlight where the surface meets the glass. Keep the garnish green and typography ivory.
4. For a straight glass, convert the amount directly to height. For a tapered one, account for the changing cross-section. Keep ticks anchored to the glass. Use calibrated labels only when the vessel and amounts are known.
5. Make the stream meet the moving surface every frame. Pulse rings from that point, send tiny drops up and let bubbles travel through the liquid. Add a pool of light tinted by the drink and a contact shadow under the fruit.

### Timing and framing

The tile opens during the pour. The stream narrows, the drink settles and the counter slides to a fresh glass. The next pour crosses the loop boundary. For a full recipe, hold the finished glass and put the next ingredient or amount in a quiet upper corner. Use a compact sans with tabular numerals. One action per caption.

### Controls and checks

Set `content.parameters.fill` from 0.4 to 1. The default 1 gives the full sample pour. This scales the upper liquid only. The reflections, highlights and splash are stylized, and the sample marks are illustrative.

Check that the levels only rise while pouring, that the stream terminates on the surface, that the berry base remains visible and that the clear rim survives at tile size. For a liquid that mixes completely, dissolve the boundary at the end.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.0, 2.25, 3.5, 4.5, 4.96 s for the 5 s example. Check the seam and silhouettes at tile size.

**Proven on** the 5 s Glass Pour preview at 960 × 540. **Not proven** for physical mixing or exact dosage.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
