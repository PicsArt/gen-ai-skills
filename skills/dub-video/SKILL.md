---
name: dub-video
description: Dub the user's own video into one or more other languages - their words translated and spoken in a voice close to theirs, lips matched when wanted. Use for "dub my video into Spanish" or a localized version. Not for a new actor re-performing it (recreate-video), audio with no picture (generate-media), subtitles (spoken-captions), a new voice-over from a script (voice-over-generation), or the same words in another voice (generate-media).
metadata:
  uses: spoken-captions
  optional: spoken-captions
  title: Dub a video
  short-description: Your video in other languages, in your voice, on your timing
  argument-hint: '[your video, and the languages]'
  starter-prompt: Dub my video into another language.
---

**Short commands.** When the first word of the user's message is exactly `/dub` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Dub a video

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "dub-video"`: the answer leads with what this job reads and names the rest in one line.

Read picsart-video-rules first. One job: the user's own video, its speech spoken again in each
language they name, delivered as one finished video per language. The picture stays theirs, the
background sound stays theirs, and the new voice keeps their pauses.

| Stage | Gate | Skills |
|---|---|---|
| 1. The video, the languages, the route and the voice | ASK | — |
| 2. What is said, and who says it | ASK | — |
| 3. The new lines | SHOW | — |
| 4. The quote | ASK, SPEND | — |
| 5. Voice and background apart | — | — |
| 6. The new voice, per language | SPEND | — |
| 7. Lips (when chosen) | SPEND, ASK | — |
| 8. The dubbed video | REVIEW | spoken-captions |
| 9. Check and deliver | DELIVER | — |

## The consent gate

Every paid call of this use case passes this one gate first, on every route and fallback; no
stage has a check of its own. It asks, in one ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says), for what the call would use:

- **Every voice:** whether everyone who speaks in the video is the user or agreed to be dubbed,
  whatever their number. Asked once stage 2 knows who speaks.
- **The face**, only when the lips are moved: whether the person shown is the user or agreed to
  have their face animated. This is asked on its own, also when the voice is the user's own, and
  whenever the lips are chosen, up front, later or after delivery.

A yes covers only what it named; anything else is asked before its paid call. This is never
assumed, also when you work unattended or within a spend limit: unattended, write it to
`openDecisions` as `blocking` and stop before any paid call. Without a yes, make nothing it would
cover, and say so in one line.

## 1. The video, the languages, the route and the voice

The video goes in as a Picsart-hosted URL, as picsart-video-rules's Asset URLs says: one a tool
returned in this conversation is used as it is, a file on disk goes up with
`picsart_upload_local_files` when you have a shell, and otherwise ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with
`picsart_drive_upload_ask`.

Then, in one ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says), only what the user has not said:

- **The languages**, one or several. The dubbing model's own list is the menu: read it with
  `picsart_model_params` for `seed-audio-1.5` (`targetLanguage`). For Spanish and Portuguese ask the
  region (Mexico or Spain, Brazil or Portugal), since the accent differs.
- **The route**, as two options:
  - **Quick translate:** the model translates and speaks in one call, in a voice cloned from the
    video, and it costs least. The user reads its script before anything is built on it.
  - **Fitted dub:** you write the lines, fitted to each pause, with names and brands kept as
    written. Pick this for an ad or a hero video, where every word counts.
- **Lips moved to the new words?** Offer it only after stage 2 finds one face talking to camera,
  with its price in the quote (stage 4), never as a default.
- **Captions?** Only when the user asked for them. Nothing else is printed on the picture: no
  label saying it was dubbed, no logo, no title.

## 2. What is said, and who says it

Both are free. Read the video with `picsart_media_probe` (its length, and `hasAudio`: with no sound
there is nothing to dub, so say so and stop). Transcribe it with `picsart_media_transcribe`, with
`speakers: "auto"`. A transcript with no speech has nothing to dub: say so and stop before any
quote. Look at 4 to 6 moments with `picsart_media_video_stills` (`labels: true`).

From these, note:

- **The sentences and their times.** Each sentence's start and end, and the pauses between them,
  are what the new voice must keep.
- **How many people speak.** This use case dubs one speaker. With two or more, say that each
  speaker would come out in one shared voice, and go on only on a yes.

Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the consent gate for every voice, in one message with that question when there is
one.
- **Whether lips can follow.** Lips can be moved only for one face that looks at the camera, is
  large enough to read the mouth, and stays in frame. Say so when that is not the case, and leave
  stage 7 out.
- **Text burned into the picture**, such as captions, and **cuts or zooms**, with their times:
  stage 7 needs a still without the text, and stage 8 repeats the zooms.

## 3. The new lines

**Fitted dub:** translate the transcript into each language yourself, sentence by sentence, as a
native speaker would say it to the same audience. Keep each sentence about as long when spoken as
the original (similar syllable count), so it fits the same pause; shorten a sentence that runs
long rather than speed it up or let it spill into the next one. A single sentence spoken over more
than 10 seconds does not fit one fitted-dub call: offer the quick translate for it, or split it at
a breath inside it, each part its own piece. The hook in the first second stays
in the first second. Keep names, brand names and numbers as the speaker said them. SHOW the lines
for each language beside the original sentences in one message, and go on with the quote in the
same turn. A change the user asks for is made before anything is charged.

**Quick translate:** the model writes the lines, so there is nothing to show yet; go on with the
quote. Its script is shown in stage 6.

## 4. The quote

Nothing here runs before the consent gate's yes for every voice.

First take the video's sound out as an audio file, which is free: when you have a shell, with
ffmpeg, uploaded with `picsart_upload_local_files`. Without a shell, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with
`picsart_drive_upload_ask` (`accept` audio) for the video's sound as an audio file, saved from
their editor or phone. When they have none, there is no audio file: leave the split out of the run
(stages 5 and 8) and say the dubbed video will have the new voice alone.

Then quote every paid call that has its inputs with `picsart_preflight`, in one message, with no
balance read before it:

- the split of voice and background (stage 5), once, with that audio file as `audioUrl`, only
  when there is one;
- a quick translate's call per language (stage 6).

Then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). A fitted dub's pieces are quoted in stage 6, with the clips they send, and the
lips in stage 7, once their inputs exist. Captions, the
assembly and the export are free.

## 5. Voice and background apart

Split the speech from the rest of the sound with `seed-audio-1.5`, `mode: "stem-separation"`, the
audio file of stage 4 as `audioUrl` and a `prompt` saying which tracks to split ("Split the
speaking voice from the background sounds"). Send the sound as an audio file, never the video. The result is two
tracks: transcribe both with `picsart_media_transcribe`; the one whose words and times match the
transcript is the voice, the other the background.

When there is no audio file, or the split is refused (a video with loud music can be), say so in
one line and go on with the video's sound left out: the dubbed video then has the new voice alone,
and stage 8 adds no background track.

## 6. The new voice, per language

Every call is `picsart_generate` on `seed-audio-1.5`, with `videoUrl` the user's video, so the new
voice follows its pauses and its speaker.

**Quick translate:** one call per language, `prompt: ""`, and in `extra`
`mode: "video-translation"` and that language's `targetLanguage`. It returns the new voice, the
video with that voice, and the script as subtitle files in both languages. SHOW the translated
script beside the original and go on only on the user's OK; a line they want changed means the
fitted dub for that language, quoted again.

**Fitted dub:** in `extra`, `mode: "video-dubbing"`, with `prompt` that language's lines from
stage 3, every sentence, in order. Keep to what works:

- **At most 10 seconds of video per call.** A longer video goes in pieces cut at pauses between
  sentences, each with only its own lines; a sentence over 10 seconds is split at a breath or goes
  to the quick translate (stage 3). When you have no shell to cut them, offer the quick translate
  for a longer video.
- **The voice:** `audioUrls` holds one clip of the speaker's own clean speech, cut from the voice
  track of stage 5 **inside the same piece** (a clip from another stretch is refused), at most 10
  seconds. With no voice track (the split refused, or no audio file) or no shell to cut the clip,
  leave `audioUrls` out and go on: say the voice is close to theirs, not theirs.
- **Never a preset voice named after a real person.** When a call takes a preset voice, read its
  `id` as well as its name: one with a real person's name in either is refused, also when its
  display name is generic.
- **Pitch:** do not send `pitchRate` with `audioUrls`. Measure the new voice against the original
  instead, and say it when it lands higher or lower.
- **Names said as heard:** in a language with its own script, write each brand name in the
  `prompt` the way it is said there (katakana for Japanese); captions keep it as written.
- **Several languages:** one call with `items`, one entry per language for the same piece.

Quote the pieces with `picsart_preflight` in one message as they will be sent, each with its
`audioUrls` clip, and SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says).

A refused call is not charged: change the input as above, quote the changed call again with
`picsart_preflight` and send it only then, as a new SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) when the price rose; tell the user
when a second try fails. Check every track with `picsart_media_transcribe` before anything else is built
on it: every sentence of the lines is there, in order, and starts within about half a second of
the original's. Put the pieces back in order on the video's timeline.

## 7. Lips (when chosen)

First ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the consent gate for the face, unless it already has a yes for this person's face.
Without a yes, leave the lips as filmed.

Take one still of the speaker at full resolution with `picsart_media_video_stills`: `asset: true`,
one `time`, and a `crop` of the whole frame (the size the probe gave), since a sheet's tile is too
small for the quote: the face to camera, eyes open, mouth closed. When text is burned into it,
take the text out first with `ideogram-4-5-precise-edit`: the still as `startFrame` and a `mask`
that is black over the text and white elsewhere, asking for what is behind the text and no text;
quote that edit with `picsart_preflight` and SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) before it runs.

Then quote with `picsart_preflight` in one message, per language, one take on each of the two lip
models below, as they will be sent: the still they use (the edited, text-free one when there was
text) and that language's voice track, and SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). Then make one take on each of the two
models, the still and that language's new voice track as `audioUrl`, with every other setting
`picsart_model_params` lists:

- `kling-avatar`, the first choice for one person talking to camera;
- `bytedance-omnihuman-v1.5`, `turboMode: true` at its lowest resolution, which moves the head and
  hands more.

Both make the shot again from that one still, so the face and the place are kept, the mouth
follows the new words, and the head and hands move in their own way, not as filmed. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which
take, showing the two side by side in one video, labelled A and B, on the same sound (with a
shell, stack them with ffmpeg; otherwise give both links), with that line about the gestures. Never drop a take on your own reading of the mouth: the user judges by eye.
For a video with cuts to another shot, or where the speaker walks or turns away, leave the lips as
filmed.

## 8. The dubbed video

Build one scene per language with `picsart_scene_apply_template` (`uri: "scene://montage"`,
`mode: "bootstrap"`): the picture as one clip, the user's video `muted: true`, or the chosen lip
take with its own sound kept. When the original zooms in or crops closer at a moment, crop the lip
take the same way from that moment. Then add with `picsart_scene_patch` two audio layers that run
the whole length: the new voice track (left out under a lip take, which carries it), and the
background track of stage 5 when there is one.

When the user asked for captions, add them from the new voice track's transcript with
spoken-captions, in that language.

REVIEW: open the scene with `picsart_scene_editor`, where the user hears the dub against the
picture, and end the turn. Changes they ask for are made in the scene; a new line or voice is a
new SPEND.

## 9. Check and deliver

Before you give a file, check it against the original and say each result in the delivery
message, as picsart-video-rules's DELIVER says:

- **Words:** transcribe the export; every sentence of the lines is there.
- **Timing:** each sentence starts within about half a second of the original's.
- **Loudness:** close to the original's.
- **Lips**, when moved: look at stills on three stressed syllables and on one closed-lip sound
  (an "m", "b" or "p"); say where the mouth does not match.

Export each approved scene once with `picsart_scene_export` and give one link per language, with
one line saying what it is. Then offer one next step in a sentence (another language, captions,
lips), and do it only on a yes.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `spoken-captions`: `library/spoken-captions/GUIDE.md`
- `voice-over-generation`: `../animated-explainer/library/voice-over-generation/GUIDE.md`
