---
description: "A question, then your products flash by on the beat"
argument-hint: "[your video, the question and the photos]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a question sits on the video, then the user's photos fill the frame one after another, one per beat, and it cuts back to the video. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built over the video, its sound playing on: the question for about 2 s, big and white with a black stroke, never over the face, then each photo full frame, `fit` cover, from one beat to the next, `scale` 1.08 to 1 in its first 0.25 s; key times count from the scene's start, not the layer's. Beats come from `picsart_media_analyze_audio`, every second one when they are under 0.4 s apart; 0.5 s a photo only when no beat is found; fewer photos when the video is short, so it ends on the video. The question and the photos are the user's, never invented.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
