---
description: "Dims everything except what you point at"
argument-hint: "[your video and what to point at]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: everything dims except what the person points at or talks about. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `spotlight` look on the video, `toX` and `toY` equal to `x` and `y` unless it moves on to a second thing; never the `circle_pointer` look, whose corner chip counts down the seconds.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
