---
name: film-shot-generation
description: Plan, generate, check and repair a film's shots - video models narrowed, shots packed into runs, key frames drafted, every prompt compiled and verified, notes routed to an edit, an extend or a re-roll. Use when a film's shots are planned, generated, checked or repaired.
---

# Film shots

Author every shot on its own; generate them together. The unit of generation is the **run**: as
much of the film as fits one generation at the model's ceiling, scenes included. The model makes
the cuts inside it. The cuts it actually made are found and checked against the plan, and the
take goes into the cut whole, as generated (film-cutting). Read these
before the step:

| File | Read it before you… |
|---|---|
| `references/seams.md` | write how one shot meets the next, or where one run meets the next |
| `references/camera.md` | choose or write a shot's camera move |
| `references/realism.md` | write a shot's action, sound and what persists through a run |
| `references/scene-pictures.md` | make a scene's wide, scene picture or room map |
| `references/references.md` | put a run's reference images together |
| `references/takes.md` | check a take's cuts, its first and last second and its head count, or judge one |
| `references/repairs.md` | act on a note about a take |
| `references/credit-offer.md` | choose the model at a project's first paid video step, where the host says to offer cheaper models |
| `references/seedance.md` | compile, repair or extend anything on a Seedance model (`seedance-…`); then load the `sd25-pe` skill for Seedance 2.5 or `sd2-pe` for Seedance 2.0 |

## The model

One video model shoots the whole film (only runs where someone sings may need another: Singing), and the runs are packed against its ceiling, so choose it
before the shots are planned.

1. Narrow the video models with `picsart_model_catalog`: `mode: "video"`, `purpose: "generate"`,
   `concise: false`. Keep the rows whose `supportedAspectRatios` hold the film's ratio. Edits,
   extends and upscalers are out. Never filter on `acceptsImage`: the catalog marks models that
   take reference images as text-to-video (every Seedance), so the filter hides them. A model
   takes the cast's views when `picsart_model_params` lists `imageUrls` or `startFrame`. A use case
   or host that names its candidates or the film's model replaces this narrowing; steps 2 and 3
   still run on what it names.
2. Read `picsart_model_params` on each model that survives. Keep only those that hold
   **several cuts inside one generation** at the finish resolution and take enough reference
   images for a run. Note each one's draft setting (Seedance 2.5's `draft`) or, without one, its
   lowest resolution: the first batch is shot at it. When the story has spoken lines or sounds, rank first the models whose catalog description says
   they generate synchronized (native) audio, without dropping the others: the takes are born with
   their lines, and a speech longer than a run spans several runs, its face and voice checked across
   them (`references/takes.md`). The catalog names no speech language, so a line not in English is
   a risk said before the runs are planned and heard in review, never a filter.
3. For each one kept, find its edit and extend siblings: the `picsart_model_catalog` rows (`concise: false`) from the
   same provider with `purpose: "edit"` that edit or extend a clip. Repairs use them.

## Runs

**Packing.** Read the model's ceiling and accepted durations with `picsart_model_params`; never
from memory. Pack the ordered shots into the fewest runs that fit. A scene change, a climax, a
close-up or a hunch that a shot works better alone is not a reason to start a run. Merge adjacent
runs that fit together, and say which you merged. A singing run is never merged with one that is not (Singing).

**Durations.** A shot's `sec` is its length in the cut. A run's generation length is the sum of its
shots' `sec`, snapped up to a duration the model accepts. That is the run's `genSec`. The take
plays whole in the cut and nothing trims it unless the user does, so the prompt describes the
action from the first frame to the last: no calm beat padded at either end. Inside a run, the
silence after a line and a designed tail hold play as screen time.

- The ceiling is a packing limit, not a shot length. Never merge several short actions into one
  long shot to fill a run.
- Dramatic shots run three to eight seconds, action shorter. A shot over 8 s carries its reason;
  over 12 s it is a deliberate long take.
- A scene of more than 12 s held in one shot gets a recommendation of two to four shots of
  coverage, with what is lost without it written on its card.

**The cut-by-cut pass.** Walk each scene's neighbouring shots as pairs and write the pair's rule into
both blocks (`references/seams.md`). Then four checks on the cards, fixed on the card before
anything generates:

1. Two shots of the same subject in a row are two sizes apart.
2. Where a look answers something, the gaze and the thing are on opposite sides of frame.
3. Screen direction holds through the scene, unless a shot toward or away from camera turns it.
4. No three shots in a row share both their size and their camera move.

