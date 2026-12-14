# Writing a prompt for music that leads the cut

A track that leads a video needs structure a bed under speech does not: a held-back intro, a drop
on the hit point, contrast between sections, and an ending under the end card. Each model's own
reference says how it takes these; this page holds what they share. Marked **seen** (on real
generations) or **unverified**.

## The slots

| Slot | Example |
|---|---|
| Genre, era and a scene | late-2010s melodic house, a night drive through a lit city |
| Tempo | 128 BPM |
| Instruments per section | intro: a filtered piano and a soft pad; drop: sidechained bass, four-on-the-floor kick, bright plucks |
| The arrangement as a timeline | 0-6 s held back and filtered; at 7 s the filter opens fully and the beat drops; 12.5 s a lift; 17 s one final hit, then the chord rings out |
| Mix | wide stereo, punchy kick, warm tape saturation |
| Instrumental, in positive words | purely instrumental, carried by the synths |
| The ending | one final hit at L + 1 s, then the chord rings out |

Stay under about 120 words (unverified); past that, detail dilutes the brief.

## Contrast words for a drop

A drop is heard only against what comes before it. "Drop at 7 s" alone came back flat or late
(seen). Say the contrast:

- before: "held back", "half-closed low-pass filter", "just a piano and a soft pad";
- the gap: "a quarter-second of complete silence just before the drop" (seen: a stronger drop);
- after: "the filter fully open", "clearly louder and fuller", "the full beat comes in".

## Ending words

"One final hit, then the chord rings out" places a clean last beat for the end card. A model's
musical end can come seconds before its file ends (seen), so put the ending a second past the cut
and fit the window from the measured end.

## Steers for a music-led cut

Apply the steer to the slots it touches and redraft the whole prompt; never append it.

- "Harder drop": the contrast words only (a darker intro, the silence before, "clearly louder").
- "More emotional": warmer instruments (piano, strings, a vocal-like pad), a minor key, slower
  build; keep the tempo if the cut is built on it.
- "Too electronic": acoustic instruments (live drums, guitar, piano) in the same genre slot.
- "Too cheesy" or "stock music": a narrower genre with an era and a scene, fewer "epic" and
  "uplifting" words, more concrete mix words.
- "Faster": a higher BPM, which moves every beat: the cut is fitted again after it.

## What ruins it

- A song or an artist by name: the model will not reproduce it, and an odd pastiche comes back.
  Describe the qualities instead.
- A bare "no vocals": a model can sing a negation. Say instrumental in positive words, and use the
  model's instrumental switch when it has one.
- A length written in the prompt to a model with no length field: it is ignored (seen).
- Contradictions ("calm but energetic"): pick one.
