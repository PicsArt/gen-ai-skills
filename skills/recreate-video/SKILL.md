---
name: recreate-video
description: Rebuild a reference video as an editable animated scene with its layout, timing and motion, with the user's own photos and text. Use for "make a video like this one", "recreate this ad", "reuse my own ad" or "copy this animation", or a reel re-performed by a new actor, in any language. Commands /swap-ad-content. Not for editing the user's own footage, nor a video from a description alone.
metadata:
  uses: reference-fragment-matching, motion-tracking-from-video, asset-audit, motion-review, scene-building-basics, quality-review, background-music, music-scoring, film-cast-design, film-shot-generation, ai-presenter, voice-over-generation, speech-aware-cutting
  optional: asset-audit, motion-review, background-music, music-scoring, film-cast-design, film-shot-generation, ai-presenter, voice-over-generation, speech-aware-cutting
  title: Recreate a video
  short-description: Rebuild a reference video with your own photos and text
  argument-hint: '[reference video, your photos and text]'
  starter-prompt: Recreate this reference video with my own photos and text.
---

**Short commands.** When the first word of the user's message is exactly `/swap-ad-content` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Recreate a video

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), give `useCase: "recreate-video"`: the answer leads with what this job reads and names the rest in one line.

A reference video is flat pixels: nothing in it says how it was made. This use case measures it,
fragment by fragment, and rebuilds it as a scene the user can edit, with their own content. The
result reproduces what the viewer sees, not the original project.

Read picsart-video-rules first. One job: a reference video in, an editable scene that matches it out.
Measuring and checking go as reference-fragment-matching says, with no SPEND gate.
The SPENDs here are artwork or music you choose to generate.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.

| Stage | Gate | Skills |
|---|---|---|
| 1. Take the reference in | ASK | — |
| 1b. Map the content to the reference's slots | ASK | — |
| 1c. Where the decorations come from | ASK, SPEND | — |
| 1d. People on screen | ASK, SPEND | film-cast-design, film-shot-generation, ai-presenter, voice-over-generation, speech-aware-cutting, motion-tracking-from-video |
| 1e. Swap the brand | — | — |
| 2. Read it and check the scope | — | reference-fragment-matching |
| 3. The fragment plan | ASK | reference-fragment-matching |
| 4. Measure each fragment | — | reference-fragment-matching, motion-tracking-from-video |
| 5. Build each fragment | — | reference-fragment-matching, asset-audit, scene-building-basics |
| 6. Check each fragment | — | reference-fragment-matching, motion-tracking-from-video, motion-review, quality-review |
| 7. Join the fragments and lay the sound | SPEND | reference-fragment-matching, scene-building-basics, background-music, music-scoring |
| 8. The user reviews | REVIEW | — |
| 9. Deliver | DELIVER, ASK | — |

For generated replacements, follow picsart-video-rules's Image generation and supplied photos:
keep its image default or the user's explicit model, and pass the supplied original photo in
each replacement's actual `imageUrls`. Carry it through subsequent shots; a description or
generated character sheet alone is insufficient.

## 1. Take the reference in

ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for what is missing, in one question, with every file in one upload panel, as picsart-video-rules
says (Asset URLs):