**The run pass.** Give every shot its run and every run its ordered shots, planned cut times (running
sums of `sec` from zero), generation length, join sentence and ordered references. Planned cuts are
requests: the model cuts near them, not on them. If the cards stop fitting the approved plan, or an
edge falls on a rest, propose the fix; never move an approved edge in silence.

A run that changes a place or a person's state makes later runs wait for its accepted take: their
frames of the change replace the clean pictures they contradict.

## Key frames

A video that buys footage is first seen as its cheapest draft video, as picsart-video-rules's rule on
generated footage says: 30 s or less never gets stills unless the user asks for an animatic, and over 30 s only
an animatic the user took has them. A recurring place's wide and map are not key frames: they are
made at any length (`references/scene-pictures.md`). Run `scripts/keyframes.py` on the plan's beats, with `animatic: true`
only for that choice (and `requested: true` when the user asked for it): without
it, it answers `stills: false` and `ready: true`, and the draft video is quoted. With it, it names
each key point (the hook, the turn, the payoff, and the opening of every generated beat), says
which of them the user's own footage already shows, and how the video reuses each still; run it
again with the stills before the video is quoted, and `ready` stays false until every generated
beat has an approved still.

- Without key frames, a run opens from the locked cast's views and its place's wide and map (or a
  place photo the user brought) with its compiled prompt; a start frame is only the last frame of the take it continues, which costs nothing.
- An animatic's scene pictures are its key frames (`references/scene-pictures.md`).
- Outside a film, make a key frame the way a scene picture is made: at the video's frame, from
  full-size references. A crop of a screen recording is a low-resolution frame, never a reference.
- **An approved key frame is used, not thrown away**: it opens its generation as picture 1 of
  `imageUrls`, or travels as a `FRAME REFERENCE` (`references/references.md`). A still nothing in
  the video will use is not a key frame.

## Compile and verify

Every prompt is compiled by Picsart and passed to `picsart_generate` **verbatim**. The camera,
lighting and acting language, the house lines and the templates are the compiler's; a paraphrase
renders worse. This holds for one shot made for another use case too, such as a screen video's
generated opening: it goes through these steps like a run.

