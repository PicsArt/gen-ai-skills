---
name: background-music
description: Draft, generate and lay an instrumental music bed under a finished video's speech - a five-slot brief read off the video, one generation on a music model from the catalog, and the bed mixed with scripts/music_bed.py so it dips under every spoken line and returns between them, with how to move its levels. Use when a final cut gets music under it, when a brief is redrafted for a steer, or when a laid bed sits too loud or too soft.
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
"no lyrics" may come back as a voice singing it.

**Voices in the music go in the gaps.** When voices in the music are wanted, the bed itself stays
instrumental, and the voices come as sound effects or vocal chops (short sung or shouted fragments
with no words to follow) laid in the gaps between lines only, never under speech. Each is generated
and laid as an accent is in the music-scoring skill's `references/sfx-accents.md`, ending before
the next line starts. A gap shorter than the model's shortest duration still takes one: generate at
that shortest duration and trim the layer to the gap; a gap too short to hold an audible accent gets
none.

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
  In a pause shorter than the two together, both shorten to fit it, so the bed still comes back there.
- `mergeGap`: seconds (default 0.8); speech gaps shorter than it stay merged, so the bed does not
  pump between words.
- `fadeIn` / `fadeOut`: seconds (defaults 0 / 0.2), so frame 0 has sound and only the final 0.2 s fades.
- `offset`: source seconds into the track, default 0; the remaining track must cover the scene.
- `ranges`: optional `{start, end, level}` caps in scene seconds and volume percent, for an end card
  or sound effect. Overlapping caps and speech take the quietest level, using the same attack/release.
- `gainDb`: gain in dB after the envelope, default 0 (−60 to +60). Quiet source tracks can be
  boosted: the scene supports volume above 100 as gain. This is gain, not automatic normalization;
  measure first and check peaks after boosting to avoid clipping.

**Match a reference's dip.** When the video copies a reference that has music under speech, set
the dip from the reference, not from the defaults. A reference that keeps its music audible under
the voice sounds empty when the bed drops away there. Measure it before laying the bed:

1. Transcribe the reference (`picsart_media_transcribe`) for its speech spans, and run
   `picsart_media_analyze_audio` on it for its RMS curve. Measure only the part of the reference
   the video keeps (the chosen excerpt or fragments), never the whole reference.
2. Between lines, the curve is the music alone: take its median there, in dBFS, over gaps of
   0.8 s or longer only, and only from the gap's middle: from `release` (0.6 s) after a line ends
   to `attack` (0.15 s) before the next starts, so the ramps are not in it. Leave out every frame
   where a sound effect or vocal accent plays (its onset in the curve, or a census entry); a gap
   with nothing left counts as none.
3. Under speech, the music shows in the quiet frames between words: take the curve's low tenth
   (10th percentile) inside the speech spans.
4. The dip is the difference, in dB. Set `floorDb` to it, and `duck` to `level × 10^(-dip/20)`.
   A dip under 2 dB (the check's own tolerance), or a negative one (speech still in the low
   tenth), means the reference does not duck: set `duck` equal to `level` and `floorDb` to 0.
   Any larger dip is kept as measured.
5. Pauses shorter than 0.8 s: where the reference's music comes back up in them (their level
   within about 2 dB of the median in step 2), set `mergeGap` just under the shortest such pause,
   so the bed returns there too; otherwise keep the default.
6. A reference with no gap of 0.8 s or longer has no music-only stretch to measure: keep the
   mixer's defaults, and compare the finished mix with the reference by ear.

Measure the finished mix the same way, over the same window and with the same frames left out,
and check the short pauses of step 5 too; its dip within about 2 dB of the reference's passes.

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

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `footage-analysis`: `../../../edit-footage/library/footage-analysis/GUIDE.md`
- `music-scoring`: `../../../animate-design/library/music-scoring/GUIDE.md`
