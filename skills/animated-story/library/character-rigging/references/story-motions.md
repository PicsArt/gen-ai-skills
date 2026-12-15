# Acting between lines

Use these gestures on a rigged character drawn from the **front**, **three-quarter** or **side** view when a walk, idle or spoken line needs a reaction. Pick the one gesture that matches the scene. Time the first visible change to what the character hears or sees. Leave the listener a moment to answer.

| Story beat | Gesture | Seconds including release | What to look for |
|---|---|---:|---|
| Someone familiar appears | `hesitant_greeting` | 2.48 | A small lift stalls before the hand opens and waves. |
| A secret is whispered | `listen_closer` | 1.91 | The head tilts toward the speaker, holds, then nods once. |
| A door slams | `startled_recoil` | 1.55 | The head pulls back ahead of the hands. Start 0.12 s before the sound. |
| Come over here | `beckon_twice` | 2.00 | The elbow bends twice to draw the hand in. Keep the hand clear of the cheek. |
| A mistake sinks in | `quiet_apology` | 2.05 | Eyes drop first. The shoulders draw up in front view. In a turned view the character bows. |
| The danger has passed | `relieved_sigh` | 2.11 | Shoulders rise on the breath and fall as the eyes close. |
| Someone needs help | `offer_a_hand` | 2.24 | The arm extends low and waits. End before contact with the other character. |
| A friend is worried | `reassure` | 2.29 | Lean in and lower the hand twice. Leave space between the characters. |
| An offer gives them pause | `second_thoughts` | 2.23 | The hand starts out, retreats and makes a smaller attempt. |
| Something seems off | `suspicious_glance` | 2.28 | The eyes lead. The head hangs back before the character peers closer. |
| Good news lands | `excited_news` | 1.97 | A quick dip precedes two uneven lifts of the arms. |
| A compliment catches them off guard | `bashful_smile` | 2.33 | Look away, tuck the chin toward one shoulder and peek back. |
| They disagree politely | `gentle_no` | 1.95 | Hold up one hand while the head shakes in smaller arcs. |

Let one character respond to a visible cue. For example, start **Second thoughts** on the child. As the hand pulls back, start **Reassure** on the adult. After the child finishes, give them a **Bashful smile**. Check the space between both hands in the shared shot.

## Use or change a gesture

Follow [the clip guide](rig-clip.md) for the rig, overlay and final visual check. Keep the original scene for retries. A hand drawn in one shape stays in that shape.

One gesture serves all three views. Set `params.recipe` to its name (`"gentle_no"`) on `picsart_scene_apply_preset` with `preset: "motionPreset:clip"`, the character's `layerId` and a scene time in `params.start`. Start with `params.check: true` to see the rig's view, the resolved poses and the gesture's whole recipe. Omit `check` to apply and run the motion checks. Replay the saved recipe by name on another layer so its view and controls are checked again.

The front wave opens the shoulder sideways and bends the elbow. The front apology uses the eyes and shoulders because a forward lean can tip the body sideways in this drawing. On a standard right-facing profile, one-handed gestures use the nearer arm so the torso cannot hide the elbow. Keep the same arm across a continuous action with a prop. The profile hides one eye. Only absent cues listed in `optionalControls` can be left out. Check that the action still reads, especially if the drawing has a fixed face. Keep required controls and contact checks intact.

To make a new gesture, copy the closest gesture's recipe from its `check` answer, give it a new name and set `params.recipe` to the whole recipe. Put shared values in `set` and change only what a view needs in `byView`. For example, to soften the front greeting, change the `hand_up` pose's `byView.front.leftUpperArmOpen` to 0.30. Check both the lift and the return. A beat can override that pose.

For a host limited to plain clips, first read the rig's actual view and declared controls. Expand each beat by merging the named pose's `set`, its `byView[view]`, the beat's `set` and the beat's `byView[view]`, in that order. Skip absent maps. Later values win. Drop only optional cues the rig does not declare. Stop if the view is unknown, a required control is missing or a beat is empty. Send the resulting `poses` with the original relative times, name and fade. Supply the start once in scene seconds.
