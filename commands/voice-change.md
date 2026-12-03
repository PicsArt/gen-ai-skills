---
description: "Change the voice in your recording, the words and timing kept"
argument-hint: "[your voice recording, and the voice you want]"
---

Load the `generate-media` skill first and run its use case, starting from this preset: a voice change of the user's own voice recording, with the voice-changer model the use case's stage 1 names by its id (English or multilingual, by the language spoken): the recording as audioUrl and a voiceId picsart_model_params lists, in extra; offer a few of its voices when the user has not picked one. Before any paid call, ask once whether the voice in the recording is the user's own or belongs to someone who agreed to it; on a no, make nothing and say so briefly. Quote it and get the go-ahead as the use case's SPEND says, then give the new audio as returned.

Anything the user says below wins over the preset. Ask only for what is still missing.

The user's request: $ARGUMENTS
