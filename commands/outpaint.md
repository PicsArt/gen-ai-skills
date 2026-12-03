---
description: "Extend a picture or a video to a new aspect ratio"
argument-hint: "[your picture or video, and the new aspect ratio]"
---

Load the `generate-media` skill first and run its use case, starting from this preset: an outpaint of the user's own picture or video to the aspect ratio they name (ask for it when they have not): a video with the video outpaint model the use case's stage 1 names by its id, its length from picsart_media_probe; a picture with the image model, the picture first in imageUrls. The prompt says what fills the new edges and keeps the original as it is; check that it came back unchanged and say so if it did not. Quote it and get the go-ahead as the use case's SPEND says.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
