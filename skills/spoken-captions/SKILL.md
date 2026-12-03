---
name: spoken-captions
description: Put spoken words on screen from the transcript - word-timed captions on the user's own talking footage, and on a cut reel, captions per clip and a few highlight phrases timed to the words they call out, placed with scripts/reel_text.py. Use when a video is watched muted and its speech must be read, or when a short's key lines should land on screen.
user-invocable: false
---

# Captions

Spoken captions preserve transcript word times; a silent review round or a route without narration
instead uses explicitly estimated script timings from its approved script. **Never
rewrite the word times.** A caption carries only what is said: never a speaker's name the viewer has
not heard, a stage direction or a row label.

## The transcript

1. **Probe before you transcribe.** Check `hasAudio` from `picsart_media_probe` first, and
   skip only when it reports `hasAudio: false`, as the footage-analysis skill says.
2. Transcribe with `picsart_media_transcribe`:
   - generated voice-over: **each generated voice line**; for a generated presenter take,
     transcribe the take whose audio actually plays, so captions follow that take's timing.
   - the user's own footage: each source once, as the footage-analysis skill says. Reuse that
     transcript; never transcribe a cut.

Supply the script as `text` to `picsart_media_transcribe` only when the speech follows it and
it fits the limit: 800 JSON-encoded UTF-8 bytes, including quotes and escapes. For a longer
script, supply only the bounded spoken line that matches the clip, or omit `text`.
When the spoken words differ, omit `text`. Keep the recognized words and measured times, and
correct only spelling, especially brands such as Picsart. Never add unspoken words.
Script alignment can estimate word times by letter count when word counts differ or word times
are missing. Those times are estimated, not measured.

The tool's `notes` name any segment it returned without word times. Caption that segment as one
block over its own start and end; it cannot carry a highlight.

Per-word timing offsets (a word's start shifted by a lead, a stagger between words) are numbers to compute, not guess: the `computing-values` recipe.

## Captions on a voice-over

Place each line as a `captions` layer through `picsart_scene_patch`:
`content: { kind: "captions", transcript, timeOffset }`, where `transcript` is the tool's
words and their times, regrouped into captions of 2–4 words, breaking earlier at a sentence or
pause; `timeOffset` is the line's start in the video. Keep a segment without word times intact.

The caption preset supplies its resting position; `offset` shifts that position, so verify the
rendered caption bounds before placing it in the layout's reserved band. Keep captions in a dark
band, never over a panel or the focus point.

**Readable over any picture, and the spoken word lit.** A caption crosses moving footage, so give
its style an outline and light the word being spoken:

```json
"style": {
  "effects": [{"id": "stroke", "params": {"width": "<px>", "color": "<outline colour>"}}],
  "decorations": [{"target": "highlighted", "place": "text", "color": "<highlight colour>"}]
}
```

Read the effect's id and params from `picsart_scene_capabilities` (`effects`) rather than
from here; this shape passed `picsart_scene_validate` on 2026-10-05. One highlight colour
for the whole video, the brand's when it has one.

## Words on a cut reel

A reel cut from the user's footage plays each source in pieces, so its words are placed from the
scene the user approved, with `python3 scripts/reel_text.py words.json`:

```json
{
  "scene": "scene.json",
  "transcripts": {"talk": "transcript-talk.json"},
  "captions": {"style": {"font": {"size": 64}, "offset": [0, 440]}},
  "highlights": [
    {"clip": 0, "say": "revenue tripled", "text": "Revenue tripled"},
    {"clip": 4, "say": "nobody tells you this"}
  ]
}
```

`transcripts` maps each spoken source's asset id to its transcript (its file, where you run
commands). The script builds the words into the scene: where you cannot run commands, stop as
picsart-video-rules says for a script that builds the scene. Ask for `captions`,
`highlights` or both. The script reads each clip's place on the reel and its trim from the scene,
so a clip the user retrimmed in the editor is read as they left it, and it prints the scene with
the new layers on top. A phrase it had to cut short comes back in `notes`.

- **Captions** become one `captions` layer per spoken clip, open while that clip plays its
  source, with the source's transcript as returned. A clip held past its `trim.out` freezes on its
  last frame, so its captions close where the trim ends. The reel ends at the composition's
  `duration`, or with none at the track layer's: captions stop there. A photo, a `muted` clip, a
  shot without a transcript or a clip past the reel's end gets none, and a highlight on a muted
  clip or one past the end is refused.
- **Highlights** all go on one `captions` layer, one segment per phrase, each on a pill the
  renderer fits to the measured words. Give `highlightStyle` to change the look; the font follows
  the scene-building-basics skill.

### Word cards and the hook (a reference's format)

When the record's `format` sets the captions as word cards, or a hook card, ask the script for
them instead of `captions`:

```json
{
  "scene": "scene.json",
  "transcripts": {"talk": "transcript-talk.json"},
  "cards": {"words": 3, "seam": 960, "style": {"font": {"family": "bebas-neue-regular", "size": 100}}},
  "hook": {"lines": ["HE'S PARALYZED.", "AND HE WON."], "box": "#C8161D", "size": 96,
           "seam": 960, "gap": 70, "length": 3.2}
}
```

- **Cards**: one `captions` layer of 1 to 3 words each (`words`), a card closing early on a word
  ending in `. , ? !`. The words keep their spoken times; each card holds toward the next, so they
  never blink. `seam` puts the cards on the seam of a split. On a split, the words come from the
  track with the sound (the top one); the muted bottom track is never read. A segment without
  word times is one card over its own span, and the last card stops where the speech does, never
  over the end card.
- **Hook**: a colour box that hugs the lines (`hook-box`) and the lines on it (`hook-text`), from
  the reel's start for `length` seconds, the box's bottom `gap` px above the seam. The lines are
  the ones the map approved, never written here. More than three lines, or a line over 22
  characters, comes back in `notes`.

The style, the box colour, the size and the length come from the format, never from taste.

### Choosing highlights

Highlights are a few lines worth reading, not subtitles.

- **2–4 per reel, 2–6 words each, verbatim from the transcript.** `say` is what was said;
  `text` may drop a filler word or fix its case, never change what it says.
- Pick the hook, the number, the rehook (the turn near the middle, as the retention-hooks skill names
  it) and the payoff: the words a viewer should remember. Skip
  greetings, filler and anything already said on screen.
- **Draft them before you place them:** each phrase with its clip, so the use case can offer
  them. The reel is complete without them.
- One at a time. The script holds each from its first word to half a second past its last,
  1.5–3 s, and never past its clip or into the next phrase.
- **Big, high-contrast, inside the platform's safe band and off the face.** The use case names
  the band. With captions on too, keep the two in different bands.

### The muted round and the context line

A short cut from talking footage must work with the sound off:

- **The question by 3 s, muted.** Read the frames of the first 3 s with only the words on screen
  (the hook line, the captions, the highlights): a viewer must be able to say what they are
  waiting to find out. When they cannot, the hook line is missing or says too little.
- **One context line for a stranger.** A clip of someone the viewer does not know carries one
  line for the first 3 s saying who is speaking in a way that makes the claim worth hearing ("ran
  emergency rooms for 20 years"). Take it from the source (its title, its description, what the
  speaker says about themselves), never invented. Skip it when the speaker is the user's own
  channel and its viewers know them.
- **Names and terms are right.** Check every name and term in the captions against the source's
  title and description, so no misheard name reaches the screen.

Check the result as the quality-review skill says, with a frame at each phrase's `start`.
