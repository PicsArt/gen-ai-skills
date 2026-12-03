---
description: "Make your photo move like a reference video"
argument-hint: "[your photo, and the video whose motion to copy]"
---

Load the `generate-media` skill first and run its use case, starting from this preset: a motion copy: the person in the user's photo (upper body in frame) moving as the reference video moves, with the motion-control model the use case's stage 1 names by its id: the photo in imageUrls, the reference as videoUrl, its length from picsart_media_probe. Before any paid call, ask once whether the person in the photo is the user's own or belongs to someone who agreed to it; on a no, make nothing and say so briefly. Quote it and get the go-ahead as the use case's SPEND says. Putting someone into the user's own video, its place and camera kept, is /recast-video instead.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
