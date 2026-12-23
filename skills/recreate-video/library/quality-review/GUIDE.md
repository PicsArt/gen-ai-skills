---
name: quality-review
description: Check work before the user sees it - a scene validated, linted and looked at in contact-sheet frames, then fixed and checked again; a draft reviewed by critics, after a cold watch against its viewer track when one runs; the brief graded; an export checked against its scene. Use after a script is written and before it is built or paid for, after building or changing a scene, before REVIEW or an export, before handing over an export, and at each decision a use case names. Also scores a short video the user brings (score my video, will it go viral) as a hook and retention read from the growth critic alone - a judgement, never a view count. Commands /score-video.
metadata:
  imports: screen-recording-layouts
---

**Short commands.** When the first word of the user's message is exactly `/score-video` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Evaluate

1. **Validate.** A successful `picsart_scene_patch` has already validated its result, so call
   `picsart_scene_validate` only after changes made any other way. Zero errors; fix the
   warnings too.
2. **Lint the layout.** `picsart_scene_lint_layout` over the timeline; on a long scene, narrow
   `t0`/`t1` to the part in question. Each of its `findings` is a sustained overlap between layers
   that should not touch. For a pair placed together on purpose, give `allow: ["idA:idB"]`. Lint
   every UI screen, with `t0`/`t1` on that screen's span: one lint of the timeline can miss a
   short screen. A text box that overlaps another text box fails the review: move one, never
   `allow` it. A text
   box is the font's line box, so a clean lint is not proof and it can flag empty space. If the tool is not in your list, or fails because the
   query build is unavailable, skip to the frames.
3. **Measure.** For a flagged pair, or a use-case question about where something sits (inside a
   panel, inside a mask), `picsart_scene_query_layout` at that moment gives each layer's box. It
   reads layer geometry, not painted pixels.
4. `picsart_scene_contact_sheet` at each moment the use case names. Look at every frame and answer
   the use case's questions about it.
   **Contact and occlusion.** When the effect depends on physical contact or on just part of
   a person crossing a graphic, check each action separately on the current version. Inspect
   the approach, touch, carry, release or change, and the result. Use consecutive frames
   through the crossing and any rapid change, including a frame on each side. Request up to
   eight `times` per sheet at the video's own frame rate. Use the scene for a build and the
   rendered file as `media` when checking an export. Reuse frames already seen on this version.
   If the grip exits a detail crop, look at the whole frame before judging a disappearance.

   Follow the visible grip and the item's edge. Does the same item leave its place once,
   stay in the fingers and disappear as the real item appears, if that is the effect?
   Compare the reaching limb with the footage. Check its full width through bends, any
   graphic showing through it, and any other body part brought forward by mistake.
   Use the corresponding source frame to separate natural blur from a missing piece.
   One visible break fails the action. Unseen parts stay open. Box overlap, a smooth path
   and a clean final pose cannot settle either question.
5. `picsart_scene_contact_sheet` once across the whole timeline — order, seams, nothing blank.
   Then, for every cut, its `times` at the cut and one frame either side (`cut − 1/fps`, `cut`,
   `cut + 1/fps`): a one-frame black gap falls between evenly spaced samples. Also look at the
   first and last frame of every shot and of the whole video (the last is `duration − 1/fps`):
   an end badge that comes in late, a head cut off at the end of a push-in, or text that
   collides only at the end of a move falls between samples too.
