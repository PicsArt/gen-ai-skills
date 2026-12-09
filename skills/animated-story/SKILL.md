---
name: animated-story
description: Make an animated story you can edit afterwards - 2D or 3D animation, not generated video - such as a cartoon, a kids' story or a mascot clip. One clip in one place, or an episode with several shots or characters who talk, lip-synced, with the shots joined into one video. Not for live-action or generated films (movie-producer, make-short-drama), nor for motion on a design (animate-design).
metadata:
  uses: character-rigging, scene-building-basics, voice-over-generation, lip-sync-lines, visual-style, visual-styles, background-music, motion-review
  optional: visual-style, visual-styles, voice-over-generation, background-music
  title: Make a cartoon
  short-description: Cast a character and make a short animated scene
  argument-hint: '[who is in it and what happens]'
  starter-prompt: Make me an animated story with a character.
argument-hint: '[who is in it and what happens]'
---

# Make a cartoon

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), give `useCase: "animated-story"`: the answer leads with what this job reads and names the rest in one line.
**Read the capabilities once, in slices, when building begins.** Call `picsart_scene_capabilities` with `useCase: "animated-story"` and no `sections`
first: that returns the index, small, with each section's name and size. Then ask only for the sections the step needs
(`sections: ["motionPresetList"]` for presets, `["template:<uri>"]` for one template, `["look:<id>"]` for one look), once
each, and keep what they return in your notes instead of calling again. Never ask for the whole document or the whole scene
schema, never pipe a result through a shell filter to find a field, and read the schema of a layer or asset type once, when
the first layer of that type is built. A section that is large is read by its name, not around it.

Read picsart-video-rules first. The film's style is fixed first (stage 1), then the plan and one of two modes are chosen together (stage 1b):
- **Clip**: one shot in one place, of any length, with any number of characters, 9:16 or 16:9, with the words the style carries (a narrator's
  voice-over or captions by default). The characters do not speak on screen.
- **Episode**: any number of shots, of any length, with any characters, in one or more places, 9:16 or 16:9 (one ratio for the whole episode). It is several shots or places, or characters who talk in a style whose `words` has `lip-sync` (the default for an episode), and the
  characters may speak.

The mode follows the shape of the request, never its size: a length or a number of characters does not make a clip an episode. Words on cards or captions do not make one either: a style whose `words` puts them there (`captions`, `intertitles`, `sound-words`) is made without a lip-synced voice, and an episode in it carries those words.

Nothing here turns, hugs, claps or hands a prop to another character: reword such a beat or say
"not yet". For a side-view character that sits down and stands up in place, use `motionPreset:sit`. Its numeric `seat` is the pelvis height as a fraction of standing hip height (0.5 to 1). For a named seat on painted furniture, use `sit_on` as in stage 3. A clip with a second place or a second shot is an episode. A set picture's front pieces are cut as objects with `picsart_scene_cut_parts` `bands` and the character is stood on the place's floor with `on_floor` (character-rigging, cut-from-one-picture): a bench or a table's near edge is cut as an object, the character is not staged clear of it. A pose the skin cannot bend into (a seated skirt, a fist) is reworded on a part-sheet or ready-made rig. A clip has no length or cast limit, and an edit the user asks for is done as asked, such as slowing the ending.
Everything below is for both modes; **Episode** notes mark what only an episode adds.

Stage 1 gives the picker call directly. For later stages, load the available skills in its row that apply to this job, also when the work resumes there.

character-rigging is read by section, not whole: `references/cartoon-film.md` for the plan and each stage it names below, `references/character-rules.md` for Cast and Review, `references/rig-build.md` for Cast, `rig-place.md` and `rig-controls.md` for Place and Prop, `rig-act.md` for Build the scene (its router table names them).

| Stage | Gate | Skills |
|---|---|---|
| 1. Style | ASK | visual-style, visual-styles |
| 1b. The plan | ASK | character-rigging |
| 2. Cast | ASK, SPEND, REVIEW | character-rigging, scene-building-basics |
| 3. Place | SPEND | character-rigging, scene-building-basics |
| 4. Prop | SPEND | character-rigging |
| 5. Build the scene (an episode: each shot) | ASK, SPEND | character-rigging, scene-building-basics, voice-over-generation, lip-sync-lines, background-music |
| 5b. Join (episode only) | SPEND | character-rigging, scene-building-basics, background-music |
| 6. Review | REVIEW | character-rigging, motion-review |
| 7. Export | DELIVER | scene-building-basics |

## 1. Style

No plan is written or approved before the film's look is fixed, from whatever the user starts with, as picsart-video-rules' "A choice made by eye" says:
- **A style named in the request** (by its label or id, or a look the index names) is taken as asked, with no picker.
- **Unattended pace:** use the best fit from `references/film-styles.md` of visual-styles when there is a story, or Classic cartoon before the story. Record the assumed style in `openDecisions` with its free preview. Follow picsart-video-rules’ unattended pace and stop before a step that locks the choice or spends on it. For interactive choices:
- **A style asked for first, with no story yet:** immediately open `picsart_scene_picker` with `source: { catalog: "film-styles" }` and `selection: "one"`. Skip intake and all style reads until the user picks.
  The board opens with its usual recommendations, Classic cartoon first and the default on a skip. Keep the pick when the story arrives.
- **The story is known:** read only the film ids, labels and notes with `picsart_scene_recipe`, `name: "visual-styles"` and `reference: "references/film-styles.md"`. Rank 4 to 6 fits by mood, audience and setting.
  Open `picsart_scene_picker` with `source: { catalog: "film-styles", order, recommended }` and `selection: "one"`. Give the ranked ids in `recommended` and `order`. The best match is the first id in `recommended` and the default when the user skips.

In both cases the picker fills every film card, including the ones you did not rank, with its label, notes, preview and category. Once the picker opens, end the turn. Read its `scene_picker_feedback` on the next turn. If `selected` is empty, follow the comment and offer revised choices if needed. Apply the default only on an explicit skip.
If this host cannot draw the picker, read visual-styles' `references/style-index.md` for the film labels and previews and offer the choice in the host’s text format. If the installed server lacks the compact reference or the catalogue input, use visual-styles' `references/style-index.md` for the missing data. On a picker that takes only `scenes`, send every film row
with its label, notes, preview URL and animated-story chip in index chip order, Other styles last. Mark 4 to 6 recommendations
and keep `selection: "one"`.

