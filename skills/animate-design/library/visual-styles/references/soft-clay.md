# Soft Clay

Show the material itself changing shape. For acting and dialogue in sculpted sets see [3D claymation](clay-3d.md). Here the pressing itself tells the story. A yellow ball squashes into a smiling face. Nine coral pellets hop in and flatten into petals with thumb dents.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F5E5CE` |
| Field | `#FE7866` |
| Ink and line | `#42281F` |
| Accent for the centre lump | `#FFC128` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Hold each sculpt for two frames. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Pinch or press the next form out of the last. Keep a trace of the pressure.

For copy use chunky lowercase clay ropes. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw each pellet in four irregular poses, from ball through wide squash to a deeply indented press and a
settled petal. Swap drawings on two-frame boundaries, broadening the contact shadow and keeping a dark
thumb crease in the last pose. Stagger arrivals around the face. Check each petal retains its dent after
rebound.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `press` in the module, read it from `params` and set
`content.parameters.press` to `1` on that layer for the example. Compute each pose from time `t`.

### What to make

Turn pellets into a flower, press a short name from ropes of clay or demonstrate an idea by combining smaller parts. Give the material a visible before and after in each beat.

### Art direction

Work on a small matte tabletop under warm side light. Give every lump an uneven silhouette, asymmetric thumb dents, curved fingerprint ridges, tiny pits, a second streak of pigment and dark contact shadows. Keep the composition close enough to see impressions. Choose two or three saturated clays against a quiet pastel surface.

### Build the shot

1. Build every piece from a dense mesh with a seeded surface. Offset the vertices before applying the dents, then compute fresh normals. Paint fingerprint whorls and score marks in local coordinates so they travel with the clay.
2. Keep a copy of the starting vertices. At each pose derive positions from that copy. Broaden the footprint as height decreases, then depress the middle of the petal and push material outward at its edges.
3. Make the face dip, widen and blink on the heaviest press. Stagger the pellets around the centre. Each becomes a flattened petal that keeps a crease after the rebound.
4. Let the camera move in on the central lump and then pull back to show the assembled design. Keep the clay scraps and unused rolls quiet around the edges.

### Timing and controls

Start with the finished figure. Unmake it, follow one lump as it lands, flatten it past the final shape and let it rebound slightly. Leave a permanent dent. Repeat the action in an offset sequence and let adjacent pieces give a little on impact. Hold sculpted poses for two frames at 24 fps with no motion blur. Keep the camera moving smoothly.

**Clay pressure** controls `press`. Use 0 to 1.22 on the scene reference. The preview uses 1.

Pressure controls the overshoot and thumb impression. At zero the basic petal transformation still happens. Keep twelve distinct poses per second. Sculpt each impression deliberately.

### Frame checks

Check a round pellet, the landing, the deepest compression and the settled petal. The centre should remain attached to the flower, the folds should cast small shadows and the final petal should retain the imprint. Avoid polished highlights and perfectly smooth shapes.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 3, 4, 4.5, 5, 6.25, 8, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Soft Clay preview at 960 × 540. **Not proven** for fine lettering after repeated presses.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
