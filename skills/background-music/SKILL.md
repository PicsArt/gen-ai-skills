---
name: background-music
description: Draft, generate and lay an instrumental music bed under a finished video's speech - a five-slot brief read off the video, one generation on a music model from the catalog, and the bed mixed with scripts/music_bed.py so it dips under every spoken line and returns between them, with how to move its levels. Use when a final cut gets music under it, when a brief is redrafted for a steer, or when a laid bed sits too loud or too soft.
user-invocable: false
---

# Music bed

A talking video is often nearly done and still feels dry: no energy between the lines, dead air
at the seams. A bed fixes that, as long as it stays under the voice. Drafting the brief costs
nothing; the generation charges credits.

A video whose music leads it, with little or no speech (an ad, a montage, a slideshow, a motion
piece), is the music-scoring skill's: its drop, beats and ending are fitted to the cut there.

## The brief

**Draft it on the final picture.** A bed scored on a cut that is still changing is scored twice.

Draft the brief from what the video already tells you, in two or three lines, so it can be read
whole before anything is generated.

A brief names five things, and a model guesses whatever is missing:

| Slot | From | Example |
|---|---|---|
| Genre | the transcript's tone, not its topic | warm lo-fi hip-hop |
| Instruments | the genre | mellow Rhodes, upright bass, soft vinyl crackle |
| Tempo and energy | the picture's pace | around 90 BPM, unhurried |
| Mood | what is said, and how | intimate and reflective |
| **Purely instrumental**, in positive words | always | purely instrumental throughout, carried by the instruments above |

End it with what the bed is for: "sits quietly under a speaking voice without competing with it".
`references/prompt-craft.md` has a brief for each kind of video and the mistakes that ruin one.

**Instrumental under speech, always.** Sung words fight the speech for the same ear, and both
become mush. Say it in positive words: a music model can sing a bare negation, so "no vocals" or
"no lyrics" may come back as a voice singing it. Write vocals in only when they were asked for;
they will fight the dialogue.

## Generate it

1. Pick a model from `picsart_model_catalog` with `inputType: "music"` and
   `purpose: "generate"`, and read its fields with `picsart_model_params`. Use its instrumental
   switch when it has one, and leave any `lyrics` field empty: lyrics are what a voice sings, and
   a brief put there is sung. The music-scoring skill's references say how each music model
   holds a length and reads a prompt.
2. Prefer a model with a duration field; choose its next supported duration above 1.1 × the
   video's length, within its limit, and measure the generated track's audible ending before
   laying it. A cue requested at exactly the video's length may fade itself out early. Select
   a continuous window covering the whole cut, asking for a longer cue and trimming it when
   needed; file duration alone is insufficient.
3. Validate the payload with `picsart_preflight`, whose estimate is the bed's price, then call
   `picsart_generate` once.

One generation per brief. A track that misses gets a new brief, with the steer applied to the
slots it touches, and a new generation. Never fire variants hoping one lands.

## Lay it under the speech

Run `python3 scripts/music_bed.py bed.json` on the final scene. Put mixer settings beside
`music`, never inside it; the script rejects misplaced keys with a root-location error:

```json
{
  "scene": "scene.json",
  "transcripts": {"talk": "transcript-talk.json"},
  "music": {"url": "<the bed's hosted URL>", "duration": 32.0},
  "level": 30,
  "duck": 15,
  "floorDb": 6,
  "attack": 0.15,
  "release": 0.6,
  "fadeIn": 0,
  "fadeOut": 0.2,
  "offset": 0,
  "gainDb": 0,
  "ranges": [{"start": 27, "end": 30, "level": 12}]
}
```

Give every spoken source a declared asset id, including a montage clip that initially carries
an inline asset, and key `transcripts` by that id before running the mixer. Nested panels and
bubbles use the parent's id for the same source URL; footage-analysis says how to transcribe it.
An unmuted inline audio/video source without an id is rejected rather than silently left unducked.

`duration` inside `music` is the source track's measured length in seconds. The script adds one
audio layer ending exactly at the composition's duration, with no trim or volume key beyond that
endpoint on the scene clock. A nonzero source `offset` moves the trim on the source clock.
It prints the scene and the stretches it ducked under; apply the added asset and layer through
`picsart_scene_patch`. Where commands cannot run, author that same layer through the patch tool.
That one layer, with every level given here, is an edit to a built scene, not a scene worked out
by hand, so picsart-video-rules's stop for a script that builds the scene does not apply to it.

All mixer settings below are **root keys beside `music`**:

- `level` and `duck`: volume percent, 0–100, between lines and requested under speech.
- `floorDb`: maximum speech attenuation below the bed's own `level`, in dB (default 6).
  The effective speech volume is the greater of `duck` and `level × 10^(-floorDb/20)`.
  Fades and explicit range caps may go below this floor.
- `attack` and `release`: positive seconds to duck before and recover after speech (0.15 and 0.6 by default).
  Speech gaps shorter than 0.8 s stay merged to avoid pumping between words.
- `fadeIn` / `fadeOut`: seconds (defaults 0 / 0.2), so frame 0 has sound and only the final 0.2 s fades.
- `offset`: source seconds into the track, default 0; the remaining track must cover the scene.
- `ranges`: optional `{start, end, level}` caps in scene seconds and volume percent, for an end card
  or sound effect. Overlapping caps and speech take the quietest level, using the same attack/release.
- `gainDb`: gain in dB after the envelope, default 0 (−60 to +60). Quiet source tracks can be
  boosted: the scene supports volume above 100 as gain. This is gain, not automatic normalization;
  measure first and check peaks after boosting to avoid clipping.

- **The speech stays on top.** When the bed competes, lower `level` and `duck` together; never
  raise the speech.
- Analyze the finished mix with `picsart_media_analyze_audio`, compare speech spans with music-only
  spans using its RMS curve, then listen and adjust root-level `level`, `duck` and `gainDb`.
  Aim for gaps between lines at about −30 dBFS or louder while keeping speech clear. Percentages
  are starting values, not a loudness target; dBFS is measured audio level, distinct from `gainDb`.
- **Never drop the speech.** Leave every clip's and voice-over's own sound as it is; the bed goes
  under it.

A different track is a new brief and a new generation, never a silent regeneration.

## One video

The bed goes into the one video, never a music version beside a silent one. **The licence
caveat** travels with it: a generated track's licence is the user's to check before a festival or
a commercial use.

**The bed never blocks the video.** A generation that fails, or a bed that cannot be laid after
one retry, leaves the scene as it was, without music.
