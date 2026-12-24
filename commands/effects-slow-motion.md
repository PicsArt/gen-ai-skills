---
description: "One moment drops into slow motion, then catches up"
argument-hint: "[your video and the moment]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: one moment plays in slow motion, then speeds up to catch the video again, while the sound plays on. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as muted copies of the video over the moment: at `speed` 0.5 for 2 s, then at 2 for 1 s, each `trim` going on where the last ended, so the 3 s cover 3 s of the video and it rejoins in sync; when the shot ends sooner, both parts shorten, the slow one always twice as long as the fast; never slower than 0.5 unless the video is 50 fps or more, since the motion turns choppy. On an action, a turn or a look with no speech under it, since lips would leave the voice, and never across a shot change.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
