---
description: "A camcorder REC frame with the date over your video"
argument-hint: "[your video, and the date if not today's]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a camcorder viewfinder over the whole video: a blinking REC dot, a battery, the date and a running counter. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `camcorder_hud` look on the video, its `timestamp` the date and time the user gives, else the recording's, else today's (`DEC 11 2026\n4:20 PM`), its `modeText` naming the video's shape (`SP · 9:16`); the `vcr` look instead for an old worn tape.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
