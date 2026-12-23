# Snow Globe

Choose a place worth remembering. Use this for holiday cards, a family keepsake or a winter travel postcard. The miniature can be a street, a school or a pet’s favourite corner.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#10274C` |
| Field | `#497B8D` |
| Ink and line | `#FFEBC7` |
| Accent for the tree topper | `#FFC750` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Turn past a fir to change places. Keep the rim still.

For copy use serif on the stationary base. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Stack a dark forest, two rows of houses and a snowman behind a fixed circular rim. Mask the village and
flake layers to the inside of the circle. Slide the rows at different speeds and stagger the falling dots.
Keep the glass glints, pedestal and greeting stationary. Check that no snow crosses the lettering.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `flurry` in the module, read it from `params` and set
`content.parameters.flurry` to `1` on that layer for the example. Compute each pose from time `t`.

### Build the shot

1. Keep the pedestal below the globe’s widest section. Use a dark cherry base, thin gold rings and a short high-contrast greeting. Draw the greeting on a flat texture in front of the plinth. Turn the inside world independently.
2. Put one decorated pine behind the hero. Mix tiered firs with lit cabins, separate snowy roof boards and chimneys. Give the snowman a carrot, a scarf and a slight head turn. Frame him with amber lights against a cold illustrated forest.
3. Keep the centre of the shell clear. Shade the rim with a view-angle falloff and two small soft reflections. Write no depth from the shell. Keep the flakes in the volume by calculating each horizontal radius from its height.
4. Use a deterministic seed. Let flakes fall one or two complete cycles during the shot and fade them at both ends. Keep the foreground sparse over faces and type.

### Acting and checks

Make the greeting an editable string on the plinth. Set `flurry` between 0.1 and 1.56 for horizontal movement. Review the star, the base and the greeting at maximum camera zoom at 5 seconds. Use a supported lettering style for the requested language. The sample lettering is uppercase Latin.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.5, 5, 7.5, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Snow Globe preview at 960 × 540. **Not proven** for a long greeting around a curved base.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
