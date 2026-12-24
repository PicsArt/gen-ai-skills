---
description: "A camcorder REC frame with the date over your video"
argument-hint: "[your video, and the date if not today's]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a camcorder viewfinder over the whole video: a blinking REC dot, a battery, the date and a running counter. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `camcorder_hud` look, which fills the composition it sits in: write it in the `looks` of an empty composition layer (`picsart_scene_apply_preset` refuses one) inside a smaller composition over the video, with `fit: "none"`, set in to clear the app's controls (on 1080x1920, 920 by 1400 centred at (540, 880)), that outer one with a `drop_shadow` so the text reads on bright footage; its `timestamp` the date and time the user gives, else the recording's, else today's, as `MON DD YYYY\nH:MM AM`, its `modeText` naming the video's shape (`SP · 9:16`); the `vcr` look instead for an old worn tape.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
