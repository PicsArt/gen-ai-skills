---
description: "Make a video with sound with Picsart Firegoat 1.0, up to 15 seconds"
argument-hint: "[your video idea, and a frame or references if you have them]"
---

Load the `generate-media` skill first and run its use case, starting from this preset: one new video with sound, made with Picsart Firegoat 1.0, Picsart's own video model: the model is picsart-video-firegoat, taken by its id, never the first row of a catalog search; picsart-video-firegoat-turbo only when the user asks for Turbo, or for a faster or cheaper take. Never switch to another model without asking. Ask only what they have not said of the idea, the length (5 to 15 seconds), the resolution (up to 1080p), the aspect ratio, and whether they have a first frame, a last frame, or reference images, clips or voices; get those as URLs as the use case's stage 2 says. Read picsart_model_params first and set only what it lists: a frame and references never go in as separate modes of one request: with no references, a first frame is startFrame and a last one endFrame; with any reference, leave both empty and put the first frame first in imageUrls, named in the prompt as IMAGE 1 - START FRAME, a last frame after it, named as the END FRAME (one picture used for both goes in once, named as both), and the other references in imageUrls, videoUrls and audioUrls. If a frame or reference shows a real person or carries their voice, ask once before any paid call whether it is the user or someone who agreed to it, never assumed (in unattended pace written to openDecisions as blocking, stopping before the paid call); on a no make nothing with it and say so briefly. Show the final prompt, quote it with picsart_preflight for the chosen settings, a zero estimate said as it is, and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