6. **Polish**, once the frames are right. A correct video can still look machine-made, and the
   user notices that first:
   - when the use case built it in a style, run the visual-style skill's `adherence.py` on it,
     and check the frames against that skill's list of defaults that look machine-made;
   - **the first frame is a real moment**: the payoff, or the problem it solves, as the
     retention-hooks skill's hook rules (when it is among your skills) say. Not a login screen, an
     empty app or a title on a plain canvas;
   - **every second has something new**: no stretch over 3 s where nothing moves, appears or
     changes, unless it is a hold the use case asked for.
     First run `scripts/timing.py` on
     `{ scene }`, from this skill's folder: from the JSON alone it flags every stretch over 8 s
     with no change (`dead_air`), every block of words held under 0.3 s a word or 1 s
     (`short_hold`), and every block over 10 words, or a step label over 6 (`too_many_words`).
     Typed holds add only the typing remaining in each visible span, including after retiming or
     trimming. Text and caption masks in `mask.clip` or legacy `mask.layer` need rendered review;
     the script rejects them.
     Give the measured reveals inside a clip as `changes`; the JSON cannot see them.
     Then look at the frames for the 3 s: motion inside a clip is only on them;
   - **not one move everywhere**: when every beat has the same push or the same entrance, vary
     what the use case's skills allow;
   - **words inside the safe zone** of the destination the use case names, readable at the frame's width.
     Run the screen-recording-layouts skill's `safe_zone.py` with its profile, and fix each finding.

   Fix each finding, or keep it and say why in the review line ("the app itself is navy, so the
   canvas follows it"). The review line is said with the draft, or, when the draft opened cold
   (picsart-video-rules, "A draft opens cold"), after the user replies.
7. Fix the layers and check again. Building is free. Recheck the affected action on the
   new version before marking the note fixed. After a recut, find it again by the action.
   Report the observed defect or the gap in coverage if it remains.

**A generated take, before it is shown or cut in.** Stills of its first second, its middle and its
last second with `picsart_media_video_stills` (free, `labels: true`); on each, count the people
against its shot card's `visible` (a crowd tag counts as the number its card plans) and hold each
face to its approved views; a take with no shot card, such as a presenter take, is held to its
planned people: one presenter, the approved portrait. A person too many or
too few, a changed face, or a broken first or last second fails it: it is not shown as done. Say
what broke and at which second, and offer the one re-roll its use case allows as its own
SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says); never re-roll silently.

**The brief, item by item.** When the use case has a brief (the message, the destinations, the
length, the hook, the call to action, the steps), grade the build against it one item at a time,
never as one judgement of the whole.
From this skill's folder, run
`python3 scripts/checklist.py <file>` on `{ brief, scene }`, with the destinations as the screen-recording-layouts
skill's safe-zone profiles. It turns the brief into yes-or-no questions and grades the ones the
scene answers: the length, words by 0.5 s, the hook's words, the call to action at the end, the
safe zone, and `timing.py`. Checks the scene cannot answer for a text mask become `look` items,
alongside the remaining checks. Answer each from the frames of steps 4-6, with the frame's
time or the tool's line as `evidence`, and run it again with your `answers`; an answer without
evidence stays open. Fix only the items that say no, then grade again: never rebuild what passed.
Its `summary` goes with the review.

**The cold watch.** Before the critics, and before the user sees a draft that has a viewer track,
three model viewers who know nothing of it watch it forward, a few seconds at a time, from its
frames and its heard words, each keeping only their own notes, and say what they make of it. A
comparer that never saw the plan marks their words against the track.
`scripts/cold_watch.py` writes every call, checks the marks and says whether the floor is met:
every must-know hit in time by two of the three, and no wrong ending. It is the one check of
whether a stranger follows the video: nobody who knows the plan, you included, can judge that.
Its viewer calls cost credits unless their quote shows 0 for every one: quote them as
`references/cold-watch.md` says and SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) before the first round; a credit or storage error
stops it, never retried. It is not a measure of retention, and it says so.

**The critic panel.** The panel meets
After the cold watch,
before the user sees a draft, and six simulated critics
with taste each look at it through one lens: the first-principles critic (the core problem the
video solves), the radical (the concept), the interface designer (the UI on screen), the story
editor (the message and the script), the growth strategist (the stop, the drops, the ending) and
the art director (the look). Each sees only frames every 0.5 s, the source stills (the real UI or
footage the video depicts), the words, the goal, the destination, the cold watch's gap list when one ran and the brand swap list when the video advertises a different product than its reference, and returns a verdict, problems with their times, and fixes.
`scripts/critics.py` picks the frames and lays the notes side by side.
Where critics agree it is a must-fix, weighed
against the first-principles critic's core sentence; a new concept goes to the user as a choice,
never applied silently. So does a shot a critic would swap in an edit of the user's footage: it
is a proposal, shown to the user as a rendered A/B, never a silent change to the plan. A draft that looks different from its source is a must-fix.

