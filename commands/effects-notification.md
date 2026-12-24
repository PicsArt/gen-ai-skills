---
description: "A phone notification drops in on the key word"
argument-hint: "[your video and what the notification says]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a phone notification drops in on the word it is about. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from the `scene://notification-banner` template above the head, or `scene://notification-stack` for several, its `background` clear and its cards low in the frame, under the face; drawn at its own size (`fit: "none"`), the layer scaled up until the message reads on a phone.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
