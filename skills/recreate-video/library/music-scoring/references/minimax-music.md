# MiniMax Music (`minimax-music-v2`, `minimax-music-v3`)

Song models with a separate lyrics field. Each fact is marked: **seen** (measured on real
generations), **listed** (the model's settings as `picsart_model_params` lists them), or
**unverified** (a vendor guide or an inference; check it before relying on it).

## Good at

- Songs with sung words: the style goes in `prompt`, the words in `lyricsPrompt` (listed).
- `lyricsOptimizer` seems to write lyrics from the prompt's theme (unverified, read from the
  field's name only).

## Settings and limits

- `prompt` (required), `lyricsPrompt`, `lyricsOptimizer`, `isInstrumental`; `sampleRate` up to
  44100; `bitrate` up to 256000; `format` mp3, wav or pcm (listed).
- No duration field: the length is the model's (listed). How long a track comes back is
  unverified.

## Prompt grammar

- A short style line in `prompt`: genre, BPM, key, mood, instruments, mix.
- The structure goes in the lyrics as section tags, `[Verse]`, `[Chorus]` (unverified).
- **Never put the brief in `lyricsPrompt`**: whatever is there is sung. For an instrumental, set
  `isInstrumental: true` and leave `lyricsPrompt` empty.

## Price

Read it with `picsart_preflight` every time. `minimax-music-v3` was quoted like the fixed-length
model in one run (seen); `minimax-music-v2` was not quoted.

## How it fails

Not measured: the two tracks made in one run were never fetched or heard. Its length, its BPM
accuracy and how reliably `isInstrumental` holds are all unverified.

## An exact length and BPM

Unknown. Measure the track with scripts/music_fit.py and cut a window, as for a song from the
Lyria models.
