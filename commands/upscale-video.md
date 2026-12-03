---
description: "Upscale a video: sharper and up to 4K"
argument-hint: "[your video, and how much bigger]"
---

Load the `generate-media` skill first and run its use case, starting from this preset: an upscale of the user's own video, nothing generated in it: picsart_media_probe it, then the upscaler the use case's stage 1 names by its id (topaz-upscale-video, or flux-video-upscale for a clip of at most 20 s and 2K), never the first row of a catalog search; read picsart_model_params, quote it with picsart_preflight and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status. The result is a new copy, the original kept.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