1. **Compile** with `picsart_film_compile_prompt`: `kind` (`run` for a video, `still` or
   `scene-picture` for a picture, `map`, `edit`), the `model` the prompt is for (its compiler
   wording follows some models, as `references/seedance.md` says for Seedance), the world's `look`
   ids (with `look.scheme` and `look.hue` when the setup has them), and what only you can write.
   On a Seedance model, load the `sd25-pe` skill (Seedance 2.5) or `sd2-pe` (Seedance 2.0) before
   the first compile of the film and write these inputs by it:
   - `scene`, `geography` (one line, identical in every prompt of the scene), and `space`:
     foreground, midground and background, all three named;
   - `cast`: everyone who ever appears in the scene, each with a `tell`, the saved `voice` and its `language`; and `castPresence` whenever someone in
     `cast` is not in the opening frame: where they are and when and how they enter ("Tobin is
     outside; he walks in through the garage door, frame-left, in shot 3"). The prompt counts
     every cast member from the first frame, and only this line keeps a latecomer out of it;
   - `images`: every reference numbered, each with its job;
   - `shots[]`: `sec`, `subject`, size, arrangement, angle, `fov`, `focus`, `composition`, `move`;
     `visible`, every person in frame by name, each with a performance (a two-shot or an OTS
     needs two names, `subject` and one more);
     `performances` for every person in frame (`action`, `emotion` with the intensity film-story-writing's
     peak rule sets, `gaze` on a named target), each written as what shows ("a soft smile, eyes on
     her"), never as a negation ("not angry", "no tears"): the model renders the word it reads;
     the shot's own `speech`, beside `performances` rather than inside one (`name`, `line`,
     `delivery`); and the pair's cut rule in its `extra`;
   - the shot's sounds and any music in its `audio`; anything more in `extra` or
     `filmConstraints`, in your own words.
   - `model`: the id the run will generate with, so a prompt longer than that model takes is
     refused here, before the plan, not when it runs. The draft and the finish share it: a draft is
     the same model at its draft setting, and a finish sends the model either no prompt (a draft's
     `finalizeDraft` handle, an upscale) or this same one again.

   A preset slot you leave empty compiles to a neutral default (a light's direction) and `notes` names it: read the notes, and pass the slot only to change it. The second person of a
   two-shot is no such default: it comes from the shot's `visible` list, or `slots.second`, and the
   call is refused without one.

   **Pin what the model would re-infer.** It guesses every unstated fact frame by frame, and the
   glitches come from those guesses. In `extra` and the performances:
   - a moving mechanism states its fixed geometry once (the hinge side and swing of a door, the
     grip and stroke of a tool) and every action names its instrument: water pours from the kettle,
     never "she pours" from a bag of beans;
   - list what may move (people, tools, the camera) and pin the rest still; every spark, smoke or
     sound has an owner on frame or a cause off it, or the model invents one, usually the nearest
     person;
   - one primary action per person per shot; a change of tool is its own written step.

   **Every shot passes its `fov`, `focus` and `composition`**, whether the card's value was seeded
   or changed: the setup carries no focal length, so a skipped lens leaves the model choosing one.
   An `auto` focus or composition writes nothing. A card from an older board may carry an f-stop
   as `aperture` instead; pass it as it came. A light writes a line only when the user changed it, and then every
   shot of its scene carries the scene's colour temperature and dark side in its `extra`, as
   film-story-writing sets them; a palette other than `auto` always does.
2. **Verify: compile with `verifyWith`, then read the check in the result's `check` field or, if the result has none, in its `check:` lines in `notes`.** The check is
   `picsart_film_verify_prompt` already run on that prompt and its `blocks`, against what you pass
   in `verifyWith`: `approved` from the approved board (its lines, never the ones you typed into
   `speech`), `request` with the other arguments you will send to picsart_generate (`generateAudio`,
   `imageUrls`), `film` with the saved assets, their `identityReferences` and views, and `limits` from
   `picsart_model_params`. Never retype the prompt into verify. On FAILED, follow its errors (the `check error:` lines in `notes`) or call
   `picsart_film_verify_prompt`, then fix the inputs and compile again; a check whose `skipped` names the board, the lines or the reference
   budget has not checked them, so compile again with them before anything is paid. Call
   `picsart_film_verify_prompt` yourself also for a prompt changed after compiling. The
   checks cover what is string matching and arithmetic. It does not judge the writing: read every character's
   action, emotion and gaze, the entrances and exits, the props, the cut motivation and the joins
   yourself.
   - `kind` decides which house lines are required and which are forbidden (a still with a shutter
     angle or a soundtrack is as wrong as a run without them); `resolvedKind` names the rules that
     ran (`still` runs as `scene-picture`, `portrait` and `profile` as `sheet`).
   - The approved `cast` is everyone who appears at any point, latecomers included: counting only
     shot 1 is the usual mistake. A silent shot carries `dialogue: []`, never an omitted field.
   - It also checks each approved line reproduced exactly and in order, each speaker's saved voice
     in full, a line against its shot's seconds, quotation marks around anything but the approved
     line (the model speaks them aloud), the reference budget with every named character's views
     among them, the banned performance adjectives, and blocks that describe another shot.
   - An `extra` object merges over the top-level keys as a host merges it; a key given twice with
     two different values is refused. Without `approved`, the prompt-level checks still run and
     `skipped` names the rest. It never flags text for being unrecognised.
3. **A palette warning stops the dispatch.** When the compiler's `notes` say a shot's palette
   argues with the film's scheme, nothing is generated from that prompt. Flag the shot with its
   three options: keep the palette, drop it to `auto`, or swap it for one inside the scheme.
4. **A failure is fixed at the source**: the inputs corrected, compiled again, verified again. A
   finding on a user-owned value (a shot's seconds, a line, a lens, a light) goes back to the user,
   never quietly changed. A prompt changed after compiling is compiled again; an old token never
   covers new text.

Never paste a descriptor into a run prompt: the references carry identity, and the prompt names
them by number. Prompts describe what is there, not a list of negatives; a video takes no negative
prompt.

## Voice

- The film keeps the sound its takes are born with. Native audio is on for any run with a line or a
  sound the scene names (effects, ambience); off only for a run meant to be silent or under music alone.
- **A run with lines is never shot silent to add the voice later.** On a model that lists
  `generateAudio`, `false` leaves the take with no sound track, and a voice laid on afterwards drifts off
  the lips; a model without that setting ignores it and may still make sound. Its lines are written as spoken,
  never as mouthed. A run with lines has the model's sound off only for a restyle that keeps its source's
  voice, a dub, the user's own recording, or a silent video the user asked for.
- Every speaking block carries the speaker's saved voice line verbatim, repairs and extends
  included. Emotion and loudness go in the delivery.
- Every line has a beat of silence after it inside its shot. A line running into the cut fails.
- A shared run and a voice line do not guarantee one timbre across takes. Listen for it in review.

## Singing

When someone on screen sings, a person or a cartoon character, in a music video or in one scene.
**The mouth follows a song only when the video model is given that song.** A prompt that only says
"singing" makes a mouth that moves to nothing, and cutting it differently does not make it sing. A
model that redraws the mouths to a clip's sound is a paid repair, never the plan.

1. **The song is final first.** Its words, voices and cuts are approved before a singing shot is
   quoted: a changed song makes those shots again.
2. **The model takes audio.** For the runs where someone sings, keep only the models whose
   `picsart_model_params` list `audioUrls`, and read how many seconds each accepts. "Makes sound"
   is not enough: the model must take the audio together with everything else the run will send (its
   references, its opening picture, its frame and length).
   - `picsart_model_params` lists each input alone, never which ones shut each other out, so before you
     offer the model `picsart_preflight` a run with the planned inputs together: a piece of the song no longer
     than a run, and any picture you already have in place of each one not made yet. It is free and makes
     nothing. An `errors` line saying an input "is not available here" means the two cannot go together.
   - With only the whole song at hand, send that: an error about its length is not a refusal of the
     model, because each run sends only its own piece.
   - Some refuse `startFrame` beside `audioUrls`: there the opening picture goes first in `imageUrls`,
     named as the start frame in the prompt, or another model shoots the run.
   - Among the models that fit and hold the look, take the cheaper per second, and price the seconds
     of singing at its rate before you offer a plan.
   - Once the real inputs exist, `picsart_preflight` the run again with them before you quote it.
3. **Each singing run gets its own piece of the song**, as `audioUrls` in `extra`: the seconds it
   shows, as long as the run. It holds only singing shots: a shot with dialogue, or with a sound the cut
   keeps, goes in a run of its own. Send the singing voice alone when you can separate it from the
   music. The words sung there are the shot's `speech`, with a `delivery` that says they are sung; its
   `audio` says that the supplied audio is that singer's voice, that the mouth sings exactly its
   words in time and stays closed when it is silent, and that no other voice is added.
4. **One singing close-up is shot first, alone.** It is one of the video's own runs, a short one with
   the singing face close up, as a draft, so it is not bought twice. The user watches it with its piece
   of the song and says whether the singing convinces. Quote the other singing runs only after that
   yes. A first shot made without the song proves the look, never the singing.
5. **Check it before you show it**: the take's sound matches its piece of the song, and stills at sung
   words show the mouth open. Stills never prove the timing, so ask the user to watch it play.
6. **In the cut the song plays once**, as one track. Every singing take is muted and starts where its
   own piece of the song starts. A dance or wide take under the song is muted too, or music the model
   made up plays over it. Dialogue and the sounds the cut keeps stay on.

**When they will not really sing** (no model takes the song, the credits do not reach, the user
prefers cheaper shots), say so before the quote, in plain words: "They will dance, but they won't
sing: their mouths won't follow the words." Never soften it to "the lips may not match every word".
Offer what does sing beside it, priced: a shorter video sung all the way, or singing in the key
moments with wide dance shots between them.

## Dispatch and follow

- `picsart_generate` is asynchronous, and a batch of runs goes out as picsart-video-rules says: one call
  with one `items` entry per run, sent before you follow any. The call passes the model, the
  `folderUid` the shots are filed in and the shared `aspectRatio`; each entry passes its run's
  compiled prompt, `imageUrls`, `duration`, and model-specific settings in `extra` as
  `picsart_model_params` names them. **Every reference
  travels in `imageUrls`**, and no other image parameter is set: a frame travels as picture 1 of
  `imageUrls`.
- **Runs are shot as drafts, all in one batch**: at the model's draft setting as
  `picsart_model_params` names it (Seedance 2.5's `draft: true`, 480p), or else its lowest
  resolution. The user sees the whole cut quickly, for a fraction of the finish. There is no test
  run before the others, except the first singing close-up (Singing). A run keeps its `genSec`, its compiled prompt and its references: the
  finish uses them. A repair made while the draft cut is reviewed (an edit, an extend, a re-roll)
  is shot as a draft too, and finished with the rest. A model with neither a draft setting nor a
  lower resolution shoots at its finish settings, and its takes need no finish.
- **The quote is the draft batch, with the finish beside it as an estimate.** Once a draft returns
  `finalizeDraft`, preflight that handle's actual arguments before the finish quote; before the
  handle exists, label its finish price as an estimate and state any unsupported resolution. One yes buys the
  drafts. **The finish is a second spend with its own yes, after the user approves the draft cut**,
  as film-finishing says: a draft that returned `finalizeDraft` is finished from it (the same take
  at the finish settings, not a new roll; an edit or extend draft finishes on its base model, as
  the handle says); otherwise an upscale, or the approved runs generated again at the finish
  settings with their saved prompts. A draft can be finished from its handle for 7 days; an older
  one is generated again.
- The batch's own card follows its jobs and reports back, as picsart-video-rules says. Label each run's
  entry with the run's shots.
- **A dropped or timed-out call is not a failed generation.** The job is usually still running and
  charging. Check it with `picsart_job_status` on its handle as picsart-video-rules says, passing the
  `folderUid` again; never submit it again. Once COMPLETED, `drive.filed: true` means the outputs are
  already saved. Otherwise, without a card, save only outputs absent from `drive.filedOutputs` into
  Shots with `picsart_drive_upload`; a card saves the missing outputs itself. Check each `batch` row the same way.
- **Where Shots has a folder per scene, every take ends in its scene's folder**: upload it there, named for
  its shots (`1A-1B.mp4`, a later take `1A-1B take 2.mp4`) if it is missing. Any take already saved into Shots, a draft or a
  finished one, is moved there with `picsart_drive_move`, never uploaded again. A run that spans two scenes goes to the one it starts in.
- **A take that covers several scenes says so.** One file holds them all and is filed once, never copied into the
  other scenes' folders: a copy would count as a second take. Name it for its first and last shot, so both scene
  numbers show (`1A-2B.mp4` holds scenes 1 and 2). A take that was saved under another name keeps that name. Either
  way the use case's record lists every scene the run covers beside the file it was filed as, and that record,
  never a scene folder that is empty, says whether a scene is shot.
- A job still running at the end of a turn: say what is running and that you will pick it up. A
  batch that lands is checked and judged in that turn (`references/takes.md`); the user reviews the
  takes inside the cut, when the use case says.
- **No take is shown before its ends and its head count pass.** Stills of its first second, its
  middle and its last second (`picsart_media_video_stills`, free), every person on them counted
  against the shot card's `visible` (a crowd tag as its planned number; a take with no card against
  its planned people). A take that fails is not shown as done: say what broke and
  where, and look for a free fix (the next rule). When there is none, or it falls short,
  offer the one re-roll of its run, quoted, with the go-ahead the use case asks for a repair; never
  re-roll silently (`references/takes.md`).
- **Look for a free fix before you quote a paid repair** (an edit, an extend or a re-roll), whether
  your check or the user found the defect. Go through the footage the user already paid for: the
  earlier takes and drafts of this film, and the rest of this take. Look at the frames, and see
  whether another take, a cutaway, a crop, a small shift in time or a colour change in the scene
  fixes it.
  - **It fixes it and nothing is lost:** make it, and say what you changed.
  - **It fixes only part of it, or something is lost:** offer both in one message, the free fix with what it
    leaves out and the paid repair with its price.
  - **It cannot fix it:** say in one line what you looked at and why it does not work, then quote.

  When the defect comes from your own choice (the model, the method, the prompt), say so and
  recommend the free fix first. Something new the user asked for is priced apart from the repair, so
  they see what each one costs.

## Traps

- A run shot as a test before the others, unasked: it is bought twice. A first singing close-up is one
  of the video's own runs, so it is not.
- Singing shots quoted before the model has been given the song.
- The first batch shot at the finish settings when the model has a draft setting or a lower
  resolution: the user pays the full price before seeing the cut.
- Finishing a take before the user approved the draft cut, or on the draft batch's yes.
- A Seedance draft generated again at the finish settings while its handle is still valid: it is
  finished from the handle.
- Shooting shot by shot, or splitting runs for emphasis when the same shots fit fewer runs.
- Treating the model's ceiling as a reason to make one long shot.
- A prompt typed by hand, or a compiled one edited without compiling again.
- A verification pass read as approval of the footage.
- A panel pointer, a contact-sheet thumbnail or a low-resolution frame sent as a reference.
- A reference passed outside `imageUrls`; an identity or wardrobe view left out; references reordered without
  compiling again.
- The geography line dropped, so people swap sides between shots.
- Readable text asked of a video or a still. Signs and screens are added in the edit.
- Resubmitting after a dropped call instead of checking its job.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `film-cast-design`: `../film-cast-design/GUIDE.md`
- `film-cutting`: `../../../edit-footage/library/film-cutting/GUIDE.md`
- `film-finishing`: `../../../edit-footage/library/film-finishing/GUIDE.md`
- `film-story-writing`: `../../../make-scripted-video/library/film-story-writing/GUIDE.md`
- `sd2-pe`: `../../../generate-media/library/sd2-pe/GUIDE.md`
- `sd25-pe`: `../../../generate-media/library/sd25-pe/GUIDE.md`
