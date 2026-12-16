# Pin Wall

Show an event spreading through thousands of moving pins. Four pulses push a volcanic island out of a blue metal sea. Hot channels descend from the crater while waves move away from the shore.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#132237` |
| Field | `#456D91` |
| Ink and line | `#E7E4D9` |
| Accent for the hot channel | `#FF7427` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Flatten the first relief under a wave before the next crest.

For copy use engraved sans on the rim. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw a staggered grid of repeated metal caps with narrow shafts below them. Group pins by distance from
the impact. Raise each cap and extend its shaft from a fixed baseline, offsetting the peak by distance.
Use a bright crest and a smaller second lift. Check the wave travels outward without any lateral pin
movement.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `relief` in the module, read it from `params` and set
`content.parameters.relief` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- A sound wave radiating from a speaker.
- A relief map rising out of a flat landscape.
- A handprint pressing into pins and slowly springing back.

### Build the shot

1. Set a dark tray in a metal rim with brass fasteners. Model a slim shaft and a rounded head as one lathed profile. Instance it in offset rows. The sample uses 142 by 89 pins.
2. Keep each pin fixed in the horizontal plane. Calculate the height of water and land separately and choose the higher value. Vary the rim of the crater with distance and angle.
3. For each pulse, subtract a distance-based delay from elapsed time. Give the pins a short overshoot, a damped return and a moving crest. Let heat decay separately from height.
4. Use warm side light and a cool edge. Tint the surface by height and mix in an orange emission along the hot channels. Preserve individual highlights on the heads.

### Timing and framing

The ten-second loop opens near the last eruption. The lava cools and the island recedes. The camera moves over the water as the first new ripple appears. The four rises accumulate and the view lowers to show the shafts.

### Controls and checks

Set `content.parameters.relief` between 0.1 and 1.2 to adjust the vertical scale. It affects both the island and water. The preview uses 1.

Inspect the field from low and high angles. Check that neighbouring pins stay apart, the tray hides the lower shaft ends and the wave leads the new shoreline. Use a coarser grid when rendering on a constrained device.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Pin Wall preview at 960 × 540. **Not proven** for a legible portrait at a coarse pin spacing.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
