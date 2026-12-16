# Marble Run

Make a rule visible by routing coloured glass marbles through a working tabletop sorter. Six balls leave the feeder, round a brass bend and return past three gates. Each one drops into its matching cup. A mechanical counter advances when the ball lands.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#F3D597` |
| Field | `#10343C` |
| Ink and line | `#FFF0D9` |
| Accent for the open gate indicator | `#F6BB45` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Track the last ball into its cup before resetting any counter.

For copy use tabular numerals on the counter. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Draw rails, pivoting gate bars and cups in depth order. Build each ball from a colored circle, a crescent
and a pinpoint reflection. Key its center along the rail and down into its assigned cup. Lift that gate
before arrival and increment a text counter on the first impact only. Check that the exit, bounce and
count agree.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `follow` in the module, read it from `params` and set
`content.parameters.follow` to `1` on that layer for the example. Compute each pose from time `t`.

### What users can make

- Explain sorting by sending different colours to different destinations.
- Illustrate an order queue with a gate that redirects returning customers.
- Compare two outcomes using equal-sized tokens and a running tally.

### Build the mechanism

- Use a pale maple panel with visible grain, a deep teal frame #10343C, warm brass guides and dark counter faces. Make the balls blue #0065FA, raspberry #EC1640 and green #009F78. Match each ball to a lamp, bridge and receiving tray.
- Lay out the route in the plane of the board. Keep the top run above the return run. Join the two with an outside guide. Leave a gap over every cup and seat a hinged bridge in that gap.
- Set the camera slightly above the rail. Use clear cylindrical cups with uncovered mouths, bright rims and narrow vertical reflections. Keep the metal fasteners and supporting standoffs visible. Put a small white highlight and a concentrated coloured reflection in every ball.
- The display uses large pale digits over dark split drums. Place counters below their own bins, where falling balls cannot cover them.

### Movement and timing

Compute an event schedule from the release order, travel distance and speed. On the straight sections use distance over time. On the bend use arc length to locate the centre. Turn each ball by the path distance divided by its radius. Derive the gate, plunger, arrival and count from that same schedule.

The ten-second preview starts midway through the second set of three, so the first frame already contains moving marbles and a partial tally. Each bridge opens before the target arrives. A brief bounce follows impact. The cups empty after all three show two, then a new batch begins. In a factual comparison, stop on the totals and keep the result on screen.

### Control and checks

Set `content.parameters.follow` from 0 to 1 to adjust the additional zoom and horizontal follow. The default is 1. The small camera sway remains at zero.

Inspect one complete batch. A ball must pass closed gates, fall only at its assigned cup and cause exactly one count. Match the counts to the visible batch. The motion is choreographed from a shared clock and a simplified gravity curve. It is suitable for illustrating a sorting rule.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 2.0, 4.5, 7.0, 9.0, 9.96 s for the 10 s example. Check the seam and silhouettes at tile size.

**Proven on** the 10 s Marble Run preview at 960 × 540. **Not proven** for free collisions between simultaneous batches.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.

Motion reference adapted from [Futurepedia’s 3D Style Atlas](https://www.futurepedia.io/resources/3d-style-atlas/view).
