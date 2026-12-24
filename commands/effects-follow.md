---
description: "A Follow button on your name gets tapped"
argument-hint: "[your video, your name and handle]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a profile chip with the person's name and handle slides up and its Follow button is tapped to Following, on the call to follow or at the end. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://follow-button` drawn at its own size (`fit: "none"`): its chip sits at (540, 1672) in the template, so that point is its `anchor`, placed about 70% down the frame, on the chest, never the face, above the app's caption area; its tap comes 1 s in, so it starts 1 s before the word "follow", and at least 1.6 s before the video's end, `exitAt` the time left to the end; the name, handle and `followers` the user's, never invented, `followers` empty when not given; the avatar their picture when given, else their initials.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
