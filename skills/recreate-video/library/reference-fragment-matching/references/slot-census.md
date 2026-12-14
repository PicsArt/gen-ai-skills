# The slot census

The fragment census lists elements. These are the things one recreation of a talking reel missed in
its first draft, each cleared by every per-fragment check. Record each one per slot, per insert and
per seam in the fragment plan, before measuring, and look for each in the whole-clip comparison
(`references/whole-clip-diff.md`).

| What | Record | Build it as |
|---|---|---|
| **The action in an insert** | what happens in it (hands filing a nail, a pour, a swipe), how fast, and where the eye goes | an insert that shows the same kind of action at the same energy. A texture or a still pattern in a slot where the reference shows hands at work reads as filler |
| **Anything behind the person** | text, a sticker or a shape that the person moves in front of | a cut-out of the person laid over it, never the layer drawn on top of the person: see below |
| **Camera inside a slot** | a pull-back, a punch-in, a drift: start and end scale, start and end time | keyframes from the measured beat, as for any rigid move |
| **Each seam** | a cut, or the transition and how it moves: a torn-paper wipe, a glitch, a ring that opens | the closest transition `picsart_scene_capabilities` lists under `transitions`, or a mask drawn over the seam; a plain cut is never the stand-in for a moving seam |
| **How captions appear** | letter by letter, word by word, or all at once; where they sit; glow, outline, box | letter by letter: a character reveal from `picsart_scene_capabilities`'s `textAnimations` (`textAnimation:typewriter`, `fade_in_chars`); word by word: a `captions` layer on the transcript's word times; all at once: the whole line on its measured first frame, with no entrance. Never a whole-layer entrance from `motionPresets`. The style from its `captions` section |
| **What stickers are made of** | torn paper, tape, a hand drawing, a flat vector, a photo cut-out | art in that material. A flat vector where the reference has torn paper reads as a different video |
| **Screens of an app** | what the screen shows and that it matches the video's topic | the user's own content inside the screen, at the reference's tilt (layer `rotationX`/`rotationY` under the composition camera) |
| **The end card** | how it enters, holds and leaves | measured like any fragment: a still that cuts in only where the reference cuts to one |

Say in the fragment plan which of these the reference has, so the user sees them before any
building starts.

**Behind the person.** The layer goes between the footage and a cut-out of the person: a clip of the
person alone with a transparent background, on the footage's trim and timing, and with the footage
layer's crop and framing, its scale and position keyframes included, so a punch-in moves both as one.
Make it on the cut-out route of the motion-pattern-library skill (Anything behind the person).
Otherwise the cut-out is the user's own, sent with `picsart_drive_upload_ask` (`accept: 'video'`).
With none, say the layer cannot go behind the person here, and place it clear of them.

## When the pieces are generated

- **An insert is prompted with its recorded action**: the hands, the object, the motion and its
  speed, framed as the reference frames it. Several short inserts in one style can go in one
  multi-shot generation on a model that takes several shots in one prompt, which is cheaper than
  one take each.
- **A sticker in a material** is generated on an image model with a transparent background
  (`picsart_model_params` names the field), its material named in the prompt.
- Every generated piece is quoted with the rest of stage 1c or 1d's spend, as picsart-video-rules
  says.