- **the reference video**;
- **which part**, when it is longer than the part they want: a start and end time;
- **their own content** for the places the reference shows photos, clips, logos or text. When they
  name a folder or file of theirs, find it first (on their computer, as picsart-video-rules says
  under The user's computer, or in their Drive) and map from what is there. Only when they have
  none, and say so, the scene gets plain stand-ins in each of those places: a colour box of the same size, and the text
  the reference shows. Never the reference's own pixels, as the reference-fragment-matching skill says;
- **whether the reference is theirs**: their own template, ad or video. It decides the sound (below)
  and where the decorations can come from (stage 1c).
- **whether the people are recast**, when the reference shows people talking to camera: generated
  actors in their place, saying the same script under the same graphics. It is a choice per person
  on screen, each a slot of the scope line: one can be recast while another keeps the user's footage.
  Each person recast is made in stage 1d. A person the user declines, with no footage of theirs,
  takes a stand-in, and nothing of them is generated.

**The sound.** When the reference is theirs, its soundtrack is the default: it is laid under the
recreation from the hosted reference in stage 7. When it is not, the reference's music is someone
else's: offer no sound,
music made as the `music-scoring` skill says when the video has no speech, or a bed under speech as
the `background-music` skill says (a SPEND), with or without the reference's sound effects remade,
or the user's own music, received with `picsart_drive_upload_ask` (`accept: 'audio'`).

**The words.** When the reference speaks, its lines come from a timed transcript: the one the
user gives, when they give one, else `picsart_media_transcribe` with word times, before any line is
written. When the reference is theirs, that transcript is the script, written out at once: each line keeps its words and its start time, and only what the user
named changes (a name, the brand, swapped as stage 1e says). A swapped name is chosen to fit the line's time, and a line that
grows past its slot is said back to the user, never fixed by stretching the video. When the
reference is not theirs, its speech is someone else's: the script is the user's own, written to the
same beats and times, as edit-footage's remix job says, when it is among your skills.

**Generated or stand-in.** When the user has no content for some slots and says so, the choice is
a line of stage 1's closing question (**Close stage 1 with the brief and the scope**), in its
generated and stand-in slots, once for all of them, never an ask of its own: generate them, keep the
stand-ins above, or a mix, named piece by piece. Recommend generating when the brief is a full recreation (the
whole video, new actors, other languages): there a stand-in reads as a missing piece, not a
placeholder. Recommend stand-ins when the user is checking layout and timing, or will send their own
content later. The people are made in stage 1d and the inserts as reference-fragment-matching's
`references/slot-census.md` says under When the pieces are generated; a product shot still takes a
stand-in or their own photo, as stage 1d says. Everything generated is quoted after the
fragment plan, one quote per stage, as stage 1d says.

**Close stage 1 with the brief and the scope.** Before anything is measured, write the brief in three
short lists: what the user **said**, what you **read** off the reference, and what you **assumed**.
Then the scope, one line with its slots: "Locked: what stays as it is; rebuilt: what I rebuild;
generated: what is made new; stand-in: what stays a placeholder; brand: whose brand it shows".
ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the next real decision before starting, with the brief and the line in it: which part, a
missing file, or which people are recast, never a yes on its own (picsart-video-rules, Asking).
Every question stage 1 asks carries the brief and the
line, the first included, whatever else it asks (which part, a missing file): a missing answer is an
assumption until the user gives it, and an answer that changes the scope shows the line again. A choice another stage settles about the scope
(what stays locked, generate or stand-in, the brand) is a line of this one question, never an ask of
its own. Reading a talking reel as its graphics alone, when the user wanted its
people recast, is the costliest misreading here, and this line is where it shows.

**The lock list.** By default the reference's line order, every line's duration and its edit (cuts,
shot order, shot lengths) are locked, and its script too when the reference is theirs (above): only what the user named changes (the actor, a
name, the language, the brand, swapped as stage 1e says).
A recast actor's takes never keep the reference's timing
exactly: whether they set it (the cuts, shot lengths and line times move to fit them, as stage 1d's retime does) or the reference's cuts
stay (each line's take fitted to its shot, one that does not fit asked as a length note) is a lock change: a line of
the scope question above, the first recommended.
Write the lock list into the project record before any build, with
what the user unlocked. A length note from a prompt compiler, a model or
the user's last try (a minimum or maximum line length) never changes a line on its own: do not pad,
merge, group into one take, reword, speed up or slow down a line, or stretch a take or a shot, to
meet it. Say back the note and the lines it hits, with the choices (another voice route, their own
wording, a line left as it is), as above. Any other change, however
small it seems (a rewritten line, a shorter shot, a dropped beat, a spoken change carried into on-screen text), is never made by default, listed among the changes, offered as "unless you
say no" or "I'm assuming yes", or made and reported after: it is a question, with its reason, in the scope line of "Close stage 1 with the brief and the scope",
answered with that one question, never asked on its own. A lock change found later (a beat stage 2
cannot rebuild) is asked where it is found, as stage 2 says. In unattended pace a lock change is a
blocking `openDecisions` entry, never assumed; express pace never takes one as a recommended answer, it stays a question. A name or line changed in speech is not changed on screen unless the
user said so, and never assumed: on-screen text that would change is a question in that scope line,
recommended kept as it is. Under each line replaced in speech, the reference's soundtrack, music included, is cut out
(stage 7): say so among the changes.

## 1b. Map the content to the reference's slots

Take stage 2's sheet of stills now and list the reference's content slots: each place
it shows a photo, a clip, a logo or a block of text, in order. Match the user's content to them.
When something does not fit, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) one question about it and recommend an answer:

- **a different count**: 4 clips for 3 photo slots, or 3 photos for 5 slots: which to drop, or which
  slot repeats;
- **a still where the reference has video**: hold the still, or give it a slow push;
- **a different shape**: a portrait photo in a landscape slot: crop to the slot, or fit inside it.

A slot the user sent nothing for is filled from their files or a plain stand-in,
or the generated insert stage 1 approved,
never cut from the reference, even when the reference is theirs: that choice is a question in the stage 1 scope line,
never listed as a change or assumed.

## 1c. Where the decorations come from

Decorations are what is not content: stickers, doodles, badges, shapes, frames. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once, for all of
them, with a recommendation:

- **cut from the reference**, recommended when the reference is theirs, as reference-fragment-matching
  says: decorations only, offered as the recommended answer, never as "unless you send
  replacements";
- **redrawn as vectors** from the stills: the only route when the reference is not theirs and
  nothing is generated;
- **the user's own artwork**, a cut-out PNG or SVG they send with `picsart_drive_upload_ask` (`accept: 'image'`);
- **generated** with `picsart_generate` on an image model: the only route that always charges, so
  it is a SPEND, quoted for every decoration at once as picsart-video-rules says.

## 1d. People on screen

When a slot shows a person on camera, the user has no footage of them and has not declined that
person's recast in stage 1, that person is generated,
and made as a character first: draft them, offer them on the cast board, generate and lock their
sheet as film-cast-design says, before any take. The user confirms the sheet. A look they pick, in
chat or on the board, is saved at once to the project record with that person, and passed on every later generation of
them: in `imageUrls`, beside any photo of them the user supplied where the model takes both
(`picsart_model_params` says), or as the `startFrame` on a route with no `imageUrls`. Where `imageUrls`
takes one image and the user supplied a photo, the photo goes and the look is left out, or ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for a
compatible model, as picsart-video-rules says. A `startFrame` stays the approved look: the photo takes
its place only when it is that frame (same framing and ratio), otherwise ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for a route that takes
both. With no supplied photo the look goes alone. A
lip-sync take that takes one image gets the checked portrait made from the look, or the supplied
photo when the person came from one.
A supplied photo stays in `identityReferences` as picsart-video-rules's Image generation and
supplied photos says; a generated look never goes into `identityReferences`. Here, only settle who is generated and describe
them; nothing is quoted or generated until stage 2 has checked the scope and the user has approved
stage 3's fragment plan. Then quote one stage at a time (picsart-video-rules, SPEND): the
sheet, then the takes for the fragments the plan keeps, then the mattes; each quote names each item and its price, with every paid input
the route needs: the portrait (or start frame) made from the locked views where a take starts
from one, and the voice lines where the
lip-sync route or an off-camera line needs them (ai-presenter), and a matte for each take shown cut
out (one video segmentation run per take). Make them before stage 5 builds
those fragments. Every take of them starts from the locked views,
never from a one-off portrait. Their spoken lines are the script from stage 1 at its times; a take
that speaks is made as ai-presenter says, its Pace gate against the reference included, and the picture's clips as film-shot-generation says.
A changed line spoken off camera (narration over product shots) is replaced too: in the presenter's
voice where there is one, as ai-presenter says of an off-camera line, else as a voice line made as
voice-over-generation says, and quoted with the rest. A
product shot with no footage of it is not made here: it takes the stand-in stage 1 says, or the
user's own product photo in the slot. When
the reference is all live action with no layout to rebuild, this is not a recreation: carry it on as
edit-footage's remix job, which routes talking heads and skits to generated takes. When the
reference is theirs, say so in the hand-off, with the stage 1 script as their script (the transcript
with only the changes they named): the remix job keeps those lines as the user's own, and its
transcript only times them (its Read the structure). Name each person whose recast the user
declined: the remix keeps their footage and makes no generated presenter of them. A declined person
with no footage of theirs is no remix: the reel stays a recreation, with a stand-in in that slot.

When the people of a talking reel are recast, the takes replace the reference's footage. When the
user kept the reference's cuts (the lock list), steps 3 and 4 are skipped: each take is fitted to its
shot with no map, and a take that does not fit is a length note. Otherwise the scene is fitted to
the takes, in this order:

1. **One speaking take per scene**, from the locked sheet, saying that scene's lines of the stage 1
   script, aimed at the reference's times.
2. **A matte per cut-out.** Where the reference shows the person cut out over the graphics, run a
   video segmentation model from `picsart_model_catalog` on that take. Read its parameters
   (`picsart_model_params`) and ask for a cut-out with transparency; when it returns an opaque video
   or a mask alone, apply the mask to the take as its alpha matte (the scene's `mask`, read with
   `picsart_scene_capabilities`), turning a black-and-white mask into alpha first (the
   `channel_to_alpha` effect). An opaque take with no matte is never laid over the graphics.
3. **Tighten the pauses.** Cut the take's dead air as the speech-aware-cutting skill says, choosing
   the cuts that fall where the reference cuts shots, where a jump cut is already expected. The
   scene is timed to the cut take, so this comes before the map.
4. **Retime the scene to the cut take** with `scripts/retime_map.py`; a take never lands on the
   reference's times. `map` builds the timing map from each line's start and end on both clocks, the
   word times a graphic lands on (read with word times on the reference and on the cut take), and
   the planned scene boundaries. It keeps a silent intro and outro at their own length and never
   runs backwards: a cue whose words a translation reordered is scheduled on its own. `apply` moves
   each layer and its keyframes through the map, cuts media at the map's breakpoints with each piece
   keeping its source window at the speed that fits it, keeps the take (`--keep`) on its own clock,
   its trim read in the take's time, with its matte on the same trims (`--pair`), and places the reference's own soundtrack (`--soundtrack`) piece by piece. Read
   its notes: a layer inside a pause the take cut is left one frame long. A layer it cannot move
   exactly (timing nested inside it, a looping clip, a curved path split by the map) stops `apply`
   with that layer's name and why. Tell the user that in one line, then either place that layer by
   hand at its mapped times and run `apply` on the rest, or stop there if they would rather.
5. **Re-frame each push-in.** A push-in framed on the original head misses the new one: measure the
   new actor's head top on the take, as the motion-tracking-from-video skill says, and set each
   push-in's framing from it.

The graphics are then built fragment by fragment over the retimed takes, as stages 4 to 6 say. Keep
the map in the project record: the checks of stages 6 and 7 compare each reference moment with the
scene at its mapped time, never at the same elapsed time. The comparisons take one clock, so run
them per piece of the map, with the times `retime_map.py samples` gives for it: the motion check at
that piece's offset (its scene start minus its reference start), and the appearance check at the
piece's reference times and again at their mapped times. A graphic a reordered cue moved is
checked at the scene time `samples` names for it.

## 1e. Swap the brand

When the brand is one of the things the user named as changing, or the ad is for a different
product than the reference's (the user's app, not the one the reference sells), the recreation
copies the reference's motion, never its brand. Before anything is built, gather the real brand,
and never draw it from memory:

- **the brand kit**, when the Brand Kit tools are offered: list the user's kits and read the
  brand's, for its logos, fonts and colours. Without them, the user's own files do the same;
- **the logo, the name and the icon**: the real logo as an image, the app's name spelled as its
  store listing spells it, and the app icon from that listing;
- **the real screens**: the app's UI from the brand's own promos or its store screenshots, never an
  invented one;
- **the store badges**: the official artwork, placed as images, for each store the app is listed
  in and only those. Never redraw a badge from shapes and text: its star, its glyphs and its
  alignment break.

Do this while stage 1 is open, so it adds no question of its own: what the kit lacks joins stage
1's one upload panel, and the brand is named in stage 1's closing scope with the rest ("the brand
becomes Picsart: its kit, logo and name"). Then list the reference's elements that belong to its
own product and must be replaced: its logo reveal, its UI, and any signature transition (a ring
that turns into its logo). Each gets the brand's own version, or a plain move in its place: a
signature transition is never kept with the new logo in it, since viewers still read it as the
source brand. The list also holds every spoken line that names the source brand, on camera or off,
the user's own ad included. Each is a changed line, replaced by the user's own recording of it or a
take they supply,
or made as stage 1d says (the presenter's voice, a voice line, or the take's own audio),
and stage 7 cuts the reference's soundtrack out over its span. Keep this list, with the time span
of each replaced logo reveal and transition, in the project record: the critic panel gets it with
the source stills (quality-review).

## 2. Read it and check the scope

`picsart_media_probe` on the reference for its size, frame rate and duration, and a sheet of
stills across it with `picsart_media_video_stills`. From the stills, decide whether it is within
what reference-fragment-matching can rebuild. Live action inside the layout (a person, a product
shot) is slot content, not a reason to stop: it comes from the user's footage, or takes the
stand-in stage 1 says.
A person with no footage may instead be generated in stage 1d.
When a part is truly out of reach, say what of it can and cannot be rebuilt, and stop unless the
user still wants the rest.
A live-action reference with no layout goes to edit-footage's remix job instead (stage 1d), unless
a person in it was declined with no footage of theirs: that reel stays a recreation, with a
stand-in in their slot.

The recreation keeps the reference's frame, because every size and position is read in its pixels.
When the user asked for another ratio, say so here: it is built in the reference's frame, and a
reframe of the export to their ratio is offered at the end.

## 3. The fragment plan

Split the reference and take the global census as the reference-fragment-matching skill says.
Take its slot census too (`references/slot-census.md` there): what each insert, seam, caption and
end card does.
Then show the user the plan in plain words:
the fragments in order, each with its window and what happens in it, and the elements that recur.
ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once whether it is right. A fragment the user merges, splits or drops changes the plan before
any measuring starts.

**The plan is the project record.** Where the host gives you files, keep it as `recreation.md` in
the working folder, with the beat tables, the boundary records and every check; otherwise keep it
in the conversation. Update it whole as each fragment lands.

## 4. Measure each fragment

The census and the measured beat table for each fragment, as reference-fragment-matching says, each
kind of change on its own route there, with the tracking done as motion-tracking-from-video says.
Start every job a fragment needs before following any.

## 5. Build each fragment

Build it as reference-fragment-matching and scene-building-basics say, from the beat table only. A beat with no
measured row is not built: measure it first.

## 6. Check each fragment

Check it against the reference as reference-fragment-matching says, and check the scene as
quality-review says. The fix rounds are picsart-video-rules's.
A fragment that still misses after them goes on, and its gap goes into the plan in plain words
("the card docks 0.2 s late"), unless the gap moves a locked cut, shot length or line timing: then
it is a lock change, settled as the lock list says before the join.
A scene retimed to generated takes (stage 1d) is compared through its timing map: each reference
moment against the scene at its mapped time, here and in stage 7's whole-clip check.

## 7. Join the fragments and lay the sound

Join them and check the whole clip as reference-fragment-matching says (`references/seams.md` there).
Then lay the sound decided in stage 1. The reference's soundtrack goes on an audio layer, as
scene-building-basics says, starting where the chosen part of the reference starts, so its cuts land
where the reference's did, and check the cuts against its beats as the `reference-fragment-matching`
skill says (`references/seams.md` there).
Where a take speaks a line in place of the reference's, a take the user supplied included, the take's
own audio plays it, and the reference's soundtrack is cut out over that line's span; a replacement
off-camera line (a voice line, or a take's audio alone) is laid and cut the same way, so a replaced
name is never heard under the new one and no voice doubles. The music under that span goes with it:
say so in the review.
A take generated in stage 1d is laid the same way, and a bed can fill the cut as the
`background-music` skill says (a SPEND).
Music for a video with no speech is fitted to the cuts and laid as the `music-scoring` skill says; a
bed under speech as the `background-music` skill says, its dip matched to the reference's.
When the user chose generated sound with its sound effects remade in stage 1, lay them too: each
sound that reference-fragment-matching's *Take the census* lists (a whoosh, a click, an impact), and
each one heard in the kept parts' audio that the census missed (a click over a still hold), goes on
an audio layer of its own, made as the `music-scoring` skill's `references/sfx-accents.md` says.
Its scene time is the scene start of the kept fragment that holds it plus its time into that
fragment, so each fragment dropped before it takes its length off (with no fragment dropped, that is its reference time less the chosen part's start), or,
in a scene retimed to its takes (stage 1d), the time `retime_map.py samples` gives it
on the saved timing map; an effect tied to a graphic the map schedules on its own (a `direct` cue)
goes with that cue's scene time. One in a dropped fragment or outside the chosen part is left out
and not counted.
SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) for every effect at once, now that they are counted, before generating any.
The user's own music goes on an audio layer too, as scene-building-basics says.

**Then compare the whole clip with the reference** before anyone sees it, second by second, as
reference-fragment-matching says (`references/whole-clip-diff.md` there), and fix its gap list.
The per-fragment checks passing is not enough: they never see a wrong action or a missing reveal.

## 8. The user reviews

REVIEW the whole scene, as picsart-video-rules says, only after the whole-clip comparison of stage 7
has run, or found its frames could not be seen. A draft that opens cold (the record holds a `viewerTrack`) opens with its length
alone, with no change, note or status before the user's reply; its after-watch questions are the cold watch's, never asked. Once the user has replied, or with the REVIEW when it does not open cold, in one
or two sentences: what matches, and any gap still open on its gap list, in plain words, never a score.
When the frames could not be seen, that comes first, as the comparison says. End the turn with that line, the length and
one line saying the editor opens when they reply, and open it when the user replies, never before; where the app offers a tool that sends the user a message in
full (`SendUserMessage`), send them with it and open the editor in the same turn; in a draft that opens cold too: there, one line naming the unchecked seconds comes before its length,
with nothing about what is in them. Give each note in the project
record's `notes` not fixed before this version one line with why, as picsart-video-rules' rule 11 says.
Each change the user asks for goes into `notes`, goes back to the fragment it lives in, and through
its check again.

## 9. Deliver

DELIVER as picsart-video-rules says.
When the user asked for another ratio, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) after it whether to reframe the export to it with
`picsart_media_reframe_video`.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `ai-presenter`: `library/ai-presenter/GUIDE.md`
- `asset-audit`: `library/asset-audit/GUIDE.md`
- `background-music`: `library/background-music/GUIDE.md`
- `film-cast-design`: `library/film-cast-design/GUIDE.md`
- `film-shot-generation`: `library/film-shot-generation/GUIDE.md`
- `motion-review`: `library/motion-review/GUIDE.md`
- `motion-tracking-from-video`: `library/motion-tracking-from-video/GUIDE.md`
- `music-scoring`: `library/music-scoring/GUIDE.md`
- `quality-review`: `library/quality-review/GUIDE.md`
- `reference-fragment-matching`: `library/reference-fragment-matching/GUIDE.md`
- `scene-building-basics`: `library/scene-building-basics/GUIDE.md`
- `screen-recording-layouts`: `library/screen-recording-layouts/GUIDE.md`
- `speech-aware-cutting`: `library/speech-aware-cutting/GUIDE.md`
- `voice-over-generation`: `library/voice-over-generation/GUIDE.md`
