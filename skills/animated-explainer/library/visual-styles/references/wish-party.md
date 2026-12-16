# Wish Party

Stage an occasion around a small performance. The bear notices three candles, takes a breath, blows them out one after another and throws both arms up. Reuse the arrangement for thank-yous, a surprise, a first-day greeting or a milestone celebration.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Ground | `#FFE6BC` |
| Field | `#BE6039` |
| Ink and line | `#482335` |
| Accent for the party scarf | `#09B6A5` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Keep contours and texture stable without line boil. Keep label strokes constant on screen as the camera moves. Let the breath extinguish the flames. Cut under the falling confetti.

For copy use rounded display letters on the cake. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

For stories and explainers, use editable 2D layers from the start. Before hosting a shot, build the
following with `picsart_scene_patch` and the shapes and keyframes in `picsart_scene_capabilities`.

Build a layered bear rig with separate face, muzzle and arms. Frame it between bunting and a cake. Key a
head dip and a closed-eye breath, then scale the three flames down in sequence. Raise the paws after the
last flame goes out and send confetti across the front. Check the paws clear the cake and the flame timing
follows the breath.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
then check the joined film in `picsart_scene_editor`. The editor skips modules inside hosted shots
even if validation passes. The layered version approximates the preview’s depth and lighting.

## Standalone preview only

For a separate native 3D study on a host with model support, open the composition containing the
guest directly. Keep the editable 2D rig above in hosted shots.

### Build the performance

1. For a rigged bear try `picsart_scene_build_model` with this request. Change the coat, scarf and proportions to suit the story.

   ```json
   {"async":true,"character":{"colors":{"fur":"#BE6039","muzzle":"#FFE1AD","inner":"#FE9976","scarf":"#09B6A5","hat":"#F34942"},"proportions":{"head":1.13,"ears":1.11,"arms":1.1},"accessories":["scarf","hat"],"controls":["face","head","arms","legs","body","colors","accessories"]}}
   ```

2. For a job receipt pass the returned job unchanged to `picsart_job_status`. Inspect the completed model report for control names and ranges. A different character needs its own rig and controls.
3. Use the returned HTTPS GLB URL as the URI of a `model` asset in a native 3D composition. Place the model with a camera, key and fill lights. See `scene-3d-authoring` for model placement.
4. Keep the outer scene 2D. Draw bunting, stripes, a halo and balloon strings first. Next place the 3D guest as a transparent scene via `scene_ref`. The nested composition uses `space: "3d"`, a perspective camera and `ground.shadowOnly`. Draw the cake, flames and confetti after that layer. Keep the central candle below the muzzle.
5. Animate the nested model layer’s `content.parameters`. Lead with `headTurn`, then `headNod`, `blink`, `aa` and `happy`. Key both upper-arm raises after the wish. Time the flame changes from 4.25 to 4.67 s, then the confetti from 5.1 s. Keep the character and 2D action on the same clock.

### Acting and checks

Validate with `picsart_scene_validate`. Review `picsart_scene_contact_sheet` at 0, 3.9, 4.5, 5.4, 6.6 and 9.8 s. Verify eye closure precedes the blow, flames disappear after the breath and arms clear the icing.

Keep the camera smooth at 24 fps and check the guest against the foreground at tile size.

**Proven on** the 10 s Wish Party preview at 960 × 540. **Not proven** for different character proportions or species.
Design original characters, props and lettering for the brief. Keep the motion principle when changing the subject.
