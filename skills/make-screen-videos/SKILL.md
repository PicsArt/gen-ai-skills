---
name: make-screen-videos
description: Turn a screen recording of an app or site into videos - how-to shorts for Reels, TikTok or Shorts, a feature explainer, a promo, a timelapse, or a 16:9 tutorial with chapters - with a voice-over and captions if wanted. Use for a tutorial, how-to, reel, short, promo, walkthrough or demo from a screen recording. Commands /screen-shorts. Not for camera footage or a text-only article.
metadata:
  uses: screen-recording-analysis, footage-analysis, speech-aware-cutting, screen-recording-layouts, screen-recording-zoom, visual-style, screen-ui-redesign, retention-hooks, scene-building-basics, quality-review, ai-presenter, voice-over-generation, spoken-captions, background-music, music-scoring, motion-design-craft, film-shot-generation, film-cast-design
  optional: ai-presenter, voice-over-generation, speech-aware-cutting, spoken-captions, background-music, music-scoring, motion-design-craft, film-shot-generation, film-cast-design
  imports: screen-recording-analysis, screen-recording-layouts, screen-recording-zoom, visual-style
  title: Make screen videos
  short-description: Turn a screen recording into how-to videos
  argument-hint: '[screen recording and the video you want]'
  starter-prompt: Turn my screen recording into short how-to videos.
---

**Short commands.** When the first word of the user's message is exactly `/screen-shorts` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Screen video

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), give `useCase: "make-screen-videos"`: the answer leads with what this job reads and names the rest in one line.

A screen recording is mostly waiting, and what it shows is a few pixels of dense UI. The same
recording can become very different videos: a set of 20-second shorts that each show how easy one
thing is, a promo that sells, or a tutorial that keeps every step. Which one is the user's to say,
so this use case starts with a short interview, never with a draft to approve.

The kinds, each a route in `references/routes.md`:

| Kind | For | Frame | Built by |
|---|---|---|---|
| **How-to short** | one easy task, start to result: "look how easy" | 9:16 | `scripts/promo_scene.py` |
| **Feature explainer** | one feature: the problem, the feature, two or three uses | 9:16 or 16:9 | `scripts/promo_scene.py` |
| **Promo** | the best results, fast, to sell; a timelapse for a long session; a re-cut for an edited video | 9:16 | `scripts/promo_scene.py` |
| **Tutorial** | every step in order, held long enough to follow, with chapters | 16:9 | `scripts/tutorial_scene.py` |

Read picsart-video-rules first: how to talk and how to ask are there, and every question here follows its
Asking rules. One job: one or more screen recordings in; one video, or a set of standalone videos,
out.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.
A gate with a scope in brackets opens only there: `SPEND (vertical)` is the cold watch's go-ahead,
for a vertical video's draft alone; a horizontal video goes straight on through stage 10.

| Stage | Gate | Skills |
|---|---|---|
| 1. Take the recording in | — | — |
| 2. The interview | ASK | — |
| 3. Read the recording | — | screen-recording-analysis, footage-analysis |
| 4. The set: which videos | SHOW, ASK | screen-recording-analysis, screen-recording-layouts |
| 5. How we iterate | ASK | — |
| 6. The style | SHOW, ASK | visual-style, screen-recording-layouts |
| 7. The plan of video 1 | ASK | retention-hooks, quality-review, film-shot-generation |
| 8. The voice, when chosen | ASK, SPEND | voice-over-generation, speech-aware-cutting, spoken-captions, ai-presenter, film-cast-design |
| 9. Build | — | screen-recording-layouts, screen-recording-zoom, scene-building-basics, visual-style, screen-ui-redesign, motion-design-craft |
| 10. Check it | SPEND (vertical) | quality-review, visual-style, screen-recording-zoom, screen-recording-layouts |
| 11. The user reviews | REVIEW | — |
| 12. The rest of the set | SPEND, REVIEW | retention-hooks, quality-review, voice-over-generation, screen-recording-layouts, screen-recording-zoom, scene-building-basics, visual-style |
| 13. Music, when wanted | ASK, SPEND, REVIEW | background-music, music-scoring |
| 14. Deliver | DELIVER | — |

