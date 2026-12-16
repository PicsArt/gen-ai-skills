# Flavor Drop

Use a large ingredient to move from one product variant to the next. An illustrated citrus can turns among leaves and slices. A passing slice reveals each new label.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#FFF0CE` |
| Field | `#FF912C` |
| Ink and line | `#183E34` |
| Accent for the brand lettering | `#FFFDFC` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Wait until the slice covers the brand to switch the print.

For copy use heavy sans on the label. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Build the can from a shaded body, elliptical rims, a masked label and a thin highlight. Slide and narrow
the artwork inside the body to suggest rotation. Key a large fruit slice across the front. Swap the label
and color only under full coverage, then let each flavor hold. Check the brand is readable on each reveal.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `toss` in the module, read it from `params` and set
`content.parameters.toss` to `1` on that layer for the example. Compute each pose from time `t`.

### What to make

A three-flavor beverage launch, a seasonal packaging reveal or a menu carousel. Use the same container silhouette for all three editions so the viewer can compare the differences.

### Art direction

Give each edition its own two-tone palette and an ingredient with a distinctive silhouette. Draw the identity and a large fruit emblem on a pixel surface. Wrap the print around a real cylinder with rolled metal edges, a recessed lid, a pull tab and fine raised droplets. Repeat the fruit as dimensional slices against a bright paper backdrop with a few cream sparkles.

### Build the shot

1. Lay out the front mark near the middle of an 1800 × 1400 label. Keep the brand within the central 36 percent. Run abstract marks to both edges, out of the reading area.
2. Place the cylinder seam at the back. Build the shoulder with a turned profile, add thin chrome reflections and distribute droplets away from the lettering.
3. Paint radial segments, pith and tiny pulp strokes onto a separate square texture. Use this texture on the two faces of a short cylinder. Bend small leaf grids at the midrib.
4. Use the same palette index for the print, rind, pulp and backdrop. Let the outgoing slice cover every corner at the edition boundary.

### Timing and controls

Give each variant three seconds. Turn the label just far enough to catch a reflection, then pass a rotating slice close to the lens. Swap the artwork, background and ingredients under full cover. Return from the last edition to the first using the same move.

Keep **Brand · Flavor 1 · Flavor 2 · Flavor 3** editable. **Fruit travel** controls `toss`. Use 0 to 1.4 on the scene reference. The preview uses 1.

The control changes the distance the slices and leaves move. Editing the names keeps the orange, green and pink fruit art. For a different product, replace the artwork in `label`, `slice` and `backdrop` as a set.

### Frame checks

Check the brand at both ends of the turn. Every variant needs a readable hold. Keep the foreground slice completely opaque at the swap and avoid health or ingredient claims beyond the brief.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.8, 4.05, 6.3, 8.1, 8.96 s for the 9 s example. Check the seam and silhouettes at tile size.

**Proven on** the 9 s Flavor Drop preview at 960 × 540. **Not proven** for a different container shape.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
