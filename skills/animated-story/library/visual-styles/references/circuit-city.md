# Circuit City

Treat a circuit board as a miniature city after dark. Follow a warm signal along the traces. A bank of chips reacts, individual cores light in sequence and a green light at the exit shows that the work is done.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#034237` |
| Field | `#102128` |
| Ink and line | `#E4EBC1` |
| Accent for the completed output | `#36FF8F` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Follow the leading pulse through each junction. Keep unrelated paths dark.

For copy use monospaced print beside the traces. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Lay out the board as connected stroke paths with shaded chip blocks above them. Move a bright dot and a
short trailing stroke along the active route. Light the memory blocks in arrival order, then the processor
grid and finally the green output. Check that no downstream block lights before its input arrives.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `signal` in the module, read it from `params` and set
`content.parameters.signal` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- Trace a key press through a controller to a lit display.
- Show a request moving through a queue, several workers and a response.
- Follow a sound sample through memory, processing and playback.

### Layout and materials

Draw the logical route first. Give each operation a physical address and each dependency a continuous track. The sample uses a dark green board #034237, carbon packages #102128, brushed metal towers and gold traces. Keep the brighter amber light for a signal in motion. Green #36FF8F marks completion.

Build up the board in layers. Start with a dim network under the mask, then add contact shading, vias, a pale component outline, pins, ceramic blocks and raised metal lids. Break the processor surface into a grid of separately driven dies. Leave the main route open to the camera. Place dense tall components along its sides.

### Choreography

1. Start a wave at the input port. Light each line according to the distance the pulse has travelled. A short warm trail helps the eye see direction.
2. Light each memory package from underneath when the signal reaches its pins. Fan the traces back together. Carry the same wave across the processor, then release the output.
3. Give the output a distinct green response and widen the view to show the connections. For the ten-second loop, enter the cycle near the bright processor beat, pass the output, pull back toward the input and follow the next pulse through memory.
4. Move the lens continuously. Aim slightly ahead on a straight run and slow down when the work is happening under the camera. Use a narrow bloom around active traces and soft focus near the frame edges. Keep the centre sharp.

Use short monospaced labels printed onto the board. The labels should sit beside the route and remain legible during a pass.

### Control and checks

Expose `content.parameters.signal` from 0 to 1.5. The default is 1. At zero the travelling light is switched off while the camera keeps moving.

Check that a first-time viewer can follow one pulse and identify its endpoint. Keep the track gaps visible under the glow. This is a visual model of information flow. For a hardware lesson, verify the actual component order and names before adapting the model.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Circuit City preview at 960 × 540. **Not proven** for a feedback loop with simultaneous signals.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