| Read this | Before you |
|---|---|
| `references/interview.md` | ask the first question, and at every ASK in stages 2-7 |
| `references/routes.md` | write a plan, build, check or deliver: what differs by kind |
| `references/spec.md` | write a vertical video's spec or build it |
| `references/outline.md` | write a tutorial's outline or build it |
| `references/script.md` | write a presenter's lines |
| `references/record.md` | write or resume the project record |

**The challenger at each decision.** Before you go on from a decision, quality-review's challenger (the
`challenger` agent where the host has it) asks "why this?" of it: the set of videos (stage 4), the
style frames (6), the plan and its hooks before the ASK (7), the first build's UI, against the
recording's own screens (9), and every quote before its SPEND (8, 12, 13). Act on its verdict as
quality-review says. A `stop`, or a `rethink` of the user's own choice, goes to the user in the next ASK,
the cheaper alternative first, before anything is spent.

## 1. Take the recording in

- **Read the user's brief first.** Every file in the material that is not media, read in full
  before the first question, as picsart-video-rules's The user's own brief says. A brief sets the message, the
  audience and the must-shows.
- **No recording yet → open the upload in your first reply.** When the message carries no recording
  (no attachment, no link, no Drive file named), call
  `picsart_drive_upload_ask({ accept: 'video', purpose: 'your screen recording' })` in that same turn,
  with one line on what happens once it is in. Ask nothing beside it: one panel per turn, so the
  interview's first question waits for the turn after the upload reply.
  If the host cannot show the upload, follow picsart-video-rules's `references/HOST.md`.
- A link the user pasted, or a file in their Picsart Drive: bring it in as picsart-video-rules's Asset URLs
  say. Every tool below reads the recording by the URL that comes back.
- **Several recordings** are one set of material: read each, and topics may come from any of them.
  One video plays one recording.

## 2. The interview

Ask as `references/interview.md` says: one question per turn, in its order, each skipped when the
user's words or the recording already answer it. A typical run asks four to six. The questions are
where it goes, what a viewer should get from it, how many videos, who it is for, the message, the
length (only when the destination leaves a range), the sound and the ending, and whether the
account on screen is real.

- **Start reading at once** (stage 3): the first question goes in the same turn as the read, so the
  user answers while it runs, and later questions are drafted from what it found ("your recording
  shows five things a viewer could learn").
- **One question in a turn, never a list.** The only pair is the sound and the ending, as
  `references/interview.md` marks it. The rest wait for their turn; never preview them. What you
  settle without asking is said in one line as assumed, so the user can change it.
- **No plan is written until the message is one sentence.** "You decide" counts: write it from the
  recording and list it as assumed.
- **The brief closes the interview**: what the user said, what you read, what you assumed, as
  picsart-video-rules says, with how to change each assumption. The confirmation is the next real decision
  (stage 4), never a yes.

The user can say "just make it" at any point: take the recommended answers, list them as assumed,
and go on to the next choice made by eye or the next charge.

## 3. Read the recording

Read it as the screen-recording-analysis skill says: the moments first, then still sheets of the moments that
matter, and for a long session its stages. The recording is never sent to a model that watches
video: never call `picsart_media_describe_video`. footage-analysis is used only for the transcript.

The read is the moments, the still sheets (about four per recording, one sheet of candidate results
for the set), the stages where they are needed, and the transcript when `input.hasAudio` and the
voice may be kept. It runs no command: `scripts/actions.py` waits for the outline (stage 7). Where
you cannot run commands, never look for a shell or another way to run a script; read with the
tools alone, and the build stops as stage 9 says. Say in one line that you are reading, and go on; a call that charges goes through
picsart-video-rules's SPEND first.

If a read fails twice, tell the user the service is down and to try again shortly. Never guess what
the recording shows. **Moments already read in this session are not read again.**

What the read decides, said in one line each and never asked:

The three decisions (the shape, the tier, what the recording is) are in `references/read-decisions.md`.

## 4. The set: which videos

Find the candidates as `references/routes.md` says for the kind: standalone topics for how-to
shorts (each a run of actions from a state a viewer can reach to a visible result), the features
for an explainer, the steps that sell for a promo. **Every candidate comes from a still you read.**

A result that is only words in a chat reply, or that comes after the recording ends, is not on a
still: leave that candidate out, and say in one line what footage would bring it back.

SHOW one sheet of the candidates' results, then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which to make, as `references/interview.md`
says: a multi-select, the most teachable first, each with what the viewer learns and where it is
in the recording. A tutorial skips this stage: it keeps every step, and its outline is stage 7.

Every short stands alone: its own hook, its own payoff, its own ending. Never "part 2", never a
reference to another short.

**Will the screens read?** For the vertical kinds, once the videos are chosen, measure each moment
they will show with the screen-recording-layouts skill's `readability.py`: its box, the smallest text the viewer
must read and the words in it (from the still sheets), its event's luma, and the recommended
style's canvas. Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) "The screens" (`references/interview.md`), its own question, with the
measured reason: when a moment fails, or when the kind is a how-to or a promo where the UI is only
the means. A tutorial keeps the recording: it teaches where to click in the real app.

## 5. How we iterate

ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) what the user wants to see first (`references/interview.md`): stills of video 1 in three
styles, video 1 finished, or the written plan of every video. Then say the agreed plan in one line,
as picsart-video-rules's Asking says, with what costs: "Then: you pick a style on three stills, I build
short 1, you review it (free, as many rounds as you like), then I build the other four in the same
style and you review them together. Only the voice costs, quoted first." Store it in the record
and repeat its line at each round.

