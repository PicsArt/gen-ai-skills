---
description: "A now-playing music card slides in when the song starts"
argument-hint: "[your video, the song and the artist]"
---

Load the `edit-footage` skill first and run its use case, starting from this preset: a music player card with the song's cover, title, artist and a moving progress bar slides in when the music starts. The effect is added to the user's video, kept whole, as the effects job says; a reel or any editing asked for too is a cut, with the effect added at its build. Built from `scene://now-playing-card` drawn at its own size (`fit: "none"`) and scaled to about 0.55: its card is centred at (540, 990) in the template, so that point is its `anchor`, placed beside the person at chest height, never over the face, for about 3 s (`exitAt`); `progressFrom` 0 and `elapsedText` `0:00` at the song's start, `progressTo` the card's seconds over the song's (0 when its length is unknown), `totalText` its length when known, else both time labels empty; the title and artist the user's, never invented; the cover their picture, else a still of the video, never the template's own.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