**The challenger.** A seventh critic who does not wait for the draft. At each decision the use case
names (the idea, the plan, the key frames and each image picked, the UI, and every SPEND before
its quote) it asks "why this?" and tries to show that the direction is wrong before more work is
spent on it. It returns `keep`, `rethink` or `stop`, with the reason and the cheaper alternative.
It also gets the source stills, so a design that drifts from the real app is caught as it is made.
Its `rethink` of a shot the user saw and kept is a proposal too: an A/B, never a silent swap.
Each check here is a gate the use case's flow names (CHALLENGE, CRITICS, QC), never a step to
drop: where no agent can be started, run it yourself from its brief in this skill's references,
and write its verdict into the project record, as the edit-pipeline skill says when it is among your skills.

**Scoring a video the user brings.** When the user brings a finished short and asks how it will
do in a feed ("score my video", "will it go viral"), give a hook and retention read from the growth
critic alone, never the whole panel, and change nothing in the video:

1. Get the video: a link they gave, or `picsart_drive_upload_ask` for a file. Then
   `picsart_media_probe` it (free) for its length, size and sound.
2. Take its frames every 0.5 s with `picsart_media_video_stills` (free): a window `t0` to `t1` at
   `fps: 2` with `labels: true`, one call per window of at most 29.5 s (0-29.5 s, then 29.5-59 s),
   since both ends count and 60 stills is the limit. They are both the sheets and the source stills,
   since the video is its own source. When it has speech, `picsart_media_transcribe` (charged per started minute; quote it first) gives
   the words timeline; add the text on screen from the frames.
3. Take the goal and the destination from what the user said; when they gave neither, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says)
   once, with a 9:16 short for a feed as the default. Their own analytics, when they share them,
   go to the critic too.
4. Run the growth critic alone (the `critic-growth` agent, or its brief) as
   `references/critic-panel.md` says for each critic, with only those inputs.
5. Report, in plain words: the first-second stop, each predicted drop with its time, what would
   make a viewer save or send it, its length against the destination, and two or three concrete
   fixes with their times. Say plainly that it is a judgement from the frames and words, not a
   prediction from data: no score, percentage, view count or chance of going viral. The posted
   video's own numbers are the real test.

The reads above are enough. `picsart_media_describe_video` charges credits on every call and
gives no quote in advance: offer it only when the picture carries what the words do not, say it
charges credits and the amount is not known before it runs, and SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) before it runs. An edit
that applies the fixes is a new job (the edit-footage use case, when it is among your skills), only
when the user asks for it.

**The set.** When one delivery holds several shorts cut from the same footage, judge them together
once each has passed alone, with the retention-hooks skill's `what-a-cut-is` question 8 (when it is among your skills): is each a
different kind of story from the others? Two that tell one story are one short: offer the other
slot to a different question. Judge it as a series:

- **A named kind per short**: a hot take, a story, a how-to, a number, a laugh or reaction, a
  reveal. Write the set as a table (short, kind, question); no two rows share both. A set of three
  has three kinds, or says why not.
- **A posting order**: first the short a stranger needs the least context for; say which ones lean
  on another.
- **One constant format**: the same hook-line place, caption style and end card on every short, so
  the second one is recognised.

**The QC inspector.** An edit of the user's own footage is checked from its render by an
inspector who did not make it and never sees why it was made that way: camera steadiness on every
used range, lips against the voice, each cut against its word, shot lengths, legible text,
captions, repeated or clipped lines, the locked meaning map, and every keeper of a version the
user saw: one dropped with no line the user will read fails the draft, and, when a reference's
format is in the record, the reference match.
`scripts/reference_match.py` reads it from the scene.
It reports only critical and
major findings, each with its method and confidence, and marks what it could not see or hear as
open, never as an OK.
`scripts/inspection.py` reads its report back.

| Read this | Before you |
|---|---|
| `references/qc-inspector.md` | check a draft of an edit of the user's footage, or a fix to one |
| `references/cold-watch.md` | write a viewer track, or run the cold watch on a draft |
| `references/cold-watch-comparer.md` | mark a cold watch's accounts against the track (the comparer's prompt) |
| `references/critic-panel.md` | run the critic panel on a draft |
| `references/challenger.md` | go on from a decision the use case names, or show a quote |

**When a frame or an export fails to render.** The scene validated, so the fault is in a feature
the renderer refuses, and the error names it rarely. Find it before changing anything:

