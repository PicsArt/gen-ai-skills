# Deep Glow

Use it for a night-sea sequence, a music visual or a stylised explanation of light travelling through a network. The sample uses the same moving coordinates to attach the dome, ribs and tentacles. It is a graphic illustration of motion.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#031032` |
| Field | `#11568C` |
| Ink and line | `#B4F4FE` |
| Accent for the travelling pulse | `#FF89C5` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Let a nearby bell obscure a change of depth. Avoid a global flash.

For copy use light sans away from the filaments. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Layer translucent bell shapes and fine rib curves over a dark field. Group the strand roots with the bell
and stagger the motion of the lower segments. Compress the dome before running bright dots down each
strand. Use wider low-opacity strokes under the bright cores. Check for a gap under the contracting bell.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `current` in the module, read it from `params` and set
`content.parameters.current` to `1` on that layer for the example. Compute each pose from time `t`. Use a typed pixel buffer as a texture for the drawn artwork.

### Palette and motion

Use filled paths and gradients to draw translucent forms from overlapping curves in a dark blue field. Set one large subject against smaller, dimmer silhouettes at different depths. Draw thin cyan ribs around a transparent membrane. Reserve a rose core for the closest subject. Layer a narrow bright stroke over a much dimmer wide one. Leave dark water visible through the form.

Contract the leading form, release it and pass the disturbance down each attached filament with a delay that increases toward its tip. Send a small light along the same curve. Offset the nearby silhouettes so the whole field never pulses in unison. Drift slowly across the frame, keeping the core in view.

### Build the shot

1. Paint the water from petrol blue to almost black. Use broad, very faint shafts, a seeded suspension of specks and a few blurred foreground flecks. Leave space around the active silhouette.
2. Build the bell from an arc with a scalloped lower edge. Broaden and shorten it on release. Sample the same changing surface for the rim, radial lines and beads rather than sliding separate layers across the bell.
3. Attach narrow filaments and folded ribbons to the rim. Increase sideways displacement along their length. Sample the trailing curves for the moving beads so they remain on the strands.
4. Make three pulses in nine seconds. Give the most distant forms different phases and fewer bright marks. Add light sparingly. The rose centre needs gaps between its rings even at peak brightness.

### Controls and frame checks

Set `current` from 0 to 1.6 for lateral drift in the strands. The body keeps pulsing at zero. Check the attachment points and watch the brightest section at tile size. Keep the surrounding field dark enough to separate the glow from the background. The preview uses 1.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.8, 4.05, 6.3, 8.1, 8.96 s for the 9 s example. Check the seam and silhouettes at tile size.

**Proven on** the 9 s Deep Glow preview at 960 × 540. **Not proven** for an anatomically accurate animal.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
