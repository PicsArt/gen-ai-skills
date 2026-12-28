---
description: "A hand-drawn line lights up around you or an object"
argument-hint: "[your video, who or what to outline, and when]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a thick hand-drawn line appears round a person or an object and wobbles, then goes. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as three copies of its cut-out, made as the motion-pattern-library skill's "Anything behind the person" reference says under "A look on the cut-out"; where that cut-out is a paid generation (`picsart_generate`), quote it first. From the bottom: one with a 30 px `stroke` in the colour the user names, else a bright one that stands out from the background, one with a 16 px white `stroke`, and a clean one on top. The two lines wobble with `turbulent_displace` (`amount` 24 and 12, `size` 90, `complexity` 2), `evolution` the expression `return math.floor(time*8)*70`, plus 40 on the white one.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
