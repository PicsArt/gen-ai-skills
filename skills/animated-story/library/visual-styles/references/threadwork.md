# Threadwork

Use it for wedding stationery, a team crest or a nature illustration. The flowers establish the frame and the moth provides the motion. Preserve the uneven ridges and shadows that distinguish thread from a flat printed pattern.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#11244B` |
| Field | `#338F86` |
| Ink and line | `#FFE4C9` |
| Accent for the needle path | `#F3BC48` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Scale strokes with the object. Pick out stitches in reverse before sewing a new motif.

For copy use embroidered serif initials. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Use rows of short parallel strokes over a dark weave, with an offset shadow and highlight for each strand.
Pivot the stitched wings at the thorax and narrow their silhouettes as they lift. Key the needle along the
border holes. Reveal each stitch at its arrival. Check the new thread meets the eye.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `flutter` in the module, read it from `params` and set
`content.parameters.flutter` to `1` on that layer for the example. Compute each pose from time `t`. Use a typed pixel buffer as a texture for the drawn artwork.

### Palette and motion

Work on a pixel surface. Design a central motif with one moving joint and a surrounding wreath. Weave the ground from offset short strokes of midnight blue. Fill each patch with rows of short, closely spaced directional stitches. Give each strand a dark underside, a solid colour and a narrow high glint. Reserve bright turquoise for the motif. Use muted reds, cream and olive for the border.

Start with the design already legible. Let a silver needle lead a line of gold stitches along a generous curve. Keep the thread attached to the eye and lift the main feature in a slower, separate rhythm. Let its shadow widen as it rises. Work the line back out for a seamless loop.

### Build the shot

1. Cache the weave, the two wing shapes, the trunk and the wreath separately. A seeded pattern keeps the cloth steady. Keep the grain broad enough to survive downsampling.
2. Use satin stitches across a shape and a second thread for the vein. Split a leaf at the midrib and reverse the slant on its far side. Add the dark underside first, then the coloured body, twist marks and fine highlights.
3. For the sample, reflect the two wing panels across the centre. Rotate at the root and shorten the visible span as the wings rise. Cast the deepest shadow during the narrowest pose. Keep the body over the joins.
4. Use one ordered list of needle holes. Interpolate the needle between the last completed stitch and the next hole. Advance around the oval for 7.6 seconds and return for 2.4 seconds. The loop opens partway through the forward pass.

### Controls and frame checks

Set `flutter` from 0 to 1.18 for wing travel. Zero leaves the embroidery work active. Check that the thread meets the needle, the wing roots stay behind the body and the weave looks stable when small. For initials, sew the outline into the cloth and keep the counters open. The preview uses 1.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Threadwork preview at 960 × 540. **Not proven** for a narrow cursive monogram.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
