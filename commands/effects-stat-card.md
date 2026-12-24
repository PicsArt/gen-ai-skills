---
description: "A card with a donut chart fills to the share you say"
argument-hint: "[your video, and the share if you don't say it]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a card with a donut chart fills to the share the person says, the figure in its centre and a short label beside it. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://progress-ring`, which is the ring alone, drawn at its own size (`fit: "none"`), with the light card under it and the figure and label over it as layers of your own, low in the frame, never over the face; its `drawDuration` runs from the number to the next word, at least 0.6 s, since a transcript often times a number too short; a number that is not a share is /effects-counter's.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
