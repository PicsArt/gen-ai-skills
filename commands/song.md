---
description: "Make a song with lyrics and vocals, or an instrumental, from your idea"
argument-hint: "[your idea, a style or mood, your lyrics if you have them]"
---

Load the `generate-media` skill first and run its use case, starting from this preset: one new song from the user's idea, sung unless they ask for an instrumental: ask only what they have not said of the style, the mood, the length, vocals or instrumental, and the language. Write the brief and pick the model as the music-scoring skill's references/prompt-grammar.md and its route (stage 3, the references it names) say, reading picsart_model_catalog with inputType music and then picsart_model_params, the model taken by its id, never the first row and never one marked preview. A song has no cut to fit, so take the length the user asked for as it is, with none of the route's padding for a video cut: set the duration to that length, or to the nearest step at or above it when the model has only steps, and when that step is longer than asked, say so in the quote; when the model takes no duration at all, say in the quote that its length can't be set. For a sung song write the lyrics (verse and chorus, in their language) and show them for the user's OK before any paid call, or take the user's own lyrics word for word; the words go only where the model's lyrics field takes them. Never imitate a named real artist's voice or reproduce existing lyrics: a request in the style of a named artist becomes genre, mood and instrument words. Quote it with picsart_preflight and get the go-ahead as the use case's SPEND says, then picsart_generate and follow the job with picsart_job_status, and give the downloadUrl. A song the user already has cannot be edited here: say so, and offer a new take.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
