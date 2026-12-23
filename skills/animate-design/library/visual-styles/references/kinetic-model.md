# Kinetic Model

Show one cause and one result on a small working bench. A painted driver, a contrasting moving link and a readable output make a mechanical relationship visible before any labels appear.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#FFF2D2` |
| Field | `#1644D4` |
| Ink and line | `#102241` |
| Accent for the force path | `#FE3515` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Cut at a reversal where the slider slows. Preserve crank phase.

For copy use technical sans on the dial. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw a wheel, crank pin, rigid link and slider on a horizontal guide. Sample the crank angle through a
full turn. For pin coordinates (x,y) relative to the axle, put the slider at (x + √(L² − y²), 0) with link
length L greater than the radius. Key both joints and the link angle from those samples. Check the pin
centers at both reversals.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `crankRadius` in the module, read it from `params` and set
`content.parameters.crankRadius` to `1.08` on that layer for the example. Compute each pose from time `t`.

### When to use it

Use for how things work, connected processes, feedback, timing and transformations. The sample converts a wheel’s rotation into linear travel. A belt and sorting gate, a cam lifting a platform or a lever operating a counter can follow the same rules. Choose the mechanism that actually expresses the relationship.

### Palette and light

- **Signal red #FE3515** follows the transmitting part. Repeat it on the indicator that reports the result.
- Cobalt #1644D4 marks the driver and supporting structure. Amber #FFB31B identifies the output housing.
- Use navy #102241 in recesses, cool steel #A8BDCC on shafts and warm ivory #FFF2D2 on the base and dial.
- Light from above and left, with a cool rear edge and warm floor bounce. Add a broad contact shadow under the base and tighter shadows beneath heavy parts.

### Build and stage

1. Set an orthographic camera just above and to one side of the working axis. Arrange the driver on the left, the link in front and the output on the right.
2. Extrude a thick wheel with genuine holes. Put the crank pin forward of the hub. Keep the connecting rod in front of both, with a clear gap to the housing at full stroke.
3. Use bevels, washers, bolts and recessed slots to show how the object is assembled. Route pipes behind the moving parts. Give the dial enough room to read against the backdrop.
4. Anchor the assembly on feet. Let the flywheel turn freely above the bench.

### Motion and type

Derive every moving part from one phase. For a crank of radius r at angle a and a rod of length L, the pin offset is (r cos a, r sin a). The slider sits at the pin’s x coordinate plus √(L² − (r sin a)²). Aim the link at that point and drive the needle from the slider position. The needle in this sample indicates travel. It carries no calibrated units.

Run one revolution in three seconds. A small camera arc reveals thickness. For an explainer, pause at the two travel limits and add condensed sans labels on a separate 2D layer. Match the driver’s movement direction across cuts.

### Suggested control

Set `content.parameters.crankRadius` on the scene reference. The sample uses 1.08 and clamps the radius to 0.84–1.12. The rod length stays 2.45. For a new mechanism, choose a single driver and derive the other transforms from its position.

### Frame checklist

- The direction of force reads at thumbnail size without labels.
- The red link stays rigid. Both pins remain centred at quarter turns and at the limits.
- The slider stays horizontal and the needle reverses at the same instant.
- The camera keeps the gauge and base in frame for the full cycle.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 0.6, 1.35, 2.1, 2.7, 2.96 s for the 3 s example. Check the seam and silhouettes at tile size.

**Proven on** the 3 s Kinetic Model preview at 960 × 540. **Not proven** for a coupled train of gears.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
