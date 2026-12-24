---
description: "Loading dots turn into a done check when you say it's done"
argument-hint: "[your video, and the word if you don't say done]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: three loading dots in a dark pill turn into a done check as the person says it is done. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://ui-chat-typing` with `style: "dots"` until that word, then `scene://success-check` in the same place, its `haloColor` opaque, both drawn at their own size (`fit: "none"`) over one dark pill you draw under them (a rounded rectangle, about 300 by 150 on a 1080-wide frame) on the chest, never the face.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
