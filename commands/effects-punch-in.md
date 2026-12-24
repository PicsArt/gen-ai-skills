---
description: "The shot snaps in close on the word you stress"
argument-hint: "[your video, and the word if you don't say it]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: the shot snaps in close on the word the person stresses, holds to the end of that sentence, then cuts back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as keys on the video's own `scale`, from its framed scale (1 when shown whole, larger when reframed) to about 1.2 times that in 0.1 s on the word, its `anchor` the face's point in the video's own pixels, taken again for each zoom, and its `position` where that face sits in the frame now (a clip inside a track takes both from the clip's own pixels and its place in the track), so the framing holds and the face stays put, held, then back to the framed scale in one frame at the sentence's end; never so close that the head leaves the frame. Two or three in a video at most, never on back-to-back sentences.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
