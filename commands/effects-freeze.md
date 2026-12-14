---
description: "Freeze on a moment and label who or what is on screen"
argument-hint: "[your video, the moment and the label]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: the picture freezes for about 2 s and a label with a drawn arrow names who or what is on screen, while the sound plays on. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as a still of the video at that moment (a second copy at `speed: 0`) under a short white flash, on a pause in the speech when there is one; the label a text layer on an opaque rounded rectangle in clear space, both scaled 0 to 1.1 to 1 over 0.3 s, its arrow from `scripts/effect_layers.py arrow` with `--until` the still's end, the tip just off the face; a second label in one video takes its own `--id`.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
