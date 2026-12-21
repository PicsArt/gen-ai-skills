---
name: music-scoring
description: Score a video whose music leads it - an ad, a promo, a montage, a slideshow, a motion piece or a recreated reel - with the feel asked in a few words before anything is spent, hit points read off the cut, a model chosen by how it holds a length, a timeline prompt, one track at a time steered by ear, its beats, drop and ending measured with scripts/music_fit.py, and the track slid or the cuts nudged until the drop, the cuts and the ending line up, a weak drop accented with a sound effect. Use when music sets or follows the cut of a video with little or no speech, when a track's drop or ending misses the picture, or when the user brings a song to cut to. A bed under speech is the background-music skill.
---

# Music that leads the cut

In an ad, a montage or a motion piece the music is the soundtrack, not a bed under a voice: its
drop lands on the logo, its beats carry the cuts, its last hit lands on the end card. No music
model puts a drop exactly where the prompt asks, so the track is measured and fitted to the cut,
never trusted. A cue requested at exactly the video's length can fade itself out before the end:
request a longer supported cue and trim it, or check its audible tail before laying it. File
length alone does not prove sound through the last frame. Listening and fitting are free; every
generation charges credits.

When the video has speech, the bed under it is the background-music skill's; this skill's
references still say how each model holds a length and how to write its prompt.

## 1. The feel first, before any spend

ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for the feel before the first generation, in one question with these as options the user
may fill or skip:

- three to five adjectives ("driving, romantic, fast, promising");
- a song or reel they like, described by what it does (the tempo, the instruments, the energy),
  never imitated by name;
- vocals or not (instrumental unless they say otherwise).

"I don't know" plus a few adjectives is enough. Write the brief from their words. When the
request already says the feel, say it back in one line and skip the question.

## 2. Hit points from the cut

Read the scene or the cut plan and write the cue sheet in the record:

- the length L;
- the hit points: the drop (the logo, the reveal), section changes, the end card;
- the sections between them: an intro held back, the drop at full, a lift, an ending (one final
  hit and a ring-out under the end card).

When the music comes first (the cut is not built yet), set the sections from the planned beats
and choose the tempo from the pace, about two to four beats per shot in a montage (unverified).

## 3. The route, by how a model holds a length

Read `picsart_model_catalog` with `inputType: "music"` (or `"v2a"` for music written to a
video) and `purpose: "generate"`, and every model's fields with `picsart_model_params` before
using it. The references say what each field does and how each model fails:

- **Music first, a fixed length**: a model with a duration field, set to the step at or above
  about 1.3 × L, instrumental switch on (`references/elevenlabs-music.md`).
- **A fuller song, a window cut from it**: a model with no length field; plan to measure and cut
  a window, and never rely on a length written in the prompt (`references/lyria.md`).
- **Vocals wanted**: a model with a lyrics field, the words to sing only
  (`references/minimax-music.md`).
- **The cut is final and the score should follow it**: a video-to-music model given the rendered
  cut (`references/video-to-music.md`). How it holds the cut's length and follows its cuts is
  unverified: quote it, generate once, and measure the result before anything is bound to it.
- **The user's own track**: nothing to generate. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether it is theirs to use, as
  film-finishing says, receive it with `picsart_drive_upload_ask` (`accept: 'audio'`), and go to step 6.

Never name a model or its maker to the user (picsart-video-rules's Tools): say what it does ("a
model that can hold an exact length").

## 4. A timeline prompt

Write the prompt in the model's grammar (`references/prompt-grammar.md`, then the model's own
reference). It always has: a genre with its era and a concrete scene, the BPM, the instruments
per section, the arrangement as a timeline with contrast words ("start with just…", "filter
fully open", "clearly louder"), mix words, instrumental said in positive words, and the ending
placed at L + 1 s. Keep it under about 120 words.

## 5. One track, then a steer

Validate the payload with `picsart_preflight`, quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) as picsart-video-rules's
SPEND says, and call `picsart_generate` once. Show the track as its `downloadUrl` with one line
on what to listen for ("the drop at 7 s, the ending under the end card").

- **One generation per brief.** No batch of directions or models to spread the risk, even when
  the user says credits do not matter.
- **Two contrasting tracks only when the user asks for options**, each quoted.
- **Say that plan in the quote's message**: one track, or two when options were asked for, then
  the next steered from what they hear. Put the line just above the options, every time: "After
  you hear it, tell me what to change and I steer the next one." Call the model "a music model",
  never the name or maker the catalog gives it.
- **A rejection is a question, not a new batch.** ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) what was wrong (too slow, too cheesy,
  the drop too soft) before generating again; then map the steer onto the slots it touches.
- **Never generate what you will not show.** A message that arrives while a track is being made
  stops the next generation, not the one already paid for.

## 6. Measure

Run `picsart_media_analyze_audio` on the track with `async: false` and `include`
`["tempo", "beats", "onsets", "energy"]`. `references/measuring.md` says what each field means
and why loudness alone misses a drop.

Where you can run commands, save the result and its energy curves (each a URL to a JSON array)
as files and run `python3 scripts/music_fit.py fit.json`; with ffmpeg there and the curves out of
reach, decode the track to raw samples instead, as the script's header says. It prints the beat
grid, the drop (where the rise starts, and whether it is a hit or a gradual open), the final hit,
the musical end, and a half-second curve to read the sections from. Where you cannot run
commands, read the beats and onsets in the analysis itself, place the drop and the ending by
listening, and say in one line that the fit was judged by ear. A missing tool never stops the
video.

## 7. Fit the music and the cut

Give the script the cue sheet as its `cut`: it works out the head trim `in` that puts the
measured drop on the hit point, and the window `in`-`out` of a long song. Then:

- **Slide the track** by its `in`, so the drop lands on the hit within one frame.
- **Nudge the cuts** onto the nearest beat or half-beat it names, within two frames.
- **A short ending**: move the end card onto the final hit, or add a sound-effect tail.
- **A soft or gradual drop**: accent it with a sound effect (a riser ending on the hit, an
  impact on it), as `references/sfx-accents.md` says, quoted like any generation. Generate the
  music again only when the feel is wrong, never to move a drop.

Keep the track in the record as data (`url`, `in`, `out`, `beatPeriod`, `firstBeat`, the hit
points), never inside a build script, so a swap changes one entry.

## 8. Check it against the cut

Run `python3 scripts/music_fit.py fit.json --check` on the final cut. It passes when every cut
sits within two frames of a beat or half-beat, each hit within one frame of its event, and the
music (or a sound-effect tail) covers the whole length. Say any miss in one line before the
review. Without a shell, check the same three things by ear on the preview.

## 9. Lay it

One `audio` layer, faded in over 0.1-0.3 s and out over the tail (at most 1 s), with an explicit
duration; each sound effect on an audio layer of its own, as scene-building-basics says. Speech
in the video hands the mix to the background-music skill's ducking.

**The licence caveat** travels with the track: a generated track's licence is the user's to check
before a commercial use. A failed generation gets one retry on another model, inside what the
user approved, as voice-over-generation says. **The music never blocks the video**: a track that
cannot be made or fitted leaves the video as it was, and says so.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `background-music`: `../../../animated-explainer/library/background-music/GUIDE.md`
- `film-finishing`: `../../../edit-footage/library/film-finishing/GUIDE.md`
- `scene-building-basics`: `../../../animated-explainer/library/scene-building-basics/GUIDE.md`
- `voice-over-generation`: `../../../animated-explainer/library/voice-over-generation/GUIDE.md`