After the selection (or a named, skipped or unattended choice), match the chosen label to its row in visual-styles' `references/style-index.md`.
Read only that style's detailed recipe, `references/<id>.md` of visual-styles. Use the chosen row for `words`, `rows`, `cast` and `score`; an empty cell, or an index that has not got
these columns yet, takes the defaults: `words` `voice-over, captions` for a clip (a narrator's voice offered, with the captions) and `lip-sync` for an episode, `rows` shots,
`cast` rig, `score` last. A default never overrides the chosen style's own recipe
(visual-styles' `references/<id>.md`): where it says how its words are carried (cards, captions, no voice), that its characters are drawn
as shapes, or that its music is planned first, the recipe is followed, so a silent style gets no voice or lip-sync. They decide the rest of the flow: `words` how the plan's words reach the viewer (a comma-separated set
of `voice-over`, `lip-sync`, `captions` (which covers speech balloons), `intertitles`, `sound-words`; `none` means no words), `rows` what a row of the plan
is (`shots`, `panels` or `drawing`), `cast` whether stage 2 builds a rig (`rig`), the characters are drawn as shapes
(`shapes`, no rig build; `lip-sync` needs `rig`) every character is cut from pictures (`pictures`), or every key pose is its own whole picture held and cut to the next (`poses`, no rig and no part cuts), and `score` whether the music (score) is planned before the shots (`first`)
or laid after the picture (`last`).

**Build the chosen style's default finish into the first preview.** Follow its recipe for the picture
and motion, including any specified frame rate, title card or iris. Apply a finish marked optional
only when the user requests it. If the tools cannot apply a required or requested finish, say so in the delivery.

**Every scene animation shown to the user opens in `picsart_scene_editor`** (picsart-video-rules, "Every scene animation is reviewed in the editor"): a character test render, each revision and the film's rounds, not only stage 6. A preview video or contact sheet does not
replace it. After the pins are fixed, reopen the editor on the new version and say which pins you addressed.

**An episode is reviewed by round, on the whole film: one card on the joiner per round, never one per shot.** Round 1 is not an editor card: before any spend, show the episode as a plain-text table, one row per shot with its name, its length (its words ÷ 2.3 + 0.4 s) and its lines, and ask OK or what to edit, in plain text, never `picsart_scene_editor`; round 2 has every shot built, silent, with the captions timed; round 3 is the same film with the voice. Open each round with `tools: ["comments", "trim", "delete", "add_shot"]` (picsart-video-rules, "Open the editor"). The user pins or comments anywhere; map each pin's time to the shot that holds it and fix those shots. After each card end the turn and open nothing else (picsart-video-rules, "An open card waits for its answer"): Accept, or saying it is ready, approves the round, and Submit brings the pins. A single shot over about 15 s that is the riskiest may get its own early card.

Follow the chosen style's own reference in visual-styles (`references/<id>.md`), and read the film's flow with `picsart_scene_recipe`, `name: "visual-styles"` and `reference: "references/film-flow.md"`, for the rest: the plain-text shot table
first, every landing re-saves the joiner and posts the fresh link, and the final export refuses while a name card
remains (a name card is only a placeholder for a shot not built yet, never opened for review). Record the style in the film plan and never ask for it again, also when the work resumes.

## 1b. The plan

Choose the mode: a clip is one shot in one place; an episode is several shots or places, or characters who talk with a lip-synced voice. Turn the request into one short paragraph and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the user to approve or edit it in one turn (this check before anything is paid for guards the credits, so it is the one exception to picsart-video-rules' rules 7 and 8 on yes-or-tweak questions), with the style and how its words are carried (from `words`) shown beside it: who (any number of characters), where (a clip: one place), what happens, as a guide in 3 to 5 beats and never a limit, the words the style's `words` carries (narration lines, captions, intertitles or sound words, and no voice line where `words` has none), the palette (the style's own, or the brand's colours keeping the style's one hero colour), the length, and the facts the film must state. This ask is the story only: it suggests no voice and no music, because the film goes part by part and the sound is its own step once the picture is accepted (**The sound**, stage 5). A beat is
one of: walk in or out, idle, wave, reach, pick up, hold or carry a prop, put it down, jump, jog.
Think and hand-over join the list when `picsart_scene_capabilities` shows them. Read the allowed actions
from `picsart_scene_capabilities`, not from memory: a beat it does not list is reworded or refused.

**Plan before building** (character-rigging `references/cartoon-film.md` §1): every story question that changes a
drawing (who waves to whom, which way they walk) is settled in the same turn. Each beat also carries every
character's mood and reaction, worked out from the plot (cartoon-film §4 "Acting from the plot"), not left for the user to spell out.
The plan also names every picture it needs with its credit cost; its lines are words here, and a voice's cost is quoted only in the sound step. Quote each picture for the plan with `picsart_preflight` on its model, size and count and a one-line prompt, and call that quote provisional; the stage that draws a picture writes its full prompt and quotes it again with its real inputs (such as `imageUrls`) before the spend. A character's part sheet is quoted on model `gpt-image-2.6-sunburst`, aspect ratio 3:2, `extra` `{"outputFormat": "svg", "complexity": "medium"}`, count 1; it is drawn at Cast, and only then is character-rigging's `part-sheet-prompt.md` read for its full prompt. Build a face, a pose or a small prop in
the scene first; a generation is proposed only after that attempt visibly fails.

**Episode: the shot list.** Instead of the paragraph's beats, write one row per shot, approved in the
same ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says): place, who is in it, its beats, its lines (speaker and text), its size (wide, medium or close,
as Staging says), its camera move or hold, and the transition into it (a cut by default, `crossfade` when time
passes, `iris` or a `shape_reveal` wipe for a new chapter: cartoon-film §4 "Camera and cuts"). Cast and places are fixed for
the whole episode; its length is the sum of the shots. One world holds for every shot (cartoon-film §2): the same light,
grade and fades, each character's height from one reference figure, and each voice's first-line settings. The user reads the shot list before the question, as picsart-video-rules's `references/HOST.md` says; where it has the shot list shown on its own first, the user's reply approves or edits it, and the ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) after it carries only what is still open. A long film is built shot by shot and reviewed by round (stage 1). Where the style's `rows` is `panels` or `drawing`, a row is that unit and not a shot.

## 2. Cast

**Every character is saved once and placed by reference.** Whatever its cast kind, a character is built or drawn once,
saved with `picsart_scene_library_save` (`kind: "character"`, tagged `style:<style id>`), and then placed in every shot by
its `library:` uri (Pick, below), never inlined, so it is the same drawing in every shot. The save steps in the rig paths
below are that rule for a rig; a drawn character follows it too.

A style whose `cast` is `shapes` builds no rig: its characters are drawn as that style's recipe says, and this stage places and checks them, never rigging them. A style whose `cast` is `pictures` opens the cast board first, and a ready-made pick (`choice: "ready"`) or a saved one with a `libraryId` (`choice: "saved"`) goes straight to Pick, with no picture asked for or drawn; every other character is cast **From one picture** (below): the pose list per beat comes first, then each base picture, its sheets and plot poses as character-rigging's `references/picture-sheets.md` lays out; it never offers a part sheet. A style whose `cast` is `poses` builds no rig and cuts no parts: draw each character's base, save it, then per shot generate only the key poses that shot's beat needs, each an edit of the base, as the style's "Shots" section says. Only a `rig` cast is built, as below.

**A shapes character.** Before drawing it, fetch the recipe's character section: `picsart_scene_recipe` with
`name: "visual-styles"` and the style's reference (`references/<id>.md`), and read its proportions, shape vocabulary,
face and controls. Draw the character to them, save it as above, and before any shot build a look review: open it in
`picsart_scene_editor` posed as the recipe shows, as the rig path's test render is, and end the turn: Accept
approves the look, and Submit says what to change. No shot is built before they approve it.

**Only when the plan has a character** (a story of scenery or objects has no cast step, board or lookup). One character at a time. **Episode:** each character is cast once and reused in every shot, placed by its
`library:` uri as below and never inlined, so it is the same drawing in every shot. The pick is the cast board, `picsart_asset_choose_characters`, with `flow: "cartoon"` and the chosen style's id as `style`, so it offers only the saved characters drawn in this style: one card per character, never one per view, and never
`picsart_scene_picker`. The board lists the user's saved characters itself, on every card's Your characters tab (shown only when they have one), each with its
picture and its style tag, only their saved cartoon characters, never a film's pictured people, so look nothing up first: a lookup draws nothing
(picsart-video-rules, "A lookup draws nothing"). **If the board shows no saved character, never say "pick from your characters"**: the ready-made
cast and the new-character options are what it offers, as for a new user. With saved ones on it, those stay offered too.
The answer's `choice: "saved"` names the card: with a `libraryId` it is ready to use (`library:<libraryId>`). `choice: "ready"` is one of Picsart's rigged cartoon characters from the board's Ready-made tab, which on this board offers only these, in the chosen style, never a film's looks: it is ready to use, each view by its own `uri` in `ready.views`, and nothing is built, saved or spent. A film character's
portrait or turnaround is not on this board; when the user brings one, it has no `library:` id, so it is "make a cartoon of your saved character": the build step below
runs with that picture as the reference, then the in-action review, then a save to the scene library, and never straight to Pick.
**A saved character carries the style it was drawn in, as the tag `style:<style id>`** (the id of the chosen style's row in
the style index), which the board shows on the card. Never pick a character for the user, and never leave a saved one out. If the user asks for a saved
character from another style, open the board again without `style`, say once that it will not match the film's style and offer to draw it
again in this style; then do what they choose. The board asks which:
a saved or ready-made one,
a new one described in their words,
or one built from a part sheet they drew.
Or one cut from a single finished picture of the character, or a Spine rig they bring.

A character built here must satisfy character-rigging's `references/character-rules.md`: plan its poses and its cover map
(§4 and §5) before its sheet is drawn, so every covered part is drawn whole on the sheet.

**Pick.** A saved character is a scene in the library, placed by reference so a second scene with the same
character is identical: `picsart_scene_apply_template` with `uri: "library:<libraryId>"` (no `mode`) returns a
`scene_ref` snippet, and `picsart_scene_patch` adds it as a layer: an `add` op with `kind: "layer"` and
`value` `{ id, start, duration, content: <the snippet> }`. A character saved in several views (front, three-quarter, side) is one item: `library:<libraryId>` places its front, and each shot takes the view it needs by the `uri` that `picsart_scene_library_list` gives in the item's `views` (`library:<libraryId>#side` for a walk). The reply may also carry a `transform` (`scale: [-1, 1]` for a character stored facing the other way): put it on that outer layer, or the character faces the wrong way and shots staged face to face break. Do not inline a saved character. A ready-made one
is the exception, placed inline: `picsart_scene_apply_template` with the `uri` of the view the shot needs from the answer's `ready.views` (the front unless the shot walks or is in profile), `mode: "inline"`, the shot as `scene` and `at` for where it enters. It goes in as one layer carrying the character's own body and plays to the shot's end, so give the shot its composition `duration` first: a shot with none is refused.
Actions are applied later, to the placed character, with `picsart_scene_apply_preset`.

**A new character's look.** Once you know which characters are drawn new (Describe or From one picture), settle their look before the first
quote; a look the user's words give (build, hair, clothes) is used as given. For the rest, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once for the whole cast, in ONE text question,
never a picker or board: 2 or 3 looks that fit the story and style, one line each with build, hair and outfit colours (a cast's line names every new
character), then an open line for the user's own. Each gets its own main outfit colour, never blue by default, named per garment in `{outfit}`.

**Describe.** Follow character-rigging's `references/rig-build.md` and its part-sheet prompt:
1. Quote ONE turnaround sheet with `picsart_preflight`, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). Draw it with ONE
   `picsart_generate` call, `count: 1`, `technical: true` (the card reports the sheet without showing it), with the part-sheet prompt and the look settled above, and the
   child's or user's reference image when they sent one. That sheet is the character: build it, save it,
   and reuse it in every scene. Never draw a second near-duplicate sheet of the same prompt to pick from.
   Offer a choice only when the user asks for one: each candidate then has its own prompt, differing in
   style or silhouette (one `picsart_generate` call per candidate), never `count: 2` on one prompt.
   A sheet takes four minutes or more, so say so in the same turn the receipt comes back: "Drawing the
   sheet, about four minutes; I'll check in." Then follow the receipt with `picsart_job_status`, the
   longest `waitSeconds`, and tell the user in a sentence each time something changes (done, a failure
   and what you do next). Never wait silently. A failed sheet is retried once.
