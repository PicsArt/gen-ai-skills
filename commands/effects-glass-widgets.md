---
description: "See-through glass cards with your points pop up beside you"
argument-hint: "[your video and what the cards say]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: see-through glass cards with the user's points pop up beside the person. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Each card is a `color` layer (`#ffffff00`, `size` the card's) with the `frosted_glass` look (`blur` 30, `tint` `#101828`, `tintOpacity` 0.45, `cornerRadius` 36) and white text centred over it, both `timeMode: "layer"`, rising 80 px as they fade in at the second of their point. Cards sit in clear space beside or below the person, inside the frame, never over the face. Never the `scene://glass-widgets` template: its backdrop hides the video.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
