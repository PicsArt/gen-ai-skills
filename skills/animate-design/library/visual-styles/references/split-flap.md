# Split-Flap

Use it for a changing itinerary, scoreboard, release date or three-part slogan. Every destination in this sample is a miniature travel poster. The row of letters and the illustration form a single announcement.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#172027` |
| Field | `#57636D` |
| Ink and line | `#FFE8BE` |
| Accent for the status header | `#FFB534` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Hold the printed states between flips. |

Keep contours and texture stable without line boil. Scale strokes with the object. Change images only through the moving flap. Keep the hinge still.

For copy use condensed capitals inside the slots. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Divide the outgoing and incoming designs into masked upper and lower halves per cell. Keep the back halves
fixed. Shrink the moving upper face vertically into the hinge, switch at zero height and grow the new
lower face away from the hinge. Offset neighboring start times and finish the letters last. Check every
seam at rest.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

Use this study only for a separate scene on a host that supports executable content.
Place the module directly in the document opened for review. Never put it in a hosted shot.
If validation rejects it, use the film shot above.

Fetch `picsart_scene_recipe` with `name: "scene-3d-authoring"` and
`reference: "references/three-js-scenes.md"`. The 2D root can play an inline `three_scene` asset
through a `scene_ref` layer. Define `wave` in the module, read it from `params` and set
`content.parameters.wave` to `1` on that layer for the example. Compute each pose from time `t`. Use a typed pixel buffer as a texture for the drawn artwork.

### Palette and motion

Draw one graphic poster per state using filled paths and mount it on a mechanical Three.js board. Use a near-black metal housing, warm hardware, a small amber header and cream condensed display letters. Divide each poster into a grid of picture cells above a row of larger letter cells. Preserve one vivid focal shape and a different colour family in every state.

Hold a clear picture and word together. Flip each row in sequence from one side to the other. Hinge the old top flap down, show its new reverse as it passes edge-on, and land exactly on the incoming lower half. Let the letters finish shortly after the illustration. Complete every flip before advancing the state. End by turning back to the first design.

### Build the shot

1. Draw the art as a continuous sheet. Give each place one recognisable landmark and one contrast colour. The example uses a red sun, a moonlit tower and orange dunes. Keep words short and set the same number of slots across states. Pad short words or change the grid to suit longer copy.
2. Cut the image into ten columns across each of two rows. Use five wide cells for the five letters. Sample the same texture with separate UV ranges so that the whole image lines up at rest.
3. Leave the incoming upper half and outgoing lower half stationary. Swing the other faces around their horizontal centre pin and switch the moving face only when it is edge-on. Darken it during the turn.
4. Give each state three seconds. Offset the start by column and row, then turn each flap over 0.53 seconds. The camera travels on a restrained arc so every word stays horizontal and readable.

### Controls and frame checks

Set `wave` from 0 to 1.18. Zero flips the entire board together. Check the seam halfway through a turn and check the last character before the next announcement. Display only user-supplied times and scores. The preview uses 1.

### Check the standalone preview

Validate the source and request `picsart_scene_contact_sheet`. For a job, poll `picsart_job_status`.
Use the same times on the job’s `result.loweredSceneUrl` when it completes. For this study, inspect frames at 0, 1.8, 4.05, 6.3, 8.1, 8.96 s for the 9 s example. Check the seam and silhouettes at tile size.

**Proven on** the 9 s Split-Flap preview at 960 × 540. **Not proven** for long place names across two rows.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
