---
description: "The room goes dark on your cue and one word glows"
argument-hint: "[your video, the cue and the word]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: on the cue ("kill the lights", or the word the user names) the room goes dark at once and one big glowing word shows in clear space, never over the face, until the lights come back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from an `adjust` effect on the video keyed in two frames to exposure -2, brightness -0.2 and saturation -0.6 and back, never darker, so the person stays visible; the word is a text layer with the `glow` effect.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
