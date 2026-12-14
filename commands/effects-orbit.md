---
description: "Words or cards circle around you, passing behind you"
argument-hint: "[your video and the words]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: words or cards circle around the person, passing behind and in front of them. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built on `motionPreset:orbit_around`, as the motion-pattern-library skill says: a `half` `far` copy under a cut-out of the person and a `half` `near` copy over it, both circling one layer pinned to the head track as motion-tracking-from-video says, through the clip's framing, trim and speed: a head position at source time t goes at clip time (t - trim in) / speed. Where that cut-out is a paid generation (`picsart_generate`), quote it first.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
