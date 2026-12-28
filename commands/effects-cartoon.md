---
description: "You or an object turn into a drawing, the rest stays real"
argument-hint: "[your video, who or what to draw, and when]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a person or an object turns into a comic drawing with a white sticker edge while the rest stays real, then turns back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as two copies of its cut-out, made as the motion-pattern-library skill's "Anything behind the person" reference says under "A look on the cut-out"; where that cut-out is a paid generation (`picsart_generate`), quote it first. The lower one is the edge: a 22 px white `stroke` and a soft `drop_shadow`. The upper one is the drawing: `watercolor` (`lines` 80, `brightness` 85, `contrast` 60), after an `adjust` `exposure` of about 0.7 when the footage is dark. Never a generated redraw, which would change the face.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