On "Short 1, finished", skip stage 6's stills: build in the recommended style, say it in one line,
and offer the other two at REVIEW. On "The written plan of every short", write stage 7's plan for
every chosen video before stage 6.

## 6. The style

Choose it as the visual-style skill says. Recommend one from the recording and the brief, with its
reason; build video 1's hook frame and one step frame in it and in two styles that differ, with the
recording's colours as the brand where they fit; and SHOW them as three contact sheets on the user's
own recording. Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which style, the recommended one first. Building and the contact sheet are
free. A mix ("the colours of one, the type of the other") comes through Other: build it and show
it.

The pick is the set's style. Save it in the record; every video of the set uses it.

## 7. The plan of video 1

Write the plan as `references/routes.md` says for the kind. It opens with one sentence, "This
short shows <audience> that <message>", and has one row per beat: the time, what is on screen, the
words, and why the beat is there, traced to the message. Write the words as the spec's or the
outline's words rules say and the retention-hooks skill says. **Never invent what the recording does
not show.**

With the plan, write its viewer track, as quality-review's cold watch says: the promise by 3 s,
each step a newcomer must follow, and the payoff, with the questions to ask after watching. Its
questions are shown with the rows, for correction.

**Review the script before anyone sees the plan**, as quality-review's script review says: put its
rewritten lines into the rows, and its why under the opening sentence. A `drop` is not planned:
ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) what to do with that video, with the reason quoted: "Leave it out" (recommended: the
recording never shows its result) / "Teach the smaller lesson" (the one the review names) / "I'll
record the result" (the footage its `rescue` names). The review is free, so it never asks to run.

The ASK is the hook: 2-3 drafted openings that differ in what they open on (a problem the viewer
feels, the result in the middle of happening, a before and after), each written as the retention-hooks
skill's hook rules say, each saying what it opens on. The rows are shown for correction, not for
approval: anything the user writes changes them, and their answer to the hook moves on.

**Each hook built, before the ASK** (a vertical video). Build each drafted hook, which is free,
take its first 2 s on a contact sheet, and check it against the retention-hooks skill's hook rules.
Rewrite one that breaks them. Offer each as a prediction, never as tested: nobody has watched it
yet. A hook that opens on footage not made yet is judged on its still or its description. The
draft's cold watch is the hook's test: its first two pieces (to 3 s) say whether strangers keep
watching.

