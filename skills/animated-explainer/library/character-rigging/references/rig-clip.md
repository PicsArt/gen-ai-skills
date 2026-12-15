# Presenter gestures and custom clips

Part of [the character-rigging recipe](../GUIDE.md); one section of it, read on its own.

A `clip` adds a gesture to one character. For a front-facing presenter, check the starters below first. You can also write a clip pose by pose on the rig's standard controls. It is only for arms, hands, spine, head and face (a bow, a head scratch). A missing walk, jump, sit or carry is not yours to make: use the nearest preset, or tell the user what the character can do instead.

- **Look first.** The motion presets in `rig-act.md`, the `acting` clips and the rig's own actions come before anything you make; a near match with its parameters changed beats a new motion.
- **Read the controls.** `rig-controls.md` lists the control names and their ranges; `rig-act.md` gives the safe arm pairs. Write for the view this rig is drawn in. A gesture that bends forward or reaches the head reads best from the side or three-quarter view. On some front rigs `spineLean` tips the body sideways instead of bowing, and the near hand is drawn behind the head, so it cannot touch it: look at one still of the front bow first. If it leans sideways, or a scratch is refused for a hand behind the head, use the character's side or three-quarter rig if the cast has one, or a front gesture (a nod, a shrug).
- **Write it pose to pose.** Three to six poses, each a time and only the controls that change: `{"at": 0.4, "set": {"rightUpperArmRaise": 0.3, "rightLowerArmSwing": 0.5}}`. Hold the pose that tells the story 0.3 s or more. Never sample a curve into keys.
- **Or apply a pose recipe.** A recipe is a small library of named poses and beats over it (`{"version": 1, "poses": {...}, "recipe": {"name", "fade", "beats": [{"at", "pose", "set"}]}}`). Set `params.recipe` to the whole recipe, with `params.start` (scene seconds), in the same `motionPreset:clip` call, and no `name`, `fade` or `poses` beside it. A beat names a pose, sets controls, or both; its own controls win. To change the timing or a beat, change the recipe and apply again, never the keys it writes. `params.check: true` applies nothing: it answers which of the recipe's poses fit this rig, the controls each moves, the views it is for, and the clip it resolves to. A refusal names each beat, its time, the control and why; change that beat and apply again. Each applied recipe is kept in the scene (`metadata.poseRecipes.<name>`), so `params: {"replay": "<name>", "start": …}` puts it on another character of the scene, checked again against that rig. Put `params.source` to say where the recipe came from.
  - **One recipe for every view.** In `"version": 2`, a pose or a beat may carry `byView` (`{"front"?, "threeQuarter"?, "side"?: {control: value}}`): values for one view, laid over its `set`. The rig's own view decides which apply, also on a replay; where the view is unknown, view values are refused. `optionalControls` lists eye, brow, blink, mood and hand-shaping cues to leave out where a rig does not draw them, such as the far eye in profile; the result names each one left out. Any other missing control is refused.
- **Apply it as an overlay.** `picsart_scene_apply_preset` with `preset: "motionPreset:clip"`, the rig's `layerId` and `params`: `name`, `start`, `fade`, `poses`. It takes only the controls it names, for its window; the walk or idle underneath keeps the rest. `start` is in the scene's seconds, also for a rig on a beat layer, and pose times count from `start`.
- **Declare a touch.** A hand that must meet the head or the body (a head scratch) goes in `params.touch`: `[{"hand": "right", "part": "head", "from": 0.6, "to": 1.4}]`, seconds from `start`: `from` the time the hand arrives (its way in is allowed), `to` the time it leaves. The hand must stay on the part for that whole span, lifting only a little for a scratch's wiggle; outside it, a hand in the head or body is refused. On a side view a scratch comes to the head from the front and side: an arm raised past the head scratches the air behind it.
- **When the apply refuses the layering,** another gesture or clip holds one of those controls then: the refusal names the control and the seconds both want it. Move `start` clear of it. A jump, a sit, a walk or idle under the clip is no clash: the clip takes its controls for its window and gives them back. Apply the jump or sit first, the clip after it. Over a jump, name both arms' controls: the jump throws the ones the clip leaves out.
- **Read the check in the answer.** The apply checks the result without rendering: a hand or forearm entering the head or the body where no touch is declared, a missed touch, a part under the floor line, a part jumping between two frames, both arms flung straight out to a T, a value out of range. Each failing line names the part, the amount, the scene time and the clip's own time between the two poses around it, and where the hand is against the part. Change those poses and apply again. Do not render to find these.
- **Stop after three tries.** A try is an apply the check refused, or a passing one you redo after the look. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the user, in one question: say what the character cannot do in this view, and offer the nearest preset by name or leaving the gesture out.
- **Look once.** When the check passes, take one `picsart_scene_contact_sheet` with `times` in scene seconds: `start`, and `start` plus each pose's `at`, and judge whether it reads as the gesture from this view. The check does not see an arm across the face, nor whether a pose tells the story: look for both.
- **Show the user** the shot in `picsart_scene_editor`, as every scene animation is shown; their comments decide what changes.

## Presenter gestures

Read the `clip` entry from `picsart_scene_capabilities` with `sections: ["motionPresetList"]`.
Use a starter only on a front-facing rig when the entry lists `starter`. For a different view
or an older server, use a suitable existing action or the pose steps above. Send only parameters
the entry lists. If there is no `clip` entry, stay with an available preset or action.

| What the character does | Starter |
| --- | --- |
| Show a product with an open hand on the viewer’s right | `present` |
| Direct attention to a link below with two beats | `point_down` |
| Weigh two options, left then right | `compare` |
| Open both arms to greet the viewer | `welcome` |
| Look twice at an unexpected reveal | `double_take` |
| Nod in agreement and add a thumbs-up if the hand supports it | `approve` |
| Raise both arms after a win | `celebrate` |
| Raise a palm to ask for a pause | `pause` |
| Give a short bow | `thank_you` |

For a product on the viewer’s **left**, use `picsart_scene_apply_preset` on the original scene
with these fields. Replace `kid` with the character’s layer ID.

```json
{"layerId":"kid","preset":"motionPreset:clip","params":{"starter":"present","orientation":"mirrored","start":0.2,"pace":1.25}}
```

- Omit `poses` for a starter. `orientation: "mirrored"` swaps the arms, gaze and tilt. Check the hand against the product on the contact sheet, especially if the layer is flipped.
- `pace: 1.25` plays 25% faster. It adjusts pose times, touch intervals and the fade together, keeping `start` fixed. For a longer hold alone, delay the release poses instead.
- Read `notes` for controls the character lacks. A fixed hand may show only a nod for `approve`. Check that the result still conveys the intent.
- To customize, copy the returned `clipParams` into `params`, edit the poses and apply to the **original scene**. The times and direction are already resolved. Leave out `starter`, `orientation` and `pace` on replay. For example, hold a product reveal, then lower the wrist and point toward the link in the same clip. Resolve the starter again for a different character.
- Follow the same apply checks and contact sheet review as for custom poses. Use the returned times when choosing frames.
