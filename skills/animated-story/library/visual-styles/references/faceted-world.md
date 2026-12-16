# Faceted World

Build a place the viewer can understand in a glance. A tall landmark anchors a small patch of terrain. A traveler just outside it gives the place scale. Light breaks into planes across the ground, and a few tiny movements make the place feel inhabited.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#51E3CB` |
| Field | `#90BA58` |
| Ink and line | `#172D40` |
| Accent for the landmark | `#F4432B` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Follow the boat past a foreground headland to enter another bay.

For copy use medium sans above open water. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Assemble the shore and cliffs from flat triangular paths with a consistent lit side. Separate the
headland, island and foreground waves in depth. Track a small boat across them with a second vertical bob
and pivot a translucent beam at the lighthouse. Check the boat clears the rocks at the lowest point.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `swell` in the module, read it from `params` and set
`content.parameters.swell` to `1` on that layer for the example. Compute each pose from time `t`.

### When to use it

Use for geography, environmental stories, routes, infrastructure or a small world around a character. The sample is a coastal light station. A mountain observatory with a passing cable car or a wind farm beside a train line would use the same composition.

### Palette and light

- **Vermilion #F4432B** marks the landmark. Echo it once or twice at a fraction of the area.
- Pair warm limestone #FFF4CD with iron #172D40 for built objects. Reserve these extremes for details the eye needs to find.
- Move from turquoise #51E3CB to deep blue #087BA2 with distance from the island. On land, make the same change from meadow to forest. Use sage #90BA58, pine #126058 and slate #504E64 as connecting tones.
- Use a high, warm key from the upper left, cool fill from the hemisphere and directional shadows. Let darker facets describe form without outlines.

### Build and stage

1. Frame an orthographic view slightly from above. Place the landmark near 40% of the frame width. Keep the right third available for travel.
2. Divide large surfaces into irregular triangles. Give each face one colour and its own normal. Keep the variation small enough that a moving silhouette stays clear.
3. Make a band of medium forms around the base, then add details that suggest use. Here the light station has a keeper’s cottage, stone steps, a fence and navigation buoys.
4. Let the foreground break the waterline. Group foam around the rocks and keep the distant headland quieter than the island.

### Motion and type

Use a shallow camera arc over one cycle. Give the traveler a slower drift and a quicker response to the surface. The boat rises twice per cycle, while the lantern sweeps once and each bird flaps four times. Offset neighboring birds and keep their silhouettes apart. A transition can follow the traveler into a new location.

For labels, use a medium humanist sans in cream on deep teal. Keep labels in the 2D overlay and away from the beam.

### Suggested control

Set `content.parameters.swell` on the scene reference. The default is 1. At 0 the hull stops rising but still rolls. Stay within 0–1.25 to keep it in the water. Replace the island and traveler groups together when changing subjects.

### Frame checklist

- At tile size the landmark reads before the rocks, trees or birds.
- The traveler has a visible strip of water between it and the terrain.
- At both camera extremes the light remains in frame and the shoreline has depth.
- The last frame leads naturally back to the first. All motion is continuous at 24 fps.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 0.6, 1.35, 2.1, 2.7, 2.96 s for the 3 s example. Check the seam and silhouettes at tile size.

**Proven on** the 3 s Faceted World preview at 960 × 540. **Not proven** for a ground-level tracking shot.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