An opening the recording does not hold, such as a generated shot, is a SPEND. **A generated shot
is drafted as video, with no stills before it**, as picsart-video-rules's SPEND rule 8 says: one
take at the lowest resolution and shortest duration `picsart_model_params` offers (the model's draft
setting where it has one). Draft it first and quote the draft beside the final, as
picsart-video-rules's SPEND says; show it in the draft, and finish it only on a yes. No key frames, storyboard or still is bought or approved first, even when the user brings
pictures: **pictures the user brings, a film's scene pictures included, are references for the
shot**, never a separate step. Run the film-shot-generation skill's `scripts/keyframes.py` on the
plan's beats when you want the check in writing: for a short it answers `stills: false`.
Its prompt is compiled with `picsart_film_compile_prompt` (picsart-video-rules's SPEND rule 9), with
`scene` (required) and the size and lens the recording's own plan gives that shot. A crop of the recording is usually
smaller than the frame, so say so when it is the reference.
Footage the user supplies, received with `picsart_drive_upload_ask`, can open it too.

The words' language is the user's own, unless the recording's words are in another: then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which.

## 8. The voice, when chosen

The sound was chosen in the interview. Make it as `references/routes.md` says:

- **A generated voice**: one line per beat, quoted as one batch with `picsart_preflight` after
  reading the voice model with `picsart_model_params` (picsart-video-rules, SPEND). Generate after the yes,
  probe each line's real length, and transcribe each for its captions, as the voice-over-generation and
  spoken-captions skills say. The line sets the beat's length; the picture holds.
- **The user's own voice** (`input.hasAudio`, a transcript that is not thin): kept whole, never cut
  mid-sentence, captioned from its transcript as `picsart_media_transcribe` returned it.
  That is what the tutorial build does (`narration: "own"`): a tutorial, and a feature explainer at
  16:9. The promo build (a how-to short, a feature explainer at 9:16, a promo) has only
  `sourceAudio: "keep"`: the recording's sound under clips at 1×, chopped at the jump cuts and never
  captioned, and a timelapse keeps it under its reveal alone. `references/routes.md` says it per route.
- **A presenter on camera**: the promo route only, never the default, as `references/routes.md`
  says.
- **Captions and music, or text only**: nothing to generate here.

Several videos' voice lines are one batch: one quote and one yes for the set.

## 9. Build

Build with the script for the kind, from this use case's folder. Run it; never work the scene out
yourself.

1. Write its input to a file as `references/spec.md` (vertical kinds) or `references/outline.md`
   (tutorial) says, with `style` and `brand` from stage 6 in the spec, `clip: "mask"`, and
   `moments` exactly as `picsart_media_screen_moments` returned them.
2. Run `python3 scripts/promo_scene.py <file>` or `python3 scripts/tutorial_scene.py <file>`. It
   prints one JSON line with the scene, its length, a timeline and diagnostics. The skills'
   scripts it imports ship beside it in `scripts/`.
3. If it exits with an error instead, its one line names the field it cannot build from. Fix that
   field and run it again.

Building is free and calls no tool. **Where you cannot run Python**, the build stops as
picsart-video-rules says for a script that builds the scene: say this video needs the scene builder,
offer to carry on on the desktop or in the Picsart Video app from the record, and stop. Never hand-build it.

A timelapse omits stages with no usable footage inside their source bounds and cut guards.

**Act on every diagnostic before you look at anything else.** An `error` means the scene is wrong:
make the change its `fix` names and build again; never patch the scene past one. A `warning` means
it plays but may read wrong: fix it when the fix keeps what the user chose, otherwise look at that
moment at the check and say it in the review line. An `error` still there after two builds: tell
the user what it says and what you changed, and stop there.

**A step to recreate** (the user chose designed UI for it): after the build, write the step's
elements and states from the still notes as the screen-ui-redesign skill says, with the step's panel as
`box` and its timeline span as `start` and `duration`, and run its `scripts/ui_beat.py`. With
`picsart_scene_patch`, remove the step's `<id>_panel` and `<id>_rim` and add the beat's
layers and assets in their place. Do it again after every build, as the covers are. The redraw is
the app's own screen, larger and cleaner, never an invented one: before the video is rendered,
compare each state's frame with its `source` still, as the screen-ui-redesign skill says.

Captions, a presenter's takes and callouts go on after the build with
`picsart_scene_patch`, as `references/routes.md` says. The build's pushes are its own; a
push you add by hand, on a scene the user edited, comes from the screen-recording-zoom skill's
`zoom_plan.py`, `balanced` unless the user asked for gentler or punchier pushes. When the user's comments change what a
video shows or says, change the spec or outline and build again; when they edited the scene in the
editor, their document replaces yours (picsart-video-rules): patch it instead.

**A generated shot goes in as a presenter's take does**: build with `hook.duration` set to its
length, then patch it in full frame with `picsart_scene_patch` (`references/routes.md`).
Never swap the script for a scene of your own. A scene worked out by hand skips the build's
diagnostics, and the stages around it still hold: the draft take and SPEND before, the check and REVIEW
after.

## 10. Check it

Validate the build with `picsart_scene_validate`, then check it with quality-review, at most 8
moments to a contact sheet: the hook, the end of each beat where its push has landed, the ending,
and the moment of each warning left in. Ask the questions `references/routes.md` gives for the
kind.

**Private data, before the cold watch, the critics and REVIEW**, so before the polish round (the
earlier sheets show the user only their own recording). Run the screen-recording-analysis skill's
privacy round on every text you read for this video, on its stills and in its transcript. With real data, cover each
hit it keeps, and each name or address you saw, with the screen-recording-layouts skill's `cover.py`, in the
style's surface colour, and patch the cards in; with a demo account, the keys, tokens and card
numbers only. A box on screen for a whole step can be cut or framed out instead. Cover again after
every build: a build drops the patched cards. Never open REVIEW with a hit uncovered; say in the
review line what was covered.

Then the polish round, which quality-review runs:

- the build's colours and entrances keep to its style (visual-style's `adherence.py`);
- nothing on the visual-style skill's list of defaults that look machine-made, unless it is
  kept with a reason;
