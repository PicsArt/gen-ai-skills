---
description: "Pull back from you into a wall of your reel thumbnails"
argument-hint: "[your video, and your thumbnails or headlines]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: the person's shot pulls back into a wall of their own reel thumbnails or headline cards, still playing in its tile, then cuts back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://media-pullback` template at the frame's size over a solid backdrop of your own, its hero cell the user's video trimmed to that moment and muted, since the video under it already plays the sound; a headline cell is a `scene://ui-card` `scene_ref` in the tile's shape, `imageOpacity: 0`, `textTop: 80`, its text on `title` and `body`, broken to fit the card, never an invented title. One video fills the wall with stills from its other shots, or from moments seconds apart, no two alike side by side.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
