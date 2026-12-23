# Painted

Make the entire shot feel like an oil painting brought to life. The sample follows a gust across a field of poppies and wheat to a turning windmill. A cottage, leaning cypresses, chimney smoke and distant birds give the wind several ways to show itself.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#9ACBC8` |
| Field | `#FFC632` |
| Ink and line | `#6F498E` |
| Accent for the poppies | `#EF2C11` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Scale strokes with the object. Follow a gust through the field. Change location behind a broad foreground stroke.

For copy use brush lettering on a quiet sky. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Build separate sky, mill, wheat and flower layers from tapered brush marks. Fix the texture to each
painted shape. Rotate the sails as a group around the hub and tip clusters of stems in a delayed wave from
foreground to horizon. Slide the near layer farther than the hills. Check the brush marks stay attached to
the moving subjects.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `paintDepth` in the module, read it from `params` and set
`content.parameters.paintDepth` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A canal journey where a ferry parts ribbons of reflected light.
- An orchard changing from blossom to fruit in the same framing.
- A journey from a lantern-lit harbour to an island at dawn.

### Composition and palette

Give the near plane the most broken colour. Lead the eye through it to one readable silhouette, then simplify the hills and sky into successively quieter bands. The example sets gold #FFC632 and poppy red #EF2C11 against violet #6F498E and the blue-green of the trees. Warm side light brings out the architecture. Use cooler, less saturated tones for retreating planes.

### Paint and movement

1. Model the scene in depth. Give the nearest plants individual positions, then instance the repeated geometry. Place the moving landmark against a clear patch of sky.
2. Render the lit frame into a texture. Make two seeded fields of overlapping paint marks. Store a sample offset, pigment variation and a raised bristle profile for each mark. Use upright dabs for planting and longer marks across the sky. Reroute these masks for a different subject.
3. Sample the lit image through the marks. Mix in enough original colour to preserve delicate features at the edges. Add sparse warm and cool flecks, fine canvas weave and an irregular border. Keep the same stroke patterns throughout the shot.
4. For the eight-second sample, the sails complete one turn while several smaller waves move through the wheat. The birds bank across the sky and smoke leans over the cottage. Move the camera on a shallow arc so the foreground shifts faster than the hills.
5. For a narrative, follow a cause through the landscape. A mill could start turning as the gust reaches it, then a miller could carry a sack toward the bakery. Allow the conclusion a moment of stillness.

If a caption is needed, use one brief book-serif line in a quiet band. Apply it after the painting pass to keep the text legible.

### Control and checks

Expose `content.parameters.paintDepth` from 0 to 1.45. The default is 1. Lower it for a detailed face or small subject. At zero the canvas border remains.

Inspect the sail tips through a full revolution and the tiny window frames during camera motion. The texture should look like strokes at full size and colour at thumbnail size. The sample uses a screen-space painting pass with a camera offset, so fine marks can slide across objects during large camera moves.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.6, 3.6, 5.6, 7.2, 7.96 s for the 8 s example. Check the seam and silhouettes at tile size.

**Proven on** the 8 s Painted preview at 960 × 540. **Not proven** for fine facial detail in motion.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
