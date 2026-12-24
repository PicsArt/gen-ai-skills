---
description: "Zoom through your photos, each one inside the last"
argument-hint: "[your video, the photos and when]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: the picture zooms into a photo inside it, then into the next photo inside that one, and lands back on the video. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built full frame over the video, its sound playing on, about 1.25 s a photo: a still of the video (`speed: 0`), the user's 2 to 4 photos, or stills of the video when none are given, and last a still of the video at the time the effect ends, so it cuts back unseen. Each picture sits in the one before at scale `r` (about 0.26) as a white-bordered print centred at `h` in clear space, never over the face. For each zoom, with `c` the frame's centre and one easing on every layer, the outer picture's `scale` goes 1 to 1/r and its `position` c to c+(c-h)/r, while the inner's go r to 1 and h to c, and the picture after it, already showing, r² to r and h+r(h-c) to h; key times count from the scene's start, not the layer's.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
