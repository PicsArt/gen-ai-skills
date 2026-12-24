---
description: "Show a before and an after, with a line sliding across"
argument-hint: "[your video, and the before if you have one]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a before and an after, with a line sliding across from one to the other. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://before-after-wipe` bootstrapped (`picsart_scene_apply_template`, `mode: "bootstrap"`, `width` and `height` the video's), both image assets set to the video (`type` `video`), layers `before` and `after/image` trimmed to the shot and muted, and placed as a `scene_ref` over the whole video at the shot's start; the whole video keeps the sound. The shot is the part the user names, found from the words and the frames as the effects job finds a moment, with `picsart_media_segment_shots` only when it ends at a shot change; `wipeStart`, `wipeDuration` and `holdDuration` fit inside it (their defaults run 5 s). When both sides are the video, looks come from the user's words: warm and cold an `adjust` `temperature` of about 0.45 and -0.2 (halved for "slightly"), the first named the before; black-and-white against colour `black_white` on the before; raw against graded a `lut` on the after; none named, a `duotone` before; never the same look on both sides. `beforeLabel` and `afterLabel` name the looks (WARM, COLD); `dividerColor` white. A before the user gives replaces the before's asset, used as it is, with no look; a clip is trimmed in its own time (its first seconds, the shot's length). A before video is used only in the wipe, never cut into the video. "Only that part" is a cut of that range with the wipe on it.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
