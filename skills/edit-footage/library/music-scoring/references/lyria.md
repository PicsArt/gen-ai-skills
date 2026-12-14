# Lyria (`lyria-3-clip`, `lyria-3-pro`, `lyria-3.5`)

Song models with real development, steered by images, with no length or instrumental setting.
Each fact is marked: **seen** (measured on real generations), **listed** (the model's settings
as `picsart_model_params` and the catalog list them), or **unverified** (a vendor guide or an
inference; check it before relying on it).

## Good at

- Full songs that develop over time (listed: `lyria-3-pro` "up to 184 s", `lyria-3.5`
  "full-length songs", `lyria-3-clip` "fast music clips").
- Mood from pictures: up to 10 images in `imageUrls` ("Mood Images") (listed).

## Settings and limits

- `prompt` (required) and `imageUrls` only: no duration, no instrumental switch, no lyrics field
  (listed).
- `lyria-3-clip` returns clips of about 30 s (unverified, vendor guide).
- `lyria-3.5` sings unless the prompt says instrumental (unverified, vendor guide).

## Prompt grammar

- Genre, mood, instruments, tempo, vocals or not, and lyrics, in that order (unverified).
- Sections as time ranges, `[0:00 - 0:07] filtered intro`, or as tags, `[Intro] -> [Verse] ->
  [Chorus]` (unverified, vendor guide).
- "Build to a beat drop at 12 seconds" for a drop; timing is a hint, not sample-accurate
  (unverified).
- Words to sing go in a `Lyrics:` block, backing vocals in brackets; for an instrumental say
  "instrumental, no singing, carried by the synths" in positive words first (unverified).

## Price

Read it with `picsart_preflight` every time. `lyria-3-pro` and `lyria-3.5` were quoted below the
fixed-length model in one run (seen); `lyria-3-clip` was not quoted.

## How it fails

- An "18-second" prompt to `lyria-3-pro` returned 128 s, 118 s and 54 s (seen, three tracks).
- The BPM drifted: 122 asked, 117.45 measured; 128 asked, 117.45 measured (seen).

## An exact length and BPM

Never ask for a short length in the prompt. Generate, measure with scripts/music_fit.py, and cut
a window around the strongest drop: the script's `in` and `out` with the cut's hit points.
`lyria-3-clip` may suit a cut of about 30 s or less (unverified). Say the BPM you want, then fit
the cuts to the BPM measured, not the one asked.
