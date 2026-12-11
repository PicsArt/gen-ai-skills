# Music written to a video (`eleven-video-to-music`, `mirelo-sfx-2.0-video-to-audio`, `kling-v2a`)

Models that take the rendered cut and return a soundtrack that follows it. **None of them has been
measured on a real cut yet: how each one holds the cut's length and whether its music follows the
cuts are unverified.** Before using one, quote it, generate once, and measure the result with
scripts/music_fit.py against the cut before anything is bound to it; say to the user that this is
a first try of the route.

Each fact is marked: **listed** (the model's settings as `picsart_model_params` and the catalog
list them), or **unverified**.

## Good at

- `eleven-video-to-music`: "score a video with a soundtrack written to follow what happens on
  screen" (listed). Once the picture is locked, the score follows the cut instead of the cut
  following the score. The natural first try for an ad whose cut is final (unverified).
- `mirelo-sfx-2.0-video-to-audio`: a soundtrack synced to the video, with an exact `duration`, a
  `seed`, and `preserveSpeech` (listed). It is sold for sound effects and soundscapes; whether it
  makes usable music is unverified.
- `kling-v2a`: "a matching audio track from an uploaded video", for a source of 3-20 s up to
  100 MB (listed).

## Settings and limits

- `eleven-video-to-music`: `videoUrls` (required, the rendered cut), `prompt` (optional, the
  feel) (listed). No length field: the length should follow the video (unverified).
- `mirelo-sfx-2.0-video-to-audio`: `videoUrl` (required), `prompt`, `negativePrompt`,
  `preserveSpeech` (default true), `duration` 1-600 s in steps of 1 (default 10), `count` 1-4
  (**default 2**), `format`, `bitrateKbps`, `seed` (listed). Set `count: 1` and `duration` to the
  cut's length: the default makes two tracks of 10 s.
- `kling-v2a`: `videoUrl` only (listed).

## Prompt grammar

Unverified. Start from the feel in a few words ("driving, romantic, a hit on the logo"), with
instrumental in positive words; the picture carries the timing.

## Price, failure modes, exact length and BPM

All unverified. The BPM is not a setting on any of them: measure it, and fit the cuts to the
measured grid.
