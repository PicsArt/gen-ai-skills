---
description: "You turn into a black-and-white paper cut-out"
argument-hint: "[your video and when]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: the person turns into a black-and-white paper cut-out with a torn white edge while the background stays in colour, then turns back. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as two copies of their cut-out, made as the motion-pattern-library skill's "Anything behind the person" reference says under "A look on the cut-out"; where that cut-out is a paid generation (`picsart_generate`), quote it first. The lower one is the paper: a 34 px white `stroke`, `fill` `#f7f4ee`, `roughen_edges` (`border` 22, `scale` 40, `complexity` 4) and a soft `drop_shadow`. The upper one is the person: `adjust` `saturation` -1, `contrast` 0.25; on a dark subject `contrast` 0.05, `exposure` about 0.7.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
