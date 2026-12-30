# A line about the camera becomes a plan

## Contents

- How
- The plan
- Notes on the words
- Lines and their plans

## How

You turn the line into a plan of a few words; the board's own program makes the camera from it and keeps it clear of walls and characters.
The line only says how the camera moves: leave out the rest, or do it as scene or look.

1. Who is there, and when somebody walks, turns or sits down: the texts of that 3D say it, and the keys of the characters.
2. Save the answer with the plan as `camera`. The first try is short: no `side`, `size` or `height` that the line doesn't name. `told` is
   always in it: the line as one clear English sentence for the video model, as in SKILL.md, stage 3.
   **The change stays `working` in this save**, with `say` in its `answer`: after `ready` the answer can't be changed any more.
3. `checks` in the answer says what the camera shows now: how it starts, who is in the picture, how it moves and ends. Is that what the line
   says? Then hand it over: `ready` in a save of its own. If not, or when it says why it can't be done and what works: change the plan. After three plans, refused
   ones too: does one come near to the line, hand that one over and say what is different. Only the plan that was saved last counts: was it
   an earlier one, save that one once more before `ready`. Else it failed: say why, and what would work.

- "Back how it was": Undo on the board. A smile, clothes, light: that is look, not camera.
- **The same words once more:** the last one wasn't right for them. Take another side, height or way, and say what is different.
- One camera, always. A list of plans with a `cut` makes one camera into several: only when the line plainly asks for a cut or a second camera, or nothing else works. Say it.
- **Several cameras that are there already:** a list without a `cut`, each plan with its `camera`. All others stay exactly as they are:
  `[{"camera": 2, "to": {"closer": 0.7}, "told": "…"}, {"camera": 4, "from": {"who": "ada"}, "told": "…"}]`.
- **Two who talk or look at each other are filmed from one side,** over all cameras of the clip: from the other side they seem to have changed
  places after the cut. `checks` says when a camera is on the other side. Then take the other `side`, unless the line asks for it.
- **The same camera as another clip** ("as in clip 3", "start where clip 2 ends"): `like` knows only cameras of the same clip. Build the next number of this
  clip's 3D with `camera(same='c3-1')`, nothing else changed: `c3-1` is the 3D of clip 3 that plays, and its bundle is in `from`. It has to be the same
  room. Save it as `scene`, and in the same save the `camera` plan for what comes after ("then pan to the door"), if anything does. It is the camera that
  3D was built with: did the user move clip 3's camera since, look at both and bring yours there with a plan.
- **What you say after it:** the film shows the new camera only after they opened it. "Open clip 2's camera to see it, "Save version" keeps it."
  When the clip has a version already, the button is "Update version 2". Somebody who speaks is no longer in the picture: one sentence says so, their words stay.
- **The camera is right, only its sentence is wrong:** `{"camera": 2, "told": "…"}`, nothing else. The camera stays as it is.

## The plan

Leave out what the line doesn't say.

| Word | Values |
|---|---|
| `move` | a ready move: `locked off`, `slow push-in`, `slow pull-back`, `slow zoom in`, `slow zoom out`, `slow pan`, `slow tilt`, `pedestal`, `slider`, `orbit`, `crane up`, `crane down`, `punch-in`, `whip pan`, `crash zoom`, `tracking lateral`, `follow behind`, `front tracking` |
| `who` | the key of whom the move is about, or a thing by its name |
| `from`, `to` | a place: `{who, side, size, height}`. `who` may be `"all"` or a list: everybody in one picture. Over a shoulder: `{"who": "son", "over": "boss"}`. At somebody's side, or through their eyes: `{"beside": "guard"}`. Without `from` it starts where the camera is now; `from` alone stands there and follows them |
| `via` | a place in between, or a list of two |
| `at` | in `from`, `via`, `to`: the camera stands on a mark, `"at": 1` |
| `look` | what it looks at: a mark, a character or a thing |
| `like` | the picture of another camera, `2` for Camera 2; with `"closer": 0.7` the same, nearer |
| `closer` | alone in `to`: goes straight from its start, over 1 back (1.3 a little, 1.8 clearly, 2.5 until they are small), under 1 in |
| `side` | `front`, `three-quarter`, `side`, `behind`; `left`, `right` as the picture shows it; `between` two characters; `corner`, a security camera; `opposite`; `now` |
| `size` | `face`, `CU` (head and shoulders), `MS` (to the waist), `WS` (all of them), `feet` |
| `height` | `floor`, `low`, `eye`, `high`, `overhead` |
| `way` | `around`, `left`, `right`, `straight`, `zoom` (the camera stays), `circle` (all the way round), `half`, `with` (goes along when they walk), `comes` (they come to it) |
| `when` | `[start, end]` in seconds, when the line names a time or a pace. "Quickly" is 1 to 2 s |
| `sudden` | true only for a jolt |
| `hands` | `settle` (handheld), `shaky`, `off` |
| `change` | not together with `look`, `at` or a way: then the end is said with `to`, `{"to": {"closer": 0.6}, "look": 1}`. It changes what the camera does now: `pace` (0.6 slower, 1.6 faster), `reverse`, `other` (the other way round), `start` and `end` with `{closer, higher, round, other, pace}`, `higher` in cm, `round` in degrees |
| `camera` | 1, 2, …, as the user counts them: only when the line names another camera than the selected one, which is `camera` in the job |
| `told` | what the camera does, one English sentence of at most 300 characters. In a list each plan has its own: one in the first counts for the first camera only |
| `note` | one plain sentence, only when something is missing or different |

