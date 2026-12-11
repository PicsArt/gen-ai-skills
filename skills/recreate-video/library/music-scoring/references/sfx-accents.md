# Sound-effect accents (`elevenlabs-sfx`, `kling-t2a`, `mirelo-sfx-2.0-text-to-audio`)

When a track's drop is soft or a little off, a short sound effect lands the hit exactly, for less
than a new track. Each fact is marked: **listed** (the model's settings as `picsart_model_params`
lists them), or **unverified**.

## Which accent

| The miss | The accent | Where it goes |
|---|---|---|
| A soft or gradual drop | a riser ending on the hit, then an impact on it | the riser ends on the hit point; the impact starts on it |
| A drop a little late or early | an impact (a boom, a hit, a whoosh-stop) | on the hit point; the music stays where it measures |
| A short ending | a reversed swell into a held impact, or the impact's own tail | the final hit, ringing out under the end card |
| A cut that needs weight | a whoosh | ending on the cut |

## Models

- `elevenlabs-sfx`: `prompt`, `duration` 0.5-30 s in steps of 0.5 (listed). Set the duration
  to the accent, so its end can be placed exactly.
- `kling-t2a`: `prompt`, `duration` 3-10 s (listed).
- `mirelo-sfx-2.0-text-to-audio`: `prompt`, `negativePrompt`, `duration` 1-600 s, `count` 1-4
  (**default 2**), `seed` (listed). Set `count: 1`.

## Prompts

"A short riser ending in a hard impact, 1.5 seconds, no music" (unverified). Name the sound, its
length and where it peaks; say "no music" so it does not bring a melody of its own.

## Laying it

Each accent is its own `audio` layer, with an explicit duration, placed so its peak or its end
sits on the hit point (measure it with `picsart_media_analyze_audio` onsets, or by ear), at a
level under the music's peak. Quote each accent before generating it, like any generation.
