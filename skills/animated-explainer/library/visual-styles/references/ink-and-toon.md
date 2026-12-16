# Ink and Toon

Treat a small action as a comic performance. A turquoise pot tips over a red cup, a few drops jump from the surface and the cup blinks through curls of steam.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#FFDF9A` |
| Field | `#16B6AF` |
| Ink and line | `#242044` |
| Accent for the impact mark | `#FF473D` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Hold reaction drawings for two frames. |

Use a seeded two-frame boil on hand contours only. Stop on the final pose. Keep label strokes constant on screen as the camera moves. Cut on a splash after contact. Keep the impact drawing brief.

For copy use bold comic capitals above the splash. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Use flat shapes with a dark outer stroke and clipped dots on the shadow side. Pivot the kettle at its
handle and key the stream from the moving lip to the cup. Swap short splash drawings on impact and change
the cup’s expression a beat later. Check the final droplet lands before the grin.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `splash` in the module, read it from `params` and set
`content.parameters.splash` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A toaster catching a flying slice.
- A surprised plant drinking from a watering can.
- A mascot blowing bubbles from a wand.

### Build the shot

1. Choose complementary colours for the two leads. Leave a pale panel margin and aim a quiet sunburst toward their contact point. Use a block of checks to ground the props.
2. Use surface normals to split each object into two main bands. Print dots across the terminator and diagonal strokes into deep shadows. Add a narrow shine on rounded surfaces.
3. Expand the back faces along their normals to make an ink outline. Vary the thickness by a fraction of a pixel on held poses. Keep the expression and handle openings clear.
4. Pivot the pot around the spout. Connect the stream to the liquid level. Delay the little returning drops and vary their directions. Keep the steam and stars outside the silhouette.

### Timing and framing

Two four-second pours form an eight-second loop. Stepped poses give the pot a snappy change of direction. Let the camera slide smoothly while the stream narrows and the cup reacts.

### Controls and checks

Set `content.parameters.splash` from 0 to 1.5. Zero removes the jumping droplets while keeping the pour. The preview uses 1.

Look at the first and last frames of each pour. The stream should touch the lip during the pour and finish at the surface after release. Keep the kettle handle and steam inside the printed frame.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.6, 3.6, 5.6, 7.2, 7.96 s for the 8 s example. Check the seam and silhouettes at tile size.

**Proven on** the 8 s Ink and Toon preview at 960 × 540. **Not proven** for a speaking character in close-up.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