## Notes on the words

- "Slower", "closer at the end", "a bit higher" are a `change`, not a new plan. "Slower" with no time left starts closer to the end.
- `orbit` goes 40 to 90 degrees round; more is `half` or `circle`.
- **Past several who stand or sit still** (along the stalls, the windows, the doors), in one long shot: `from` the first thing `to` the last one, each with a
  `size`, by the names they have in the list of the 3D. Have they none there (windows that are part of one wall), build the 3D once more first, each of them a
  thing of its own. What is between them passes by itself. Never from one character to the next: between two of them
  nobody is in the picture for a moment, and the plan is refused or only turns on the spot. For the same reason not `slider`, a small slide to the side, and not
  `tracking lateral`, which goes sideways along with somebody who walks.
- "Goes with him": `"way": "with"`. "Follows him from behind": `follow behind`. "We see what he sees": `beside`. A shoulder in the picture: `over`.
- `"all"` doesn't go together with `with`, `comes`, `zoom` and `whip pan`.
- Somebody who lies: `front` is from the feet, `behind` from the head.
- **A mark (1)** on the floor, with "start at, stand at, move to": `at`. On a wall or a thing, or with "look at, show": `look`.
- **Something small** (a spoon) that should fill the picture: `{"to": {"who": "spoon", "size": "face"}}` is as near as the 3D goes, a quarter to half of the
  height. `checks` doesn't say how big it is. Hand it over: `told` says that it fills the picture, and `say` that the 3D stays further away.
- **They only come nearer** and the line names no side: `"side": "now"` in `to`, or the camera goes round to the front.
- "Closer" goes nearer, not a zoom; only where the camera can come no nearer (75 cm), the lens goes on by itself. The picture stays level, unless the line asks for it.

## Lines and their plans

`told` says what the line means, and nothing that only the plan chose:

- "cam goes like behind him then hes face": "The camera starts behind the son and moves around to his face."
- "langsam näher, sie soll groß sein am Ende": "The camera moves slowly closer to Ada until she fills the picture."

The plans, without their `told`:

- "start behind the boss, go around to the son's face": `{"from": {"who": "boss", "side": "behind", "size": "MS"}, "to": {"who": "son", "side": "front", "size": "CU"}, "way": "around"}`
- "over the boss's shoulder, then past it into the son's face": `{"from": {"who": "son", "over": "boss"}, "to": {"who": "son", "size": "face"}}`
- "from the top like a drone, come down to the guard": `{"from": {"who": "guard", "height": "overhead"}, "to": {"who": "guard"}}`
- "all three people, then closer to the boss": `{"from": {"who": "all"}, "to": {"who": "boss", "size": "CU"}}`
- "quick zoom into his eyes": `{"to": {"who": "boss", "size": "face"}, "way": "zoom", "when": [1.5, 2.3]}`
- "one long shot, the camera glides along the market stalls": `{"from": {"who": "orange stall", "size": "WS"}, "to": {"who": "cheese stall", "size": "WS"}}`
- "go with the son and stop at the boss": `{"from": {"who": "son"}, "to": {"who": "boss"}, "way": "with"}`
- "the camera lies on the floor and he comes to it": `{"from": {"who": "son", "height": "floor"}, "way": "comes"}`
- "slower at the end and closer to her face": `{"change": {"end": {"pace": 0.6, "closer": 0.7}}}`
- "slowly straight back until they are small": `{"to": {"closer": 2.5}}`
- "start at (1), move to (2), look at Ada": `{"from": {"at": 1}, "to": {"at": 2}, "look": "ada"}`
- "as in Camera 2, but closer": `{"like": 2, "closer": 0.7}`
- "first the boss, then cut to the son": `[{"from": {"who": "boss", "side": "front", "size": "MS"}}, {"cut": 2, "from": {"who": "son", "side": "front", "size": "CU"}}]`