- every word and the call to action sit inside the destination's safe zone: the screen-recording-layouts skill's
  `safe_zone.py`, with the profile of each place in the brief;
- every line is held long enough to read and the picture never stalls (quality-review's `timing.py`,
  with each step's measured reveal as a change);
- the first frame is a real moment (the payoff, or the problem it solves), not a login screen or
  an empty app;
- a vertical video's draft gets quality-review's cold watch against its viewer track, quoted first
  as it says, with its SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) before round 1 unless every call is quoted at 0 credits: its first
  two pieces test the hook, and its floor line goes in the review line. When the user says no, the
  review line says "no cold watch yet";
- then quality-review's critic panel runs on every draft (the six `critic-*` agents where the host has
  them), with the recording's stills at each step as its source and the cold watch's gap list. Make its must-fixes, and ASK its `choices` before REVIEW, never applied silently.

Then grade the brief with quality-review's `checklist.py`: the message, the destinations, the length,
the hook and the ending from the record, and the plan's step lines. Fix only what it says no to.

**Masks first.** The first contact sheet must include a panel. On `mask_clip_invalid` or an authored-mask render failure, rebuild the same spec with
`clip: "nest"`, check that build and follow the existing review/render fallback. REVIEW opens the mask build; the nest
build is the one that renders.

**Judge legibility on a still, not on softness alone**: crop a `picsart_media_video_stills` sheet
to the beat's box at that moment. If the still is sharp, the recording is legible; never push
harder to fix a soft contact sheet (screen-recording-zoom).

## 11. The user reviews

REVIEW the mask build, titled "<Product> <kind> — draft 1", opened cold in `picsart_scene_editor` as picsart-video-rules
says (picsart-video-rules, "Every scene animation is reviewed in the editor") (every draft, each revision, and the rest of the set open there; a preview video or contact sheet is not that review): its length and the track's questions. Once the user has answered, give the checklist's
`summary`, the cold watch's floor line and the line `references/routes.md` gives for the kind ("Does
the result land in the first two seconds? Is each click readable? Say where it drags"). Each new
draft's number goes up by one. Comments apply
where they point; after the third round on the same video, ask what is causing the misses (the
look, the pace or the words) instead of patching again.

