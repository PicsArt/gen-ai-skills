---
description: "One transition style on every cut of your video"
argument-hint: "[your video or clips, and a style]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: one transition style on the cuts of a video, or between clips joined in the user's order. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built as one `track`: the clips back to back, a single video split at its own cuts with nothing removed: each edge between two `hold` fragments of `picsart_media_segment_shots` (a `transition` fragment is fast motion inside a shot), confirmed on `picsart_media_video_stills`, which also show any cut it missed, its sound one whole `audio` layer under muted clips; separate clips keep their own sound. Each cut is an entry in the track's `transitions`: `between` (0 is the first cut), `id`, `duration`, and `params` as `picsart_scene_capabilities` lists them for `transition:<id>`. Styles: clean `slide`, `crossfade`, `blur_dissolve`; punchy `zoom_through`, `elastic_push`, `flash_cut`; paper `design_postcard_rip`, `cross_tear`, `page_curl`; glitch and retro `glitch_cut`, `design_film_advance`, `light_leak_burst`; playful `scribble`, `manga_page`, `card_flip`; shapes `iris`, `clock_wipe`. With no style named, suggest one that suits the footage in the job's one question. Keep one transition throughout, a second only at the biggest change; colours come from the user or the footage. 0.5 s each, up to 0.8 s for paper, film, light leak and playful ones; the picture holds still meanwhile, so shorter on a clip under 1.5 s. A video with no cuts has no place for one: say so and ask for clips. Check a frame in the middle of every transition.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
