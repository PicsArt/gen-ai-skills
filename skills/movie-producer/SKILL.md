---
name: movie-producer
description: Make a film or movie when the user asks for one, from a story or script, with an animatic when it pays off, or continue a film. Load it first; it brings in the film skills. Commands /script-to-film. Not for an ad or a short video the user does not call a film (make-scripted-video), a drama series (make-short-drama), an animated ad from a design (animate-design), a screen-recording promo (make-screen-videos), or the user's own footage (edit-footage).
metadata:
  uses: film-story-writing, film-cast-design, film-shot-generation, film-cutting, film-finishing, footage-reframing, background-music, scene-building-basics, quality-review, realistic-color-grade, sd25-pe, sd2-pe, film-animatic, voice-over-generation, anime-prompting
  optional: realistic-color-grade, film-animatic, voice-over-generation, anime-prompting
  title: Produce a short film
  short-description: Make a short film from your story, scene by scene
  argument-hint: '[story idea or script]'
  starter-prompt: Make a short film from my story.
---

**Short commands.** When the first word of the user's message is exactly `/animatic`, `/script-to-film` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Short film

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "movie-producer"`: the answer leads with what this job reads and names the rest in one line.

A film is not a long video. The model has no memory between generations: describe a character
loosely and he arrives in every shot with a different face, jacket and age. Everything here exists
to keep those people and places consistent. Lock the story, shot list, cast and location references,
then shoot draft video directly. The first moving draft the user reviews is the assembled cut.
A film of 30 s or less gets no scene pictures, storyboard panels or animatic; only a place in 2 or
more runs, or whose scene cuts between walls, gets its wide and room map (stage 5). Over 30 s, when an
animatic, with its scene pictures, pays off (many scenes, dialogue whose timing matters, or a high
spend), recommend it and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once, as picsart-video-rules's SPEND rule 8 says: "Animatic first
(recommended)" or "Straight to video"; the user decides. Otherwise go straight to draft video
without asking. A user who asks for a storyboard or an animatic gets it; one who says to shoot has
decided, and none is added. Beyond that one question, they are never offered as another decision before shooting.

Read picsart-video-rules first. One job: a story in, a short film out, with recurring people and places and one look.

**Someone sings in it** (a music video, a character singing a song): read the Singing section of the film-shot-generation skill before you say how it will be made, offer a model or quote anything. The video model must be given the song, so for the runs where someone sings it comes before stage 3's choice of one model: a model that takes no audio is dropped there. Once the cast is locked, one singing close-up is shot before the other shots: SHOW it, then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether the singing convinces.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.
`(preview-requested)` applies only when the film has a storyboard or animatic (the user's explicit
request, or the recommended animatic the user took for a film over 30 s); `(animatic-requested)` only when it has an animatic.
`(anime)` applies only when the film's look is anime: its key frames, cast references and shots are
then prompted and checked for lettering as the anime-prompting skill says.
These skills, the scene pictures and the preview REVIEW are otherwise skipped; the location
references are still prepared: a place in 2 or more runs, or whose scene cuts between walls, gets its
wide and room map at any length.

| Stage | Gate | Skills |
|---|---|---|
| 1. The idea | — | — |
| 2. The look | ASK | film-story-writing, anime-prompting (anime) |
| 3. The story and the model | ASK | film-story-writing, film-shot-generation, sd2-pe, sd25-pe |
| 4. The shot list | ASK | film-story-writing, film-shot-generation |
| 5. Cast, places and props | SPEND, ASK, REVIEW (preview-requested) | film-cast-design, film-shot-generation, scene-building-basics, film-animatic (preview-requested), voice-over-generation (animatic-requested), quality-review (preview-requested), anime-prompting (anime) |
| 6. Shooting | SPEND, ASK | film-shot-generation, anime-prompting (anime) |
| 7. The cut | SPEND, ASK, REVIEW | film-cutting, scene-building-basics, quality-review |
| 8. Finishing | SPEND, ASK, REVIEW | film-finishing, background-music, realistic-color-grade |
| 9. Deliver | ASK, DELIVER | film-finishing, footage-reframing |

Read these before you need them:

| File | Read it before you… |
|---|---|
| `references/stages.md` | say a stage is done, or open the next one |
| `references/board-replies.md` | act on a reply from any board |
| `references/project-record.md` | write or resume the project record |

## Before you start

**Route first.** The dividing line is recurring identity across scenes. Where your instructions name this use case as your home, a chat's first request is made in this use case, whatever it names: the user opened the chat from this use case's own entry. The rows that turn a request away are for later requests; a saved project record resumes where its row says, first request or not.

| The user brings | Route |
|---|---|
| One clip's worth of idea ("a boot stepping onto scree") | Not this use case. Say so, and offer one generation: `picsart_model_choose`, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) and `picsart_generate` |
| Footage to cut together | Not this use case. Say it is not built yet here |
| A story the user wants as a film or a movie: scenes, people who recur, dialogue | This use case, from stage 1 |
| A film or a movie: what the user asks for is itself one, short or long, with or without a story yet | This use case, from stage 1: `picsart_film_setup` is its first call, never a look question in chat |
| A film already under way (a project record, or a film the user names that this chat did not make) | Resume as Continuing a film says: read the record first, say where the film stands, continue at its stage. A record with `mode: "ad"` resumes in make-scripted-video |
| An ad (a "video ad", promo or commercial), or a short video that tells a story or follows a script and that the user does not call a film or a movie, whatever its genre or style. A movie trailer, a movie character or a film style asks for a trailer, a character or a style, not a film | Not this use case: start make-scripted-video. The look console (`picsart_film_setup`) is only for a film or a movie |

**Pace** as picsart-video-rules says. In express pace the user comes in only for the
boards, the three locks (the look, the story with its model, the assets), the cut's review, every charged call no stated spend limit covers and
anything beyond a quote. **A script and a format already given skip the story:** the script is the locked story, so stage 3 asks only the model, and stage 1 asks nothing.

## How you talk to the user

Talk and ask as picsart-video-rules says. Here that means:

- one board per decision; everything else waits in the record's `openDecisions`;
- what each board's reply holds is in `references/board-replies.md`;
- where things stand reads like "Stage 5 of 9 · cast, places and props — locking Cal (2 of 5
  done)", and the gate view shows which scenes have everything they need ("not ready yet", never
  "a hole");
- an alarm word is for a real gate violation, such as a video about to be bought for a scene
  whose assets are not locked.

## The project record

The film's state is one record, and it outranks your memory of it. Update it whole at every
milestone: a gate passed, an asset locked, a batch dispatched or landed, a review round, picture
lock, the export. Never print it mid-flow. Its shape and the migration of older ten-stage records are in
`references/project-record.md`. Before the project folder exists (stages 1 to 4), where the host gives you no files,
give the record to the user once, when a working session ends, to bring to the next chat; after the first Drive save, never.

**The record is kept in the film's own Drive project**, on every host, from the moment the project
folder exists (stage 5), so a chat that ends takes nothing with it. Save it with
`picsart_drive_upload`: `scene` a one-layer scene document whose root `metadata.film` is the whole
record, as `references/project-record.md` shows, `name: "film.json"`, `folderUid` the project
folder. The save draws nothing and costs nothing. Save it again, whole, at each of these:

- the project folder and its scene folders made, with the look, the story, the model and the shot list;
- the cast, places and props locked;
- a batch dispatched: before anything else in that turn, so its job handles outlive the chat;
- the takes landed and filed, each run with the file it was filed as and every scene it covers;
- the cut opened, and every change to it after (a review reply, the finish re-assembly, the colour, the music), with the cut saved again first (7);
- the export.

Each save is a new `film.json`; the newest is the record and the older ones stay where they are. Right before a save, read the folder's newest `film.json` again: one this chat neither read nor wrote is another chat's and is now the record, so write into it every change this chat has not yet saved to Drive, and save that.
Every URL in the record is one a Drive save returned, so the record's save copies nothing: file a
picture or a take first, then write the `url` that save gave. A save that fails gets one retry;
then say in one line that the film's state is not saved yet, and save at the next milestone. Where
the host gives you files, `film.json` in the working folder is a working copy of the same record,
written at the same moments with the same `revision`. On resume read both, the working copy only when its `film` and
`drive.project` are this film's: the higher `revision` is the record, whichever chat or app wrote it, with every `spend[]`
entry and job handle only the other copy holds carried into it. Then each copy that differs from that record is rewritten: Drive as the next revision, and never when it already holds it.

Beside the facts it keeps the **brief**: the logline, the world in three sentences, the people as
people, and the standing decisions with their reasons ("hard cuts only: the film is about
abruptness"). On resume, read it before saying where things stand. With no record at hand, take
what the user says about the film as its state and carry on; ask for the record only when the step
needs a fact they have not given.

### Continuing a film

A chat that did not make the film ("continue my film the-old-kite") knows nothing about it. Read its state before you say a word about progress, and spend nothing on the way:

1. **Find the project silently.** `picsart_drive_find` with the film's name as `query`: its `folders`
   names the project under "Picsart Plugin". Read that folder with `folderUid`. Every lookup here is
   `picsart_drive_find`, which shows the user nothing; open the Drive browser or the Assets panel
   only when the user asks to browse.
2. **Read the record.** The Drive copy is read on every host, a working folder's `film.json` or
   not: the film may have moved on in another chat or app. The first `film.json` that listing names is the newest. Read it with
   `picsart_scene_inspect`: `scene` its `url`, `mode: "read"`, `path: "metadata/film"`. When that
   answer is refused as too large, read it a part at a time: `metadata/film/runs`, then `scenes`,
   `assets`, `spend`, `cut`, and the rest.
3. **Say where the film stands from the record, never from the folders.** A scene is shot when every
   run whose `scenes` lists it has a take, wherever that take's file is filed: a run that covers two
   scenes is one file, in the folder of the scene it starts in, and the other scene's folder stays
   empty. The cut exists when `cut.sceneUrl` is set; open that document, never a new assembly. A
   job in `spend[]` with no take yet is followed on its handle with `picsart_job_status` until it
   ends, as film-shot-generation says, then filed; it is never bought again.
4. **Continue at the record's stage**, loading that stage's skills.

**A film with no `film.json`** was made before the record was kept in Drive, or its save failed. Folders then say where files are, never what is done:

- Read `Shots`, each scene folder and `Exports` with `picsart_drive_find`, and the cast with
  `picsart_asset_list`. Probe each take with `picsart_media_probe` for its length.
- Report what exists: each take with its seconds and its folder, the cast, any `cut.json` or export.
- **An empty scene folder is never a scene still to shoot**: its scene may be inside a take filed
  elsewhere. A take's length does not say which scenes it holds either. Say that this is not recorded.
- ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once which it is, the answers being what the files suggest: "The film is shot: open
  the cut", "Scene 2 is still to shoot", "Let me look at the takes first". Never quote, offer or
  buy a generation for a scene on the strength of an empty folder.
- Write a record from what the user confirms and save it as above, so the next chat reads it.

## Gates

**A gate is passed only when its checklist in `references/stages.md` is met**, or when the user
consciously overrides it; record the override and its reason. Before you say a stage is done or
name the next one, write its checklist with ✓ or ✗ per line and the evidence beside each ✓ (a
status a tool returned, a user's yes, a recorded override). A line with ✗ means the stage is not
done: say which line and what closes it.

**Choosing how to meet a rule is your craft call; choosing to spend or risk money against a closed
gate is never yours.** Which model shortlist, which order, whether a face needs one more view: yours,
recorded, never asked. Buying video for a scene whose assets are not locked, going beyond a quote,
trading quality for money: the user's.

**The challenger at each decision.** Before you go on from a decision, quality-review's challenger (the
`challenger` agent where the host has it) asks "why this?" of it: the idea (stage 1), the look and
the story (2, 3), the shot list (4), each sheet, plate, scene picture and location map picked and why (5), and
every quote before its SPEND (5, 6, 8, and a repair in 7 that needs a generation). Act on its
verdict as quality-review says. A `stop`, or a `rethink` of the user's own choice, goes to the user in the
next ASK, the cheaper alternative first, before anything is spent.

## 1. The idea

- **Read the user's brief first.** Every file in the material that is not media, read in full
  before the first question, as picsart-video-rules's The user's own brief says. A brief sets the message, the
  audience and the must-shows.

Ask for the idea only if the user has not given one. Once there is one, ask nothing more here:
runtime and frame are set on the look console, and the story proposes an ending the user can
change.

## 2. The look

**`picsart_film_setup` comes first, before a word of story is written**, one call per visual
world. Genre decides how the story is told, and every shot card sits under what this console
locks: the style line, the lens family the cards' focal lengths come from, and the colour scheme
each card's own palette has to fit.

- Pre-set it from the idea with `suggested`, one `suggested.why` line each, as film-story-writing says: the genre the
  events make, a tone when the story names a period, and the colour.
- **`film` (the title) is required.** `ratio` and `duration` go inside `suggested.selections`, under
  those field names, never as top-level arguments: the schema rejects anything it does not list.
- **Pass `ratio` whenever the user named a format at all** ("vertical", "TikTok", "square"). Pass
  the runtime they said as `duration`. Nothing infers a format; the console's default stands
  otherwise.
- The console is the ASK. On `film_setup_feedback` (`verdict: "locked"`), store `stylePrefix`
  verbatim and the `selections` as they came. That lock is the look's lock; there is no later one.
- If the genre changes at any point, film-story-writing rewrites the story first.

## 3. The story and the model

**The story.** film-story-writing writes it, for the locked genre, with its viewer track. State the identity budget
you inferred ("two faces and one garage") rather than asking for it. The track's after-watch questions stay in the
record: they are the cold watch's, never put to the user. A script the user gave is the story as written: write only its viewer track and cards.

**The model, in the same turn**, or in the next one where picsart-video-rules's `references/HOST.md` has the
story shown on its own first. The film's video model is `seedance-2.5`. Drop a candidate only when
its params cannot hold the film's frame or its runs (film-shot-generation's model steps 2 and 3);
choose another only then, or when the user names one. Ask as the credit offer says
(film-shot-generation's `references/credit-offer.md`): the recommended model first with the film's
price, draft and finish together, then the cheaper choices with what each saves. Never a list of
specs. When only one model is left, after the frame and runs and after the credit offer's price
filters, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) a plain yes on it, with More ways to save beside it, instead of opening the board.

Where the host draws `picsart_model_choose`, open it under the story with the candidates that
survive, in that order, the first one `candidates[].recommended`. The user reads the story before the
board opens, as picsart-video-rules's `references/HOST.md` says.

- The pick is the story's yes unless the user sends a note with it. Where the story was shown on its own
  first, the user's reply to it is its yes or its note, and the model is asked after it, as above. A note about what happens is
  answered as film-story-writing says, and the rewritten paragraph is shown again as the first was: on its
  own first where that is the rule, its yes waited for, then the model is asked as above.
- On the pick, record the model, its take ceiling and its edit and extend siblings, as film-shot-generation
  finds them. One model for the whole film. A Seedance pick (`seedance-…`) also brings in the `sd25-pe`
  skill for Seedance 2.5 or `sd2-pe` for Seedance 2.0, as film-shot-generation's Seedance reference says.

## 4. The shot list

**`picsart_film_shotlist` once, with every scene in one call.** Load film-story-writing before you write
the cards: it turns the approved story into them, and its peak rule marks one card, the `Peak`
line's shot, with the moved face `unguarded` and what shows ("@teo relief, unguarded: the tears
come"), every other face held in; film-shot-generation packs them into runs against the model's ceiling, with one join
sentence on the shot that opens each run. Pass `film`, the model, and the setup's defaults, so the
user never picks from a vocabulary the film has not adopted.

**Use the model's capacity before opening the board.** Load film-shot-generation's Runs method
and its seams reference. Read the selected model's accepted durations and reference limits from
`picsart_model_params`, then pack the ordered shot cards into the fewest runs that fit, across
scene boundaries. Assign run ids only after packing: the board preserves those boundaries, so
one id per beat would lock in needless generations. Several cuts belong inside one generation;
a climax, a close-up, a new scene or "easier to generate" is no reason to split it.

Check each boundary: can the next shot fit in the preceding run within the model's duration and
reference limits? If yes, keep packing; if no, record the limiting constraint. Preserve shot order,
shot lengths and dialogue; do not stretch shots or add filler to reach the ceiling. The final
remainder can be short. A shorter run otherwise needs a specific model limit or the user's explicit
split. For example, six proposed runs of 7, 7, 4, 3, 6 and 3 seconds become one 30-second generation
when the selected model accepts 30 seconds and their combined references fit. The nine shot
cards and their internal cuts stay separate inside that generation.

Write the internal cut pairs and each necessary run edge using film-shot-generation's seams
reference: match action, eyelines and screen direction, keep geography, and carry frames only
for its named exceptions. Fewer generations must preserve this method, not replace the cuts
with one long shot or buy a bridge for every boundary.

- The board approves camera and seconds. It is not a place to rewrite the story: an edit that
  changes what happens is a story note, so rewrite the paragraph first, then open the board again.
- On `shotlist_board_feedback`, **replace** your list with it, runs included. Fields the board does
  not carry (references, prompt versions, trims) stay on the shot by id.
- A long scene held in one shot comes with film-shot-generation' coverage recommendation on its card. Keep
  the single shot only if the user chooses it on the board.
- A card that film-shot-generation flags for a kinetic move on a big face, set on the board or changed
  later, gets one short ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) before the run is compiled: the move as the user set it, or one of
  film-shot-generation' safer versions. The camera stays the user's.
- After a long stretch on one video, offer once to reopen the board to recap what comes next.
  Honour a no without asking again.

## 5. Cast, places and props

**The project folder first**, before anything is generated. `picsart_drive_create_folder` with
`path: "Picsart Plugin/<film-slug>"` and
`children: ["Library", "Assets", "Shots", "Exports"]`. Keep every uid it returns in the record, saved there once the scene folders exist.
Say it once, plainly: "Created Picsart Plugin/the-garage in your Picsart Drive, with Library,
Assets, Shots and Exports inside. Everything this film makes is filed there." Never say it again,
and never list the whole Drive: no `list` without a `folderUid`. Pass the right `folderUid` on
every `picsart_generate` and `picsart_job_status` call of the film, and the project folder as
`projectFolderUid` on every asset call. Pass the project folder's own uid, never a
subfolder's, as `projectUid` on every `picsart_scene_editor` opening too, so its Assets opens on the film. A finished job is filed only when you save it, as
picsart-video-rules's SPEND rule 4 says: save every finished picture and take into its folder before you
show it. Never call a filed file permanent.

**One folder per scene.** In the same step, `picsart_drive_create_folder` again with
`path: "Picsart Plugin/<film-slug>/Shots"` and `children` naming the approved scenes in story order,
`"01 - The garage"`, `"02 - The roof"` (12 a call), and keep their uids in the record. The user opens
the film in Assets and sees its scenes, each with its own takes. Assets reads
each scene's title and place from its folder's name, and a folder cannot be renamed. So when a scene is
added, renamed or moved, every scene whose number or title changed gets a new folder:
`picsart_drive_create_folder` with `name` and the Shots `folderUid`, never `path`, which can hand back the
old folder. Move its takes there with `picsart_drive_move`, put the empty old folder in the trash with
`picsart_drive_delete`, never `permanent`, and write the new uid in the record.

Then film-cast-design's conveyor, in one pass:

1. Only when the plan has a character, draft every descriptor as film-cast-design says, then offer the cast board once
   (film-cast-design, *The starting point*). It is the one stop here and costs nothing; a reply that
   ignores it keeps the story's descriptors. There is no other approval round.
2. Compile each picture with `picsart_film_compile_prompt` (a reference `kind`) and read its
   `check`, then **one SPEND for the whole batch**: every sheet and plate on one
   quote.
3. Dispatch on the yes as one batch (picsart-video-rules, SPEND), with `folderUid` set to Assets, and
   let the batch's card follow the jobs as picsart-video-rules says.
4. Look at each picture (picsart-video-rules, Asset URLs) before anything uses it. A picture that
   passes your check is approved: there is no approval board and no question about it.
5. Each approved asset is cut into views and locked with `picsart_asset_save`, as film-cast-design
   says. A picture that fails your check, or that the user rejects in a message, is a rejected
   picture: save that version as `rejected` and record it as below. The replacement is regenerated
   under its own SPEND, with a new `sheetVersion`.

A person the user photographed is saved as it came: it is theirs.
film-cast-design flags what it cannot settle on its own, about a photo the user brought or about the
film's era. Raise each flag once, as one short ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with the options film-cast-design names. Anything
generated is its own SPEND.

### A rejected cast picture

Treat "Change one", "not her", "profile is not ok", "it's not her", or any no to a cast picture
as a rejection. If several pictures were shown and the target is unclear, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which one
without showing them again; do not regenerate until it is identified.

Before regenerating, call `picsart_asset_save` for the rejected version with `status: "rejected"`,
its original `tag`, `sheetVersion`, `portraitUrl`, `projectFolderUid` and saved asset metadata.
Pass the saved `identityReferences` too. Every new save supplies the user's original photo URLs
there, or `identityReferences: []` when all views are generated. Do not infer provenance from a
view's position; preserve unknown provenance on older records.
Record its tag, version, file uid, URL and all extracted view/panel URLs in the project's
`rejectedAssets[]`, and mark that version's asset row `rejected`. Confirm the save succeeded before
a replacement is generated; on failure keep the local rejected entry and retry the save, never reuse it.
A replacement gets a new version and is locked once it passes your check.

Never show a rejected picture again, including in a comparison, `previousUrl`, an old plan card or
an asset recap. Never pass any part of it as a reference: no full-body front, profile, crop, view
or panel. Rejecting one view rejects the whole sheet unless the user explicitly said otherwise;
record any such exception and keep only the explicitly permitted view separate from the rejected sheet.
Check `rejectedAssets[]` before every display, reference selection, plan and resumed film turn.
Remove rejected references from pending opening frames and shot plans before continuing.

For a person made from the user's own photos, keep those original photos in `identityReferences[]`
and use them as the identity reference for every replacement. Rejecting a generated sheet never
rejects the user's original photos; do not substitute a rejected generated face for them.

### Location references before shooting

Keep the location map. A place in 2 or more runs, or whose scene cuts between walls, gets its wide
and its room map, with or without an animatic, at any length, as film-shot-generation's
scene-pictures reference says; a place in one run gets neither, and its descriptor goes in the
prompt. Without an animatic, generate them from the place's descriptor and pass the approved wide
and map as the place on every run there; no scene picture is bought. With an animatic, every scene
also gets its opening scene picture cut from its wide. Reuse one map per place and time of day; a single outdoor background uses its wide as its
geography. Record the URLs in `scenes[].pictures` and the geography line in `scenes[].geography`.

Compile and verify the required pictures, quote them together with SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), then generate the
independent pictures in a batch. Check each before it is used, including the cast's faces,
opening positions and room geometry where they show. A location reference that passes your check is approved, with no board;
one that fails is regenerated under its own SPEND. Reuse approved pictures already in the record. A real app's
screen is built as a scene layer from the user's screenshots or recording, never generated.

**No still test.** The cast is checked where it first appears, on the scene pictures or, without
them, on the first draft takes, as film-cast-design says.
A cast or prop correction goes through that asset's conveyor only, under its own SPEND.

**The gate into shooting:** the story and shot list approved, every scene in a run has approved
location references (its geography line, and its wide and map when the place recurs or cuts between walls; with an animatic, its scene pictures too), and film-cast-design's gate into a run holds for all its tags, read back from
`picsart_asset_list`. With an animatic, the opening scene picture starts the scene's first run;
without one, the cast's views and the place's wide and map (or its descriptor) do. Later runs use film-shot-generation's
continuity references. No storyboard panels, voiced slideshow or animatic approval is required
without one.

### A storyboard or animatic: on request, or recommended over 30 s

Record it in `requestedPreview` (`kind: "storyboard"` or `"animatic"`, `status: "requested"`,
`by: "user"` or `"recommended"`) and load film-animatic for that work. Record the answer to rule 8's
question in `animaticChoice` (`"animatic"` or `"straight"`); a resume reads it and never asks again.
A recommended animatic the user took is bought under its own SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). A request for a **storyboard** uses
its panel method only: quote and make the requested panels, check them, and SHOW them as
picsart-video-rules says. It does not buy voices, music or a timed animatic. A request for an
**animatic** uses its timed-preview method and voice-over-generation for its sound; quote the
needed pictures and sound with SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), then validate, check and REVIEW the preview as that
skill says. Reuse the approved cast and location references in either case.

The request chooses the work, not permission for an unquoted spend. Apply SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) to every new
charged operation. On approval, set `requestedPreview.status: "approved"` and continue to
shooting; no second shot-selection question is added. Storyboards and animatics are never made
for a film of 30 s or less unless the user asks, never offered as a further gate, and never created on a resume unless the
record or the user asks for one.

## 6. Shooting

Shoot the approved shot list directly, respecting any explicit exclusions the user already made.
Do not ask them to choose the shots again. Use the approved scene-opening images (with an
animatic) or the cast's views, and the continuity references, as film-shot-generation says; never require one generated panel per shot.

**Recheck capacity before the forecast or quote**, including on resume. Reconcile the approved
shot cards, current model limits and planned runs; show the generation count and each run's
seconds against the ceiling. A batch with six items is still six generations. Do not quote
mergeable short runs. If correcting them changes approved run boundaries, show that correction
in the existing approval/quote step; keep the user's explicit splits, shot choices and seconds.
Recompile the corrected runs and their joins, and replace the old quote. Never repack a submitted
or completed job into another paid generation; keep its handle and existing footage.

Before any run is quoted, a shot that film-shot-generation flags for a palette arguing with the film's
scheme gets one short ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with its options.

1. **The forecast, once, before the first video:** runs × each run's seconds at the model's draft
   rate from `picsart_preflight`, plus a margin for repairs, and the finish beside it. It is an
   estimate, not a quote.
2. **Shoot every run as a draft, in one batch**, as film-shot-generation says: the model's draft
   setting or its lowest resolution, with no test run first but its singing close-up. Every independent run is compiled,
   verified and sent together, one call per run: one quote for the batch with the finish priced
   beside it as an estimate, one yes, one monitor. The yes buys the drafts only. Save the record
   with every job handle as soon as the batch is out, and again when the takes are filed. A run that waits for an earlier take (its frames
   are the references) is its own SPEND once that take lands and passes your check.
3. **No film so far.** While takes run, never assemble, cut, open or show the film so far: a landed
   take waits for the others. As each take lands, find its actual cuts and judge it as
   film-shot-generation's takes reference says. That is your technical check, not acceptance:
   every take stays a candidate until the user approves the cut (7). No question between the
   takes and the cut, except one: a take whose first or last second breaks, whose head count
   differs from its card's `visible` (a crowd tag counts as its planned number), or whose face
   changed mid-take, is not cut in. Say what broke and look for a free fix first, as film-shot-generation
   says. When there is none, or it falls short, offer its one re-roll, quoted, as its own SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says).
4. Dialogue is judged in the cut's REVIEW, by ear. Say that the words were not checked against the
   script by a tool.

Shooting is done when every take has landed and passed your check, with its actual cuts, prompt,
quote and handle in the record, and beside them the file it was filed as and every scene it
covers (`runs[].file`, `runs[].scenes`). No take is accepted yet.

## 7. The cut

When the last take lands, film-cutting assembles the film once: every candidate take in story order
with hard cuts, every generation one clip exactly as generated: no split at a run's internal cuts,
no trims, no transitions, padding or freeze frames. The user's own trims and splits are kept and
never recomputed. Check it with quality-review, its cold watch included (quoted first with its own SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) unless
every call is quoted at 0 credits; on a no, the review line says "no cold watch yet"), then REVIEW the whole cut, unasked and opened cold: this is the film's review. Once the user has
replied, say what your check observed in each take. **The user's approval of the cut
accepts every take in it**, and its shots become `final`.

**Notes route by meaning**, as film-shot-generation says: an edit, an extend or a re-roll. A note it
flags as ambiguous gets one short ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) between its two routes. **Each is its own SPEND**, shot as a draft
like the takes: a yes to a run is not a yes to its repair. A note on a seam is not a licence to buy footage: film-cutting's
join repair diagnoses first. A bridge between two runs is its own SPEND too, reviewed as
film-cutting's join repair says. Apply what the user points at, re-cut once and open it again, until
they call it final. After that, change no picture unless they ask.

**The cut is kept in Drive too.** When the cut is first opened, and after every change to it, in
finishing (8) too, save its document with `picsart_drive_upload`: `scene` the cut's URL (the editor reply's
`documentUrl` once there is one), `name: "cut.json"`, `folderUid` the Exports folder. Its clips are
the takes' Drive URLs, so nothing is copied. Write the `url` that save returns to the record's
`cut.sceneUrl`, with `cut.final`, and save the record. A new chat opens the cut from there.

## 8. Finishing

In this order, as film-finishing says: the finish of the draft takes, then colour, then sound.

1. **Finish the approved cut**, as film-finishing says: from each draft's `finalizeDraft` handle
   where it has one, otherwise an upscale or the approved run generated again at the finish
   settings. It is its own SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), after the cut is approved, asked as film-finishing's one
   question: finish the approved takes, or keep the drafts. Then the cut is re-assembled at the
   finish size with the user's trims.
2. **Colour:** ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with three or four looks that suit the film, from the look list in
   `picsart_scene_capabilities` (`sections: ["looksCompact"]`). Applying one is free.
   When the takes look glossy or plastic, as generated footage often does, one option is the
   realism grade, applied as the realistic-color-grade skill says.
3. **Music:** offer it once, only after the cut is final, and never bare: ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) with the brief
   drafted as the background-music skill says, and three exits: generate it, change the brief, or skip. A
   changed brief is redrafted and asked again; a skip is settled for the session. A yes is a SPEND,
   as picsart-video-rules says. Lay the bed as film-finishing says, then REVIEW the film with it, on how it
   sits under the dialogue. A note on its level moves it as the background-music skill says; a different
   track goes back through the background-music skill's brief, with a new SPEND. A film going to festivals
   or dubbing gets film-finishing's sound-team handoff offered once.

## 9. Deliver

DELIVER the final cut once, as picsart-video-rules says. Any further master from film-finishing's delivery
list is confirmed with one ASK before the first is exported. A master in another shape is reframed as the
footage-reframing skill says.
Then film-finishing's archive and disclosure: give the user the disclosure text (every model used,
per stage) and record it, and say generated music's licence is theirs to check before a festival or
a commercial use.

## When something fails

- **Out of credits: zero retries.** Say which step is paused and what it needs against the balance
  read with `picsart_balance`. Keep the record and every job handle. Continue only when the user says
  their credits are there; never poll the balance.
- **A dropped call is not a failed generation**: follow its job as film-shot-generation says.
- **A board that errors on a value** gets the value fixed and the board sent again. A board the
  host cannot draw gets the fallback in picsart-video-rules's `references/HOST.md`, and the gate still holds.
- **Anything else a stage cannot run without** gets one identical retry, then one plain line: what
  you tried, what blocked it, what you need. Never reword and refire.
- **An outage is status, not a decision.** Keep going on everything free, keep the blocked item in
  `openDecisions`, and try again next turn. Never offer a choice the rules already answer, such as
  giving up a lead's consistency to dodge a temporary outage.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `anime-prompting`: `library/anime-prompting/GUIDE.md`
- `background-music`: `library/background-music/GUIDE.md`
- `film-animatic`: `library/film-animatic/GUIDE.md`
- `film-cast-design`: `library/film-cast-design/GUIDE.md`
- `film-cutting`: `library/film-cutting/GUIDE.md`
- `film-finishing`: `library/film-finishing/GUIDE.md`
- `film-shot-generation`: `library/film-shot-generation/GUIDE.md`
- `film-story-writing`: `library/film-story-writing/GUIDE.md`
- `footage-reframing`: `library/footage-reframing/GUIDE.md`
- `quality-review`: `library/quality-review/GUIDE.md`
- `realistic-color-grade`: `library/realistic-color-grade/GUIDE.md`
- `scene-building-basics`: `library/scene-building-basics/GUIDE.md`
- `screen-recording-layouts`: `library/screen-recording-layouts/GUIDE.md`
- `sd2-pe`: `library/sd2-pe/GUIDE.md`
- `sd25-pe`: `library/sd25-pe/GUIDE.md`
- `voice-over-generation`: `library/voice-over-generation/GUIDE.md`