1. Copy the error text exactly.
2. Cut a copy of the scene down to the one layer at the failing time, and sample that. Then take
   away one feature at a time (its mask, its effects, its animation) until it renders. Each sample is
   one frame.
3. Keep the scene as it is. Tell the user which feature fails, with the error and the smallest
   scene that shows it, and offer a way round it that keeps the look where one exists (for a mask,
   the screen-recording-layouts skill's nested panel, when it is among your skills). Never reshape
   the whole scene to guess past it.

**Before a film's cut is reviewed.** From this skill's folder, run
`python3 scripts/cut_check.py <file>` on `{ scene, allowed?, shots?, places? }`: the cut's scene,
its allowed spans (the screen clips placed in it, as film-cutting says), and from the project record
the shot each clip shows (keyed by clip id, with its size and angle when the shot list has them) and
the place each shows. From the scene alone it finds the joins, moves and overlays a viewer reads
as a glitch: two takes of one shot, or two shots of one size and angle, cut together
(`same-scene-cut`), or a cut hidden under a quick move (`hidden-take-change`); different shots of
one place are coverage and fine, a short dissolve between takes (`ghost`), a move of the picture, or of a layer covering 40% of the frame or more, that starts or stops in
one frame (`pop-move`), an overlay gone for a frame or two (`blink`), a zoom over a still picture
(`zoom-idle`), and a screen held still inside its span (`screen-still`). Nothing inside a span is
flagged except `screen-still`. It prints `{ ok, errors, warnings, unchecked, skipped }`: fix each error as
film-cutting says and run it again, say each warning in the review, and check what it lists as
`unchecked` on the frames of step 5, never calling it checked. On an animatic of held stills, add
`--slides`: its stills hold on purpose, so the motion rules move to `skipped` and run on the cut,
and the joins, overlays and screens are still checked.

**Before you hand over an export.** An export can differ from its scene: another size, a dropped
frame rate, a missing sound track, a silent last second. Probe the file with
`picsart_media_probe`, which is free, and check its size, frame rate, length and sound track
against the scene.
From this skill's folder run
`python3 scripts/qc.py <file>` on `{ scene, probe, audio? }`: the scene you exported, the probe as
it returned, and in `audio` only what a tool measured (loudness, true peak, the sound's length, an
energy curve). It prints `{ ok, errors, warnings, unchecked }`:

- an `error` (the size, the fps or the length is not the scene's, the sound is missing, drifts or
  peaks above -0.5 dBTP): make its `fix` and export again, once. Still there: deliver, and name it;
- a `warning` (loudness away from -14 LUFS, a silent tail over 1.2 s): say it in the delivery
  line;
- `unchecked`: what no tool measured. Never call it checked.

Frames show framing, not motion: the user judges timing and easing in REVIEW.

How many rounds you get, and what to do when they run out, is in picsart-video-rules (Evaluation). Never
export to "show" a draft that the user can review live; picsart-video-rules (Preview and export) says when
to export.

## The script, before the build

Before a short is built, voiced or generated, review its script: is it worth making, what is its
why, and which lines to rewrite. A video whose footage never shows its result is dropped before it
costs anything.
The review runs `scripts/script_review.py`.
The reference below has its steps.

| Read this | Before you |
|---|---|
| `references/script-review.md` | review a script, or report its verdict |
| `references/readiness-verdict.md` | declare a generated video's decisive evidence before paying for it, or say whether a candidate is ready |

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `edit-pipeline`: `../../../edit-footage/library/edit-pipeline/GUIDE.md`
- `film-cutting`: `../../../edit-footage/library/film-cutting/GUIDE.md`
- `film-story-writing`: `../../../make-scripted-video/library/film-story-writing/GUIDE.md`
- `retention-hooks`: `../../../edit-footage/library/retention-hooks/GUIDE.md`
- `screen-recording-analysis`: `../../../make-screen-videos/library/screen-recording-analysis/GUIDE.md`
- `screen-recording-layouts`: `../screen-recording-layouts/GUIDE.md`
- `spoken-captions`: `../../../animated-explainer/library/spoken-captions/GUIDE.md`
- `visual-style`: `../../../animated-story/library/visual-style/GUIDE.md`