2. Run `picsart_scene_build_model`, `character: { svgUrl }` with `check: true` first, using the generation result’s URL.
   Picsart fetches the sheet, so never paste the SVG into the call. This call supplies the part-sheet prompt’s internal picture check once for the whole sheet. Fix failures on the drawing and recheck the edit.
3. Build `"front"`, `"threeQuarter"` and `"side"` with one build call per `view` on the checked sheet. Open the in-action
   review below. The user accepts it or retries once. Quote a new sheet on its own.
4. After two failed builds, stop. Tell the user, in a sentence, what failed and why, and offer the
   ready-made characters as their choice. Never fall back to one silently, and never build a third
   time.
5. Save each built view with `picsart_scene_library_save`, using the same `name`, `kind: "character"`,
   that view's `sceneUrl` and its `view` value; reuse the returned library item and its listed view URIs. Include the sheet in `referenceImages`, the description in `prompt`, a portrait in `previewUrl`. Add the tag `style:<id>` to `tags` (`<id>` the chosen style's id from the style index), so the library records the style it was drawn in.
   It is reused from the library, never generated again.

**From one picture.** Follow character-rigging's `references/cut-from-one-picture.md`, and read its "The first call" before the first `picsart_scene_cut_parts` call (a set piece cut from the set picture too):
1. The picture is the user's own, received with `picsart_drive_upload_ask` (`accept: 'image'`), or one drawn to that
   reference's Input spec in the film's chosen style (its recipe says how its characters look) and the look settled above: quote it with
   `picsart_preflight`, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), and draw it with `picsart_generate`, with the style picture last in `imageUrls` (visual-styles' `references/film-flow.md`, "The style picture"). The user's own picture is cut as it came.
   The cut parts are pictures, so the character's look comes from the picture: the style's treatments of a whole
   layer (stepping on twos, a shadow, a look) apply to it, and the ones that redraw a path (an outline stroke,
   `line_boil`, a line drawn on) do not.
   The cut tool cuts along a continuous dark outline, or a light rim with `labels.regions.edge: "light"`. In a
   style whose `cast` is `pictures`, a picture with any other edge is cut by hand (character-rigging's
   `references/cut-any-edge.md`), and a hand cut that does not hold falls back to the photo cut as step 3 says; in any other style, try the photo cut (step 3), else say it cannot be cut and offer the other cast options.
2. Call `picsart_scene_cut_parts` with `seedMap: "base"` first and read the seeds off its numbered picture,
   then cut. Cut a side or three-quarter view: a front view's sleeves and elbows do not hold yet, so a
   front-facing character is cast from a part sheet or a ready-made one. A side-view character that walks is
   cut from aligned sheets with `rig: "humanoid-side"`; a pose the skin cannot bend into (a seated skirt, a
   fist) is drawn and passed in `poses`. Fix a named refusal by the input it names. A cut from the picture
   alone must give `check` 0 and 0. A cut from sheets differs from the picture wherever a sheet redraws a
   part, so look at `check.overlay` instead: the marked pixels must lie only on parts a sheet redrew.
3. Look at the reference's Gate poses on one `picsart_scene_contact_sheet`, then place the `sceneUrl` in the
   review scene and run the in-action review below on the view that was cut (one view, labelled): every part present and
   attached, no hole at a joint, feet on the floor. The user accepts it or retries once. A cut that still fails after its fix falls back once
   to the reference's photo cut when it allows (SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) its edits, then review it here); else stop and say what failed, as for a sheet.
4. Save the accepted character with `picsart_scene_library_save`: `kind: "character"`, `scene` its
   `sceneUrl`, the picture in `referenceImages` (after a photo cut, every edit, key and marker too). Add the tag `style:<id>` to `tags` (`<id>` the chosen style's id from the style index), so the library records the style it was drawn in. It is reused from the library, never cut again.

**The in-action review.** Once the rig is built, the user reviews the character in action in ONE `picsart_scene_editor` opening, never
in a still picture first and then an actions test. The scene holds the views the build has, front, three-quarter and side, one after
another or side by side, whichever reads at 1x on a phone; each view is labelled with its name (a text layer: "Front",
"Three-quarter", "Side") and plays the same short action set, a walk, a wave and a talk beat
(`picsart_scene_apply_preset`: `motionPreset:walk_cycle`, then the `wave` and `talk_beat` gestures), every view's presets in ONE call with `presets` (each entry its own `layerId`, `preset` and `params`): a scene of hosted rigs is read once per call, so one call per preset costs about half a minute each. The front view has no walk:
it plays idle, the wave and the talk beat, and the answer says so in one line; never fake a front walk, a mirrored front or a squashed
one, and say which view is missing when one is. The review is for comments only: open it with `tools: []`, which leaves the user pins on the picture and
marked stretches and no editing (picsart-video-rules, "Open the editor"), and tell the user in one line that this view is for comments. Route an appearance defect to the sheet, a joint or assembly defect to the build, and a preset
that misposes an otherwise correct rig to that beat's rig controls; replace the failed preset with those controls, report the substitution, and save after acceptance.

For a biped built from an SVG sheet, look at the raised arm in this scene’s wave. The shoulder should pivot at the torso edge and the arm stay joined.
After a sheet or rig fix, rebuild the affected views and check their affected actions here. After a beat-control edit, replay that beat.

**A dog or cat.** Build it with `picsart_scene_build_model` `character: {animal: {species: "cat"}}` (`dog` or `cat`; the shape dials and `look` are optional):
a four-legged rig, side view only, actions `idle` and `walk`, no sheet and no spend. It covers only a dog and a cat. Any other four-legged animal (a horse, a fox, a cow) goes the custom part-sheet path: a side-view SVG sheet of named parts built with `character.family: "quadruped"`, as character-rigging's rig-build reference lays out; a biped sheet comes out upright. There is no quadruped template.

**A Spine rig.** The user brings the export of a rig made in Spine: the skeleton `.json` (a binary `.skel` is refused: ask for the JSON export), its `.atlas` and the PNG pages, or one `.zip` of them. Receive the files with `picsart_drive_upload_ask` (one `.zip` is simplest), then call `picsart_scene_import_spine` with `archiveUrl`, or with `skeletonUrl`, `atlasUrl` and `pages` (each page file name as the atlas lists it, to its URL). It spends nothing and returns `sceneUrl` (the editable rig, its animations as actions), `playbackUrl` (the rig playing its default action) and a `report`. Tell the user in plain words which animations the report left out and what it approximated. Open `playbackUrl` in `picsart_scene_editor` and REVIEW it by eye: every part present, attached and in the right front-to-back order, then play the animation they named. A refusal names the thing to fix (an unsupported attachment or constraint, a page that does not match its atlas): relay it and ask for a fixed export, never retry unchanged. A Spine rig plays its own animations, not the standard walk and gestures: animate it with the action names the import lists. Save the accepted rig with `picsart_scene_library_save` (`kind: "character"`, tag `style:<id>`) so it is placed by its `library:` uri; if the save refuses a rig with no shape layer or standard control, place it by its `sceneUrl`.

**Their own sheet.** The user sends one SVG drawn to character-rigging's part-sheet layout, received with
`picsart_drive_upload_ask` (`accept: 'image'`). Follow character-rigging’s part-sheet picture check once on the whole biped sheet with
`picsart_scene_build_model`, `character: {svg, check: true}`. The user fixes a failed drawing and you recheck the edit.
Build each checked view with `character: {svg, view}`, then run the in-action review above: the parts stay attached, the far hand
stays visible and the feet meet the floor. Save the accepted character with `picsart_scene_library_save`,
`kind: "character"`, so it is reused from the library. Add the tag `style:<id>` to `tags` (`<id>` the chosen style's id from the style index), so the library records the style it was drawn in.

## 3. Place

The background follows the chosen style's recipe. For any anime style that is the SVG band layout (a 2D place, below) and then one paint-over that keeps it, as painted-anime.md lays out, never a free text-to-image plate. Otherwise it is one of:
- a generated background plate, for a style whose recipe does not say otherwise, in the cartoon's ratio, one image: quote it with `picsart_preflight`, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says),
  generate it with `picsart_generate`, with the style picture last in `imageUrls`, and declare it as an asset;
- a plain or gradient background from the capabilities;
- the user's own picture in the cartoon's ratio, received with `picsart_drive_upload_ask` (`accept: 'image'`) and declared as an asset;
- a 2D place drawn as one SVG of depth bands, built with `picsart_scene_build_place`, saved with `picsart_scene_library_save`, and started from for each shot.

A set is one picture, never generated in layers (cartoon-film §3). Set the floor line where the characters stand, and say where it is. Its nature moves a little the whole time (cartoon-film §3, "The set lives"). **Every place is saved once:** any place but a plain or gradient one is saved with `picsart_scene_library_save` (`kind: "location"`, the scene document or the `sceneUrl` from `picsart_scene_build_place` in `scene`, the picture URL in the `referenceImages` list, tagged `style:<style id>`) once the user accepts it, and each shot starts from it with `picsart_scene_apply_template` (`uri: "library:<id>"`, mode `bootstrap`).
For a sitter, give `picsart_scene_cut_parts` a floor and `bands.seats`. Mark the underside of the pelvis with `at` and the soles with `feet`, both in picture pixels. Check the seated figure and the standing outline on the cut's check picture. Give the cut's returned `bands.seats` list directly to `picsart_scene_build_place` in `picture.seats`. Set `standing: false` if the chair has no room to stand.
Place the rig with `motionPreset:on_floor`. Give the character's `size` (for example, 0.6 for a child). For a sliding sit, set `at` to the seat's pelvis x on the feet row. For planted feet, use the seat's `feet` point. Apply `motionPreset:acting` with `travel: "in_place"` to the rig. Then apply `motionPreset:sit_on` with the seat id in `params.seat`. `sit_on` keeps the size set by `on_floor`. For a planted sit, follow character-rigging's rig-act reference for the initial placement. Run `picsart_scene_lint_layout` with a relationship like `{"kind":"on_floor","members":[{"id":"kid"}],"seat":"bench","size":0.6}`. Use this shot's rig layer id, seat id and character size.

## 4. Prop

Only when a beat needs one, and one prop per character, one of:
- a small generated image: quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), generate it with the style picture last in `imageUrls`, remove its background with
  `picsart_image_remove_bg`, and check its alpha edges;
- a shape;
- the user's own picture with a transparent background (PNG or SVG), received with
  `picsart_drive_upload_ask` (`accept: 'image'`); check its alpha edges.

Check its size against the characters before placing it (cartoon-film §3). It is held by the hand socket, by the mouth for the dog,
or worn on the head (`heldBy: "head"`) by a character built from a part sheet: read how from character-rigging's held props. A prop that is not held by a socket is not a prop.

## 5. Build the scene

Presets first, through `picsart_scene_apply_preset` and `picsart_scene_patch`: the walk, wave,
reach, hold and carry, jump, jog, idle, with the camera fixed for each shot and one view per beat. Several presets on one scene go in one `picsart_scene_apply_preset` call with `presets`, applied in order (read the result's `results` for each one's `phases` and notes). What no preset gives follows **Motion, in this order**.
Place each character's scene with `fit: none` on the floor line.
A prop that falls, is dropped, lands or plops uses `picsart_scene_apply_preset` `toss`. A held prop takes `holder` and `holderSocket`; a whole character takes `bounces: 0` and `footY`, the px from its position down to its feet. Never stack `squash` on a layer `toss` drives. The narration is one of (only the words the style's `words` names are made: with no `voice-over` or `lip-sync` in it, no voice is generated or spent):
- a generated voice: write the narration lines now, but make the voice only after the user accepts the first render and says yes to it in the sound step (**The sound**, below): then quote it with `picsart_preflight`, SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), and generate it as voice-over-generation says;
- the user's own recording, received with `picsart_drive_upload_ask` (`accept: 'audio'`) and transcribed with `picsart_media_transcribe` for its timing (give `text` when you have the script);
- the lines as captions, with no voice.

A child character's lines take a child's voice, cast as voice-over-generation says; say which voice was picked.
**Order: the picture first, the voice after.** Time the shots silent, from estimated line lengths: each line takes its
words ÷ 2.3 + 0.4 s. Show the lines in the plain-text shot table, and as captions in the first render, so the user judges the motion and the words together.
Generate the voice and apply the lip-sync only after the user accepts that first render. When the real line lengths
arrive, a slot that can grow grows to fit and you say so; a line is never cut to fit such a slot. When the picture's length is fixed (a generated take, or a length the user set), the line is shortened and made again instead.
A recorded voice the user already sent is real from the start: use its lengths at once.

**The sound, its own step.** Sound is never suggested before the story is approved and the picture is built. When the user accepts the first render (an episode: round 2), ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it, found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) in plain text, with a yes or no for each: a narrator or character voices, only where the style's `words` carries a voice (`voice-over` or `lip-sync`; a style with none offers no voice), and a music bed under the cut. Each says what it costs, the user is free to say no to either, and no audio is made or paid for without that yes and the credit quote. A clip with narration lines always offers them read by a narrator's voice when its `words` has `voice-over`; captions alone are the user's choice, never yours. The narrator's voice is soft and calm, and a little different from every character's voice (another timbre or age), so narration never sounds like a character speaking. Offer the music bed when the story's mood carries one (a playful walk, a happy meeting, a gentle ending), chosen to fit that mood, and leave it out where silence or the voice alone serves the beat better; never add it by habit. A style whose `score` is `first` is the one exception for music: its bed is offered in its own ask right after the plan is approved and before any shot, since its beats are timed to it. A recording or music the user already sent needs no offer.

**Voice fit.** Once the lines exist (generated, recorded or captions with a spoken pace), probe each line's real
duration with `picsart_media_probe` (a line carried only as a caption has no audio: time it by its caption display duration, the longer of its on-screen time and a reading pace of about 3 words a second) and set the clip's length from them: first line at 0.3 s, each next line after
the previous one's end plus a pause of 0.3 to 0.6 s, the ending hold 1 s or less. When the lines total less than the
length the user approved, say so and either shorten the clip to the voice or add beats (and more words, only with the
user's yes) so that actions and lines spread over the whole length. Never leave more than 1 s of silence with nothing
happening at the end, and never cut a line off. Start each line within 0.3 seconds of the beat it describes. A style whose `score` is `first` plans its beat table before any shot, and the rest lay sound after the picture is locked. Background music is optional:
when the user wants some, choose it as background-music says and duck it under the voice;
music the user sends, received with `picsart_drive_upload_ask` (`accept: 'audio'`), goes on an audio layer under any voice. Set its volume from the [speech timings](references/music-under-speech.md).
**Rig abilities, one call each** (`picsart_scene_apply_preset`, `layerId` the rig layer):
- A jump moves the layer in stage px: `{"preset":"jump","layerId":"kid","params":{"start":1,"height":40,"landX":200,"landY":-60}}` (`landY` -60 onto a 60 px stool,
  +60 off it); the result's `phases` (`takeoff`, `top`, `landing`) are the seconds to key sounds to.
- A walk's `distance` and `stride` are rig px, not stage px: the layer moves `distance` x its scale x its fit, so give S / (scale x fit) for S stage px.
  `{"preset":"walk_cycle","layerId":"kid","params":{"distance":960,"from":"rest","start":1}}`. Before `start` the layer holds the
  walk's first pose; the default `from` `walking` is mid-stride, so a character who stands, then walks, takes `from` `rest`.
- A held prop sits under the whole near arm and under the head, so a jar hugged at the chest is behind the arm: `{"heldBy":"right","rightHandToHeld":1}` in the rig layer's `content.parameters`.
- The near arm draws in front of the head where it would meet it; a full overhead raise lifts the shoulder and stretches the arm so the paw clears the head:
  key `rightUpperArmRaise` 0 to 1. Nothing else to author.
- `picsart_scene_lint_layout` reads the result: `armUnderHead` (a near arm overlapping its head while painted below it), `armThroughHead` (a paw inside the head;
  `clearsAt` is the dial to stay under), `mouthCovered` (a mouth under its own arm, hand or prop). Fix the finding, never the lint.

Give every layer that starts after 0 `timeMode: "layer"`, so its keys count from its own start (cartoon-film §5).
Check the scene with `picsart_scene_validate` and the capabilities' own limits.

**Episode: shots.** Build each shot as its own scene, at its own length, staged as Staging says, with
`returnSceneUrl: true` so it has its own `sceneUrl`: one document per scene, joined only at the end (cartoon-film §6). Characters are placed by their `library:` uri, never inlined.

**Episode: dialogue.** Each character has one voice, and the user is told which voice each character got.
Once the user accepts the first render and says yes to the voices (The sound, above), cast each voice as voice-over-generation says, and generate each line in its speaker's voice.
Lip-sync each speaker's lines as lip-sync-lines says, after the voice exists. Each line's audio layer starts at its cue and lasts its own probed length (from the voice result or `picsart_media_probe`), never the film's length, so `picsart_scene_validate` shows no `media_window_exceeds_source`.

### Motion, in this order

Take a motion at the first step that gives it:
1. **A preset, by intent.** `picsart_scene_capabilities` with `sections: ["motionPresetList"]` lists every preset with its category, tags and parameter names (add `tag:<name>` to narrow it); the table below is the slapstick starting point.
2. **A live `expression`** on the property, for anything that repeats, decays, orbits or follows another layer: `"animations": {"rotation": {"expression": "return 12*math.exp(-6*time)*math.cos(18*time)"}}`. A vec2 property (position, scale) returns `Vec.v2(x, y)`, never `{x, y}`.
3. **A few eased keys through `picsart_scene_patch` `animate`**, for a one-off pose or path: `{"op":"animate","layer":"lid","property":"rotation","keys":[[0,0],[0.5,-25,"ease_out"],[0.9,0]]}`; an easing shapes the move from its key to the next, so the last key takes none.
4. **Never keys sampled from a formula.** Evenly spaced keys on one track are a formula: a sine typed as eleven keys is an `expression`, a bounce typed as thirty is a preset or an `expression`. A helper in your own script that turns a formula into keys is the same thing; a script may compute places, preset parameters and expression text, and nothing else.

The same keys twice are `copyAnimation`; the same layer several times (three stars, five jars) is `$each`, one definition over a list (`{ "$each": "stars", "as": "s", "body": { ... "$eval": "s.@index * 0.3" ... } }`) in a template resolved with `picsart_scene_apply_template` `mode: "bootstrap"`; the tools refuse a stray `$each` by name.

| The motion wanted | Use |
|---|---|
| a wobble that dies, an overshoot after a hit | `motionPreset:settle`; `motionPreset:spring` for an entrance that overshoots and bounces |
| a rattle, a shiver | `motionPreset:shake` |
| breath, a float, a sway | `motionPreset:breathe`, `float`, `sway`; `cycle` on a rig control |
| a blink, a twitch at random moments | `motionPreset:random_pulse` (it drives a parameter) |
| a landing, a squash on impact | `motionPreset:squash` |
| tail, ears, hair, a limb trailing the body | `motionPreset:follow_through` (a parameter or a layer) or `wiggle` |
| a prop that falls, is dropped, lands or plops; a thrown prop | `motionPreset:toss` (it squashes on contact itself) |
| circling stars, birds, a halo | `motionPreset:orbit_around`, once per star with its `index` |

**Land on a socket, not on arithmetic.** A prop that lands on, sits on or is held by a character targets one of its sockets (`{"layer": "kid", "socket": "head"}`; character-rigging's sockets and held props). `picsart_scene_query_layout` boxes check the result; they are never the target.

**A prop is drawn once, as SVG.** Import the whole drawing with `picsart_scene_import_svg_path` (`svg`, the markup, or `svgUrl`, its URL), save the scene with `picsart_scene_library_save` (`kind: "template"`), and place it by reference like a character. Never type a prop as shape items.

**Check a value before it is written.** A point on a rotated or parented layer (a lid on a tilted rack), a wobble, positions on an orbit, rig px against stage px, the times to key a sound: `picsart_scene_evaluate_expressions` gives what the expression returns at the times you list, without writing the scene (the recipe on computing values; find it in the `picsart_scene_recipe` index). Then write the same text as the live `expression`, never baked keys, and verify with `picsart_scene_query_layout` at the same times.

### Beats: motion and order

- **Every beat moves.** In every beat the character visibly moves (an action or an idle with life in it), and the camera
  or the background moves too where the beat calls for it. Nothing on screen holds still for longer than about 1.5 s
  unless the plan says that beat is a hold; the opening and the ending are beats too, so the first and the last seconds
  move like the rest. The wait before the voice-over's first line counts: a stretch where the character, the camera and
  the background all hold still is a still stretch even when it is only the lead-in, so give that wait an idle or a
  camera drift from t=0, never a held frame.
- **Story order.** A prop starts where the story puts it (a kite that is picked up lies on the ground until the hand
  takes it), and nothing the story introduces later (a kite in the air, its string, a second character) is visible
  before its beat: it enters on its beat, with `start` at that time, never at 0 and hidden by opacity.
- **A run across a place moves the place.** A walk, jog or run across a place moves the background in depth: at least
  three layers (far, middle, near) moving at different speeds, the near one fastest. A background that stays put under a
  moving character reads as a walk in place.

A fade of a prop or any layer is keyed in `animations.opacity`, never `transform.opacity` (one constant value):
`"animations": {"opacity": {"keyframes": [{"time": 4, "value": 1}, {"time": 4.5, "value": 0}]}}`; the same fade is the
`animate` pair `{"op":"animate","layer":"stick","property":"opacity","keys":[[4,1],[4.5,0]]}`. To add one key to a
track that exists, add to the `keyframes` array (`"path":"animations/opacity/keyframes"`), never to `…/keyframes/0`.

Check it with `picsart_scene_check_motion` per beat, as the self-check before the editor review says.
A foot's travel over a window is one `value_range` check on the rig's `foot` parts, with the `window` it reads, for
example `{"version":1,"timeSpace":"root","fps":10,"window":{"start":0,"end":6},"checks":[{"id":"feet","target":{"rig":"fox","parts":["foot"]},"kind":"value_range","channel":"centerY","min":-400,"max":400}]}`;
for a foot or hand that must keep moving use `kind: "must_move"` with `min`, `within` and its own `window`.

### Staging

Staging follows character-rigging `references/cartoon-film.md` §4 for the beats allowed here: two figures that touch
stand on one floor line, an empty parent is never faded (fade its leaves), and a moved point changes only that point.
Each character acts as its "Acting from the plot" says: the beat's mood on the face and body, the head turned a little
toward whoever it speaks to or notices, a gesture with the free hand only, and what arrives in front of it ending on its floor line.

Before building, list one shot per beat, each with its size:
- **wide**: the establishing shot, the opening beat only;
- **medium**: the characters are at least 35% of the frame height, for action and dialogue;
- **close**: head and shoulders, the face at least 15% of the frame width, for the emotional beat.

A story has at least 3 shots, and its emotional beat is a close. Change the framing with the camera: the `push_in`
preset (`zoom` is the scale it ends at) for a move in, or a cut, the camera keys on the same frame, for a new shot. A move
eases and never snaps in the middle of a beat. Each move follows cartoon-film §4 "Camera and cuts": one per
beat and only for a reason (follow a walk, push in on a reaction, drift on a calm beat), the camera held still
while characters talk or act fast, within its speed limits.

Two characters who talk or react to each other face each other, both in the three-quarter view, never both side-on.
Nothing important is cut by the frame edge: never a face; feet leave the frame only in a close. A prop that changes state
(a tower that falls, a cup that fills) crossfades over at least 6 frames; it never swaps in one.

## 5b. Join (episode only)

Join the shots as character-rigging's "Films are scenes of scenes" says: no joiner tool. Build a root scene with
one `scene` asset per shot (`uri` the shot's `sceneUrl`) and a `track` of clips in shot-list order, each clip's
duration its shot's. Put the shot list's transitions on the clips. Captions, if any, go over the root, and
background music goes on the root under every voice.

A caption never sits on a character or a prop. Before placing one, read the figures' extent in that shot (a rig's
`anchor.bounds` from `picsart_scene_build_model`, or `picsart_scene_query_layout` with `ids` naming the rig layer and
the prop), then put the caption in the band they leave free: `verticalAlign: "top"` when they stand low in the
frame, the bottom when they stand high, with a `margin` that clears the tallest figure at the caption's time. A shot
that fills both bands gets its caption at the side the figures leave, or only while they hold still. Look at a
contact sheet at each caption's time and move any caption that covers a face, a hand or a prop.
Choose and duck it as background-music says.
Validate the root with `picsart_scene_validate`.

## 6. Review

**Episode:** check each shot yourself first (below), then the root; the user's reviews are the rounds of stage 1.

Check the busiest beat's 3 to 5 seconds first, then the whole clip, with the self-check's tools below on the live
scene, never an export, and look at every beat of it, not one still. Review it as motion-review says, with the review loop of cartoon-film §7 (stills at the extreme moments
on one contact sheet, sent to the user) and, for a character built here, character-rules' Check. The checks that matter:
- no torn, floating or missing part in any frame, and the far hand never vanishes in a walk;
- planted feet do not slip, the walk starts and stops cleanly, and the character stays on the floor line;
- a wave keeps the hand beside or above the head, never over the face;
- a held prop stays at its socket in every frame, and is picked up and put down without a jump.
- every character action passed the pose review of cartoon-film §7 (start, deepest pose, contact, prop swap, end, and a
  zoomed crop of each joint the action turns), and you tell the user which actions were visually checked, never only
  that the scene is valid.
- every camera move, cut and transition passed the camera review of cartoon-film §7 (start, middle and end of
  each move, both sides of each cut and transition).

**Self-check before the editor review (required; neither the editor nor the export starts without it).** The check is run by tools over the
whole window, from 0 to the composition `duration`, never over one beat and never from memory. Do these in order, and name the
results in your reply to the user before you open the editor: (1) `picsart_scene_contact_sheet` at about 2 frames a
second over the whole clip, looked at and sent to the user; (2) `picsart_scene_check_motion` at 10 fps over the whole
window (one call up to 100 s; a longer clip in consecutive bounded windows, each under the tool's 1000-frame limit, that together cover 0 to `duration`) on each character's foot and hand part layers and on the layer of any held prop, and `picsart_scene_lint_layout` at a frame in each beat;
(3) every point, reach and hand-over: `picsart_scene_query_layout` at the beat's time and compare the hand with its target
(a point that misses its target by more than a hand's width is a failure); (4) the voice-fit check below; (5) the beat check of Beats: motion and order, one `picsart_scene_check_motion` per beat on the character, on the background layers and on any prop, and the first appearance of each layer against its beat. A clip that was not
watched end to end by this check is not opened for review or exported, and you never tell the user you have not watched it: run the check
first. Fix each failure through its own path and check again, before you open the editor:
- no stretch longer than 1 s where the characters, their hands and their feet all hold still (`observedMin` and
  `observedMax` flat over that stretch in `picsart_scene_check_motion`), except the ending hold: add a beat or an idle,
  or shorten the clip (Voice fit);
- a prop's string, tail or strap never crosses a character's face or head unless the story says so (sheet): move the
  prop's socket or hold it in the other hand;
- legs cycle while a character moves, and nothing freezes for over 1 s except the end hold: also run
  `picsart_scene_check_motion` at 10 fps on a foot's and a hand's part layer (`<id>__leftFootArt`,
  `<id>__rightHandArt`, ids from `picsart_scene_query_layout`) and read `observedMin`/`observedMax`: a foot that
  never moves up and down, or a hand flat for seconds, lost its preset bindings, so reapply `acting` (or
  `walk_cycle`) and merge new keys into `content.parameters`, never replace it;
- a held prop sits in the palm and is layered right (no tool checks this; look at the sheet): hold it in the near
  hand, `heldBy` the near side (`right` on a rig as drawn);
- no torn or missing part, and nothing cut by the frame edge (sheet; `picsart_scene_lint_layout` only lists a
  layer mostly off canvas): move the layer's `transform.position`;
- characters and props do not overlap each other (sheet; `picsart_scene_lint_layout` compares whole frames and
  flags a pair that does not touch): move the layer's `transform.position`;
- whatever stands nearer paints in front: for each beat where layers overlap, read each layer's `zIndex` and bottom edge
  from `picsart_scene_query_layout`: the layer whose bottom edge stands lower is the nearer one and must have the higher
  `zIndex`; also read `groundPaintOrder` in `picsart_scene_lint_layout`. On a failure, move the nearer layer after the
  other in `layers`;
- the ending hold is 1 s or less (`picsart_scene_check_motion` shows when the last part stops): shorten the
  composition and layer `duration`;
- the voice-over starts on its beat: move the audio layer's `start`;
- voice fit: the scheduled end of the last line (its start, which already counts the lead and every gap, plus its probed duration) is within 1 s of the composition's end minus the ending hold: shorten or fill as Voice fit says.

**Episode: continuity.** On the root, render one contact sheet with `picsart_scene_contact_sheet` across each shot
boundary and look: each character the same size and look on both sides of a cut, and screen direction kept
(who walked out right walks in from the left), and the next shot's first action starts after the transition. A mouth that does not move on its line: lip-sync-lines.

REVIEW the preview with the user: open the scene in `picsart_scene_editor` (picsart-video-rules, REVIEW) and end
the turn. The contact sheets above are your check and are not the review. They tweak timing, positions and
colours there or in `picsart_scene_tune`, or ask in words. Nothing is exported until they approve the scene
you opened, unless they said in words to skip the review.

## 7. Export

Only after the editor review in stage 6 is approved (or skipped at the user's word; where the host cannot draw the editor, its fallback review on a draft preview export stands in): the final `picsart_scene_export`, 1080 by 1920 (16:9: 1920 by 1080) at 30 fps (an episode: the root scene). DELIVER the `downloadUrl`, naming each check that failed its bar and each shortfall you saw in the frames (a point that stops short of its target, a finish not applied) before any praise, and never saying the brief was met when you saw it was not, and for each character whether it was loaded from the library or newly drawn (DELIVER in picsart-video-rules), naming any character whose style is not the film's (or is unknown) as a style mismatch. Save the approved scene to
the library as kind `story` with `picsart_scene_library_save` (an episode: each shot's scene and the root scene), and say where it is kept. Say where each
described
character is kept.
