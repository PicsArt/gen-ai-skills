# ElevenLabs Music (`elevenlabs-music-v2`)

The music model that holds an exact file length. Each fact is marked: **seen** (measured on real
generations), **listed** (the model's settings as `picsart_model_params` lists them), or
**unverified** (a vendor guide or an inference; check it before relying on it).

## Good at

- An exact file length, from its `duration` field (listed).
- Reliable instrumentals with `isInstrumental: true` (seen).
- Holding the BPM it is given: 128 asked, 129.2 measured, within the estimator's bins (seen).

## Settings and limits

- `prompt` (required); `duration`, one of 10, 20, 30, 60, 120, 180, 300 or 600 seconds,
  default 30; `isInstrumental`, default false (listed).
- No lyrics field: words to sing go in the prompt, and a brief with no instrumental line may come
  back sung (unverified).

## Prompt grammar

- Narrate the arrangement in order: "start with just a filtered piano", "after four bars the kick
  comes in", "at 7 seconds the filter opens fully and the full beat drops" (unverified, vendor
  guide).
- Studio words help: sidechained, close-mic'd, tape saturation, plate reverb (unverified).
- Mark silences explicitly: "a quarter-second of complete silence just before the drop" made the
  drop stand out more than without it (seen, one track).
- Say "instrumental only" and set `isInstrumental`. What is left unsaid comes back average.

## Price

Read it with `picsart_preflight` every time. In one run a 20 s track cost more than a full song
from the Lyria models (seen); whether the price grows with `duration` is unverified.

## How it fails

- A loud, flat master with no contrast between sections, though the prompt asked for a drop
  (seen).
- "Drop at exactly 7 s" landed at 8.0 s, at no clear point, or as a gradual open from 7.5 s
  (seen, three tracks).
- The music ends 4-5 s before the file does: a 20 s file held music to about 15-16 s (seen, two
  tracks).

## An exact length and BPM

Ask `duration` for the step at or above about 1.3 × the cut's length (30 for an 18 s cut), place
the ending in the prompt at the cut's length + 1 s, then cut the window from the measured drop
and ending with scripts/music_fit.py. The 1.3 factor is unverified: it comes from the short
endings above.