## 12. The rest of the set

Build the other videos with video 1's approved style and with what the user's comments on it
taught (the pace, the words' tone, the moves). Plan and review each as stage 7 does, with every `drop` in the set asked in one turn, and its own hook asked
only when the user chose to see plans; otherwise draft the hook yourself and list it as assumed.
Their voice lines are one batch SPEND.
REVIEW them one after another, each opened in `picsart_scene_editor`, reopened on the new version with the pins you addressed named, and ask one "anything to
change?" for the set (picsart-video-rules).

## 13. Music, when wanted

Offer it once, after the drafts are approved, unless the sound chosen was the user's own voice or
the recording's own sound.
ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with two drafted briefs that differ in feel, as the background-music skill
says, and "No music". On a pick, the bed (and a promo's push sounds, `references/routes.md`) is one
SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) for the set. For a video with speech, lay the bed with background-music; for a captions-only or music-led
video, generate, fit and lay the track with music-scoring, including its audible ending check.
Validate and look as stage 10 does, and REVIEW, titled "<Product> <kind> — music", with one line on what to listen for. If it
fails or is declined, say so in one line and go on with the approved drafts.
With a track of the user's own, received with `picsart_drive_upload_ask` (`accept: 'audio'`), lay it under each video as
an audio layer, validate and look as stage 10 does, and REVIEW, titled "<Product> <kind> — music";
with none, go on with the approved drafts.

## 14. Deliver

DELIVER each approved video: the mask build if masks rendered at the check, otherwise the nest
build. Check each export against its scene with quality-review's `qc.py` before you give its link. If the user edited a scene in the editor and masks do not render, export their scene; if
that fails on its masks, say so and offer the nest build, naming the edits it leaves out.

With each video, give:

- the link, its length against the target, and its status: done, done with concerns (each named),
  or blocked;
- **post copy** for the destination, as `references/routes.md` says: a title under 40 characters,
  a first caption line that hooks and a caption that says what the video shows, and 3-5 words of
  cover text taken from the payoff frame; hashtags only if asked;
- what it sounds like: silent (a track can be added when it is posted), the user's voice,
  a generated voice (AI-made: tell them to switch on the platform's AI-content label),
  or music;
- a tutorial's chapters, exactly as the build printed them, to paste into the description.

Then offer one next step in a sentence: another kind from the same recording (nothing is read
again), or saving this set's brief and style in the record so "make another" starts from them.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `ai-presenter`: `library/ai-presenter/GUIDE.md`
- `background-music`: `library/background-music/GUIDE.md`
- `film-cast-design`: `library/film-cast-design/GUIDE.md`
- `film-shot-generation`: `library/film-shot-generation/GUIDE.md`
- `footage-analysis`: `library/footage-analysis/GUIDE.md`
- `motion-design-craft`: `library/motion-design-craft/GUIDE.md`
- `music-scoring`: `library/music-scoring/GUIDE.md`
- `quality-review`: `library/quality-review/GUIDE.md`
- `retention-hooks`: `library/retention-hooks/GUIDE.md`
- `scene-building-basics`: `library/scene-building-basics/GUIDE.md`
- `screen-recording-analysis`: `library/screen-recording-analysis/GUIDE.md`
- `screen-recording-layouts`: `library/screen-recording-layouts/GUIDE.md`
- `screen-recording-zoom`: `library/screen-recording-zoom/GUIDE.md`
- `screen-ui-redesign`: `library/screen-ui-redesign/GUIDE.md`
- `speech-aware-cutting`: `library/speech-aware-cutting/GUIDE.md`
- `spoken-captions`: `library/spoken-captions/GUIDE.md`
- `visual-style`: `library/visual-style/GUIDE.md`
- `voice-over-generation`: `library/voice-over-generation/GUIDE.md`
