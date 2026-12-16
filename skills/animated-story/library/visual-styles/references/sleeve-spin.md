# Sleeve Spin

Keep the release name readable on the jacket while the matching centre label spins. An illustrated cat blinks on a printed sleeve as a vinyl record turns and the tonearm travels across it.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F4B873` |
| Field | `#DD563A` |
| Ink and line | `#241C29` |
| Accent for the cover motif | `#28DAD0` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Scale strokes with the object. Use a passing sleeve to change releases. Keep the platter turning.

For copy use wide grotesque on the jacket. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Group cover art with an eyelid patch on the jacket. Center the grooved disc and label on the same spindle
and key one continuous rotation. Swing the tonearm from its base at a much slower rate. Pulse the meter
against the blink rhythm. Check that the stylus stays within the groove band.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `beat` in the module, read it from `params` and set
`content.parameters.beat` to `1` on that layer for the example. Compute each pose from time `t`.

### What to make

A single announcement, podcast title loop, playlist visual or a moving invitation for a listening party. Supply the title and artist or show name.

### Art direction

Combine a screen-printed jacket and a three-dimensional record player. Use a warm sleeve, dark silhouettes, a single contrasting turquoise detail and lightly distressed ink. Design the cover around one character or symbol. Repeat the artist and title on the record. Give the player a metal rim, fine grooves, a spindle, a pivoting tonearm and a narrow meter.

### Build the shot

1. Draw a square cover on a pixel surface with a clear band for the title, an illustrated centre and an artist credit at the foot. Reserve space for both names when adapting the art.
2. Map the print to a thick jacket. Put the moving eyes on the same local plane so they stay pinned to the cover as the camera moves.
3. Draw the concentric grooves and label on one rotating texture. Use a second transparent disc for a reflection that stays almost still under the light.
4. Pivot the arm around its bearing. Make the sleeve pulse subtle enough that the viewer can read a long title.

### Timing and controls

Hold the jacket on the left while the record rotates on the right. Move the arm inward across the grooves and lift it on return. Keep the reflection separate from the rotating label. Animate one detail in the print. Drive the sleeve and meter from the same beat and give the camera a restrained push.

Keep **Title · Artist** editable. **Beat response** controls `beat`. Use 0 to 1.3 on the scene reference. The preview uses 1.

The control affects the cover movement and meter. Its timing is authored at two beats per second. The silent picker does not analyse audio. To match a track, use supplied beat times and replace the example pulse.

### Frame checks

Check the sleeve and label for matching text, free space around the spindle and clearance between the stylus and label. Inspect the sleeve corners during the closest camera pass.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Sleeve Spin preview at 960 × 540. **Not proven** for synchronisation to a live recording.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
