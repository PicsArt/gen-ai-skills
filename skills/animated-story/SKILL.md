---
name: animated-story
description: Make an animated story you can edit afterwards - 2D or 3D animation, not generated video - such as a cartoon, a kids' story or a mascot clip. One clip in one place, or an episode with several shots or characters who talk, lip-synced, with the shots joined into one video. Commands /animated-story-*. Not for live-action or generated films (movie-producer, make-short-drama), nor for motion on a design (animate-design).
metadata:
  uses: character-rigging, scene-building-basics, voice-over-generation, lip-sync-lines, visual-style, visual-styles, background-music, motion-review
  optional: visual-style, visual-styles, voice-over-generation, background-music
  title: Make a cartoon
  short-description: Cast a character and make a short animated scene
  argument-hint: '[who is in it and what happens]'
  starter-prompt: Make me an animated story with a character.
---

**Short commands.** When the first word of the user's message is exactly `/animated-story-classic`, `/animated-story-simple-shapes`, `/animated-story-lofi`, `/animated-story-kids`, `/animated-story-anime`, `/animated-story-painted-anime`, `/animated-story-retro-anime`, `/animated-story-pastel-anime`, `/animated-story-action-anime`, `/animated-story-chibi`, `/animated-story-watercolour-anime`, `/animated-story-night-city-anime`, `/animated-story-rubber-hose`, `/animated-story-paper`, `/animated-story-paper-playhouse`, `/animated-story-storybook`, `/animated-story-shadow-puppet`, `/animated-story-manga`, `/animated-story-mid-century`, `/animated-story-silhouette`, `/animated-story-retro-future`, `/animated-story-pop-up-book`, `/animated-story-clay`, `/animated-story-silent-film`, `/animated-story-one-line`, `/animated-story-stick-figure`, `/animated-story-stained-glass`, `/animated-story-woodblock-print`, `/animated-story-ink-wash`, `/animated-story-woodblock`, `/animated-story-woodcut`, `/animated-story-sketch`, `/animated-story-brick`, `/animated-story-blocky`, `/animated-story-cutout`, `/animated-story-flat-ink`, `/animated-story-pixel`, `/animated-story-tone-on-tone`, `/animated-story-nursery-rhyme` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/remix` is not `/remix-reel-structure`.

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
"not yet". For a side-view character that sits down and stands up in place, use `motionPreset:sit`. Its numeric `seat` is the pelvis height as a fraction of standing hip height (0.5 to 1). For a named seat on painted furniture, use `sit_on` as in stage 3. A set picture's front pieces are cut as objects with `picsart_scene_cut_parts` `bands` and the character is stood on the place's floor with `on_floor` (character-rigging, cut-from-one-picture): a bench or a table's near edge is cut as an object, the character is not staged clear of it. A pose the skin cannot bend into (a seated skirt, a fist) is reworded on a part-sheet or ready-made rig. An edit the user asks for is done as asked, such as slowing the ending.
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
If this host cannot draw the picker, read visual-styles' `references/style-index.md` for the film labels and previews and offer the choice in the host’s text format.

After the selection (or a named, skipped or unattended choice), match the chosen label to its row in visual-styles' `references/style-index.md`.
Read only that style's detailed recipe, `references/<id>.md` of visual-styles. Use the chosen row for `words`, `rows`, `cast` and `score`; an empty cell takes the defaults: `words` `voice-over, captions` for a clip (a narrator's voice offered, with the captions) and `lip-sync` for an episode, `rows` shots,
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

**Every scene animation shown to the user opens in `picsart_scene_editor`** (picsart-video-rules, "Every scene animation is reviewed in the editor"): a character test render, each revision and the film's rounds, not only stage 6.

**An episode is reviewed by round, on the whole film: one card on the joiner per round, never one per shot.** Round 1 is not an editor card: before any spend, show the episode as a plain-text table, one row per shot with its name, its length (its words ÷ 2.3 + 0.4 s) and its lines, and ask OK or what to edit, in plain text, never `picsart_scene_editor`; round 2 has every shot built, silent, with the captions timed; round 3 is the same film with the voice. Open each round with `tools: ["comments", "trim", "delete", "add_shot"]` (picsart-video-rules, "Open the editor"). The user pins or comments anywhere; map each pin's time to the shot that holds it and fix those shots. After each card end the turn and open nothing else (picsart-video-rules, "An open card waits for its answer"): Accept, or saying it is ready, approves the round, and Submit brings the pins. A single shot over about 15 s that is the riskiest may get its own early card.

Follow the chosen style's own reference in visual-styles (`references/<id>.md`), and read the film's flow with `picsart_scene_recipe`, `name: "visual-styles"` and `reference: "references/film-flow.md"`, for the rest: the plain-text shot table
first, every landing re-saves the joiner and posts the fresh link, and the final export refuses while a name card
remains (a name card is only a placeholder for a shot not built yet, never opened for review). Record the style in the film plan and never ask for it again, also when the work resumes.

## 1b. The plan

Choose the mode (above). Turn the request into one short paragraph and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the user to approve or edit it in one turn (this check before anything is paid for guards the credits, so it is the one exception to picsart-video-rules' rules 7 and 8 on yes-or-tweak questions), with the style and how its words are carried (from `words`) shown beside it: who (any number of characters), where (a clip: one place), what happens, as a guide in 3 to 5 beats and never a limit, the words the style's `words` carries (narration lines, captions, intertitles or sound words, and no voice line where `words` has none), the palette (the style's own, or the brand's colours keeping the style's one hero colour), the length, and the facts the film must state. This ask is the story only: it suggests no voice and no music, because the film goes part by part and the sound is its own step once the picture is accepted (**The sound**, stage 5). A beat is
one of: walk in or out, idle, wave, reach, pick up, hold or carry a prop, put it down, jump, jog.
Think and hand-over join the list when `picsart_scene_capabilities` shows them. Read the allowed actions
from `picsart_scene_capabilities`, not from memory: a beat it does not list is reworded or refused.

**Plan before building** (character-rigging `references/cartoon-film.md` §1): every story question that changes a
drawing (who waves to whom, which way they walk) is settled in the same turn. Each beat also carries every
character's mood and reaction, worked out from the plot (cartoon-film §4 "Acting from the plot"), not left for the user to spell out.
The plan also names every picture it needs with its credit cost; its lines are words here, and a voice's cost is quoted only in the sound step. Quote each picture for the plan with `picsart_preflight` on its model, size and count and a one-line prompt, and call that quote provisional; the stage that draws a picture writes its full prompt and quotes it again with its real inputs (such as `imageUrls`) before the spend. A character's part sheet is quoted on model `gpt-image-2.6-sunburst`, aspect ratio 3:2, `extra` `{"outputFormat": "svg", "complexity": "medium"}`, count 1; it is drawn at Cast, and only then is character-rigging's `part-sheet-prompt.md` read for its full prompt. Build a face, a pose or a small prop in
the scene first; a generation is proposed only after that attempt visibly fails.

**Episode: the shot list.** Instead of the paragraph's beats, write one row per shot, approved in the
same ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says): place, who is in it, its beats, its lines (speaker and text), its size (wide, medium or close,
as Staging says), its camera move or hold, and the transition into it (a cut by default, `crossfade` when time
passes, `iris` or a `shape_reveal` wipe for a new chapter: cartoon-film §4 "Camera and cuts"). Cast and places are fixed for
the whole episode; its length is the sum of the shots. One world holds for every shot (cartoon-film §2): the same light,
grade and fades, each character's height from one reference figure, and each voice's first-line settings. The user reads the shot list before the question, as picsart-video-rules's `references/HOST.md` says; where it has the shot list shown on its own first, the user's reply approves or edits it, and the ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) after it carries only what is still open. A long film is built shot by shot and reviewed by round (stage 1). Where the style's `rows` is `panels` or `drawing`, a row is that unit and not a shot.

## 2. Cast

**Every character is saved once and placed by reference.** Whatever its cast kind, a character is built or drawn once,
saved with `picsart_scene_library_save` (`kind: "character"`, tagged `style:<style id>`), and then placed in every shot by
its `library:` uri (Pick, below), never inlined, so it is the same drawing in every shot. A drawn character follows it too.

A style whose `cast` is `shapes` builds no rig: its characters are drawn as that style's recipe says (**A shapes character** in [references/new-character.md](references/new-character.md)), and this stage places and checks them, never rigging them. A style whose `cast` is `pictures` opens the cast board first, and a ready-made pick (`choice: "ready"`) or a saved one with a `libraryId` (`choice: "saved"`) goes straight to Pick, with no picture asked for or drawn; every other character is cast **From one picture** (below): the pose list per beat comes first, then each base picture, its sheets and plot poses as character-rigging's `references/picture-sheets.md` lays out; it never offers a part sheet. A style whose `cast` is `poses` builds no rig and cuts no parts: draw each character's base, save it, then per shot generate only the key poses that shot's beat needs, each an edit of the base, as the style's "Shots" section says. Only a `rig` cast is built, as below.

**Only when the plan has a character** (a story of scenery or objects has no cast step, board or lookup). One character at a time. The pick is the cast board, `picsart_asset_choose_characters`, with `flow: "cartoon"` and the chosen style's id as `style`, so it offers only the saved characters drawn in this style: one card per character, never one per view, and never
`picsart_scene_picker`. The board lists the user's saved characters itself, on every card's Your assets tab, each with its
picture and its style tag, only their saved cartoon characters, never a film's pictured people, so look nothing up first: a lookup draws nothing
(picsart-video-rules, "A lookup draws nothing"). **If the board shows no saved character, never say "pick from your characters"**: the ready-made
cast and the new-character options are what it offers, as for a new user. With saved ones on it, those stay offered too.
The answer's `choice: "saved"` names the card: with a `libraryId` it is ready to use (`library:<libraryId>`). `choice: "ready"` is one of Picsart's rigged cartoon characters from the board's Ready-made tab, which on this board offers only these, in the chosen style, never a film's looks: it is ready to use, each view by its own `uri` in `ready.views`, and nothing is built, saved or spent. A film character's
portrait or turnaround is not on this board; when the user brings one, it has no `library:` id, so it is "make a cartoon of your saved character": a build path (below)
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
`value` `{ id, start, duration, content: <the snippet> }`. A character saved in several views (front, three-quarter, side) is one item: `library:<libraryId>` places its front, and each shot takes the view it needs by the `uri` that `picsart_scene_library_list` gives in the item's `views` (`library:<libraryId>#side` for a walk). The reply may also carry a `transform` (`scale: [-1, 1]` for a character stored facing the other way): put it on that outer layer, or the character faces the wrong way and shots staged face to face break. A ready-made one
is the exception, placed inline: `picsart_scene_apply_template` with the `uri` of the view the shot needs from the answer's `ready.views` (the front unless the shot walks or is in profile), `mode: "inline"`, the shot as `scene` and `at` for where it enters. It goes in as one layer carrying the character's own body and plays to the shot's end, so give the shot its composition `duration` first: a shot with none is refused.
Actions are applied later, to the placed character, with `picsart_scene_apply_preset`.

**A new character's look.** Once you know which characters are drawn new (Describe or From one picture), settle their look before the first
quote; a look the user's words give (build, hair, clothes) is used as given. For the rest, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once for the whole cast, in ONE text question,
never a picker or board: 2 or 3 looks that fit the story and style, one line each with build, hair and outfit colours (a cast's line names every new
character), then an open line for the user's own. Each gets its own main outfit colour, never blue by default, named per garment in `{outfit}`.

**Character pictures are transparent** (base, pose, view): transparent PNG, else `picsart_image_remove_bg`. A picture a cut
reads (a sheet, Woodblock's paper) keeps its ground.

**Build a new character** by its path, each laid out in [references/new-character.md](references/new-character.md):
**A dog or cat** (free, no sheet; read it too for any other four-legged animal drawn on a sheet) or **Their own sheet** (a part sheet the user drew).
The others are **Describe** (a part sheet drawn from the user's words), **From one picture** (parts cut from one picture) and **A Spine rig**.
Read that path before its first call; it spends only where it says and names its own review and save (tag `style:<id>`).

**The in-action review.** Once the cast's new characters are built, the user reviews them together in ONE `picsart_scene_editor`
opening, never in a still picture first and then an actions test. It is short and simple, one cast-check scene built for the whole
cast: one row per character, its views side by side, each with a small name label ("Mia, side"), showing only the views the story's
shots use. Every character idles at the same time, blinking where its rig has blinks, and one that speaks also talks: a `talk_beat` with a short silent mouth cycle (`motionPreset:cycle` on its `aa` viseme, `period` about 0.3 s), its row drawn large enough (or with a head close-up) that the mouth is seen to move, so the clip lasts one beat of about 3 s
whatever the cast size; it shows each rig reads and holds together in every view it appears in. A frame holds at most 4 characters
and 6 rig views; a bigger cast goes in frames of up to 4 characters, about 3 s each, one after another in the same opening. A
character reused unchanged from the library is left out, unless the story uses a view of it never shown before. Story motions (walk, jump, reach, sit, point) are not played here: they are reviewed in the shots, in the editor, where they are used. A build path's "in-action review" is this one opening, after the cast's last new character is built.

Apply the motions in as few `picsart_scene_apply_preset` calls as fit, at most 32 `presets` entries per call (one call per frame for a big cast) (each entry its own `layerId`, `preset` and
`params`): a scene of hosted rigs is read once per call, so one call per preset costs about half a minute each. Never fake a view the
build lacks (a mirrored front or a squashed one), and say which view is missing when one is. The review is for comments only: open it with `tools: []` and `comments: "canvas"`, which leaves the user pins on the picture,
no editing and no Edit note on the timeline (picsart-video-rules, "Open the editor"), and tell the user in one line that this view is for comments. Route an appearance defect to the sheet, a joint or assembly defect to the build, and a preset
that misposes an otherwise correct rig to that beat's rig controls; replace the failed preset with those controls, report the substitution, and save after acceptance.

After a sheet or rig fix, rebuild the affected views and check their affected actions here. After a beat-control edit, replay that beat.

## 3. Place

Build the place as [references/place-and-prop.md](references/place-and-prop.md) lays out, read before this stage begins: the background follows the chosen style's recipe, and a set is one picture with the floor line where the characters stand.

## 4. Prop

Only when a beat needs one, one prop per character, as [references/place-and-prop.md](references/place-and-prop.md) says.

## 5. Build the scene

Presets first, through `picsart_scene_apply_preset` and `picsart_scene_patch`: the walk, wave,
reach, hold and carry, jump, jog, idle, with the camera fixed for each shot and one view per beat. Several presets on one scene go in one `picsart_scene_apply_preset` call with `presets`, applied in order (read the result's `results` for each one's `phases` and notes). What no preset gives follows **Motion, in this order**.
Place each character's scene with `fit: none` on the floor line.
A prop that falls, is dropped, lands or plops uses `picsart_scene_apply_preset` `toss`. A held prop takes `holder` and `holderSocket`; a whole character takes `bounces: 0` and `footY`, the px from its position down to its feet. Never stack `squash` on a layer `toss` drives. The narration is one of (only the words the style's `words` names are made: with no `voice-over` or `lip-sync` in it, no voice is generated or spent):
- a generated voice: write the narration lines now, but make the voice only after the user accepts the first render and says yes to it in the sound step (**The sound**, below): then quote it with `picsart_preflight`, SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask with that same tool (what fits, if anything / raise the cap / stop), never a typed list. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), and generate it as voice-over-generation says;
- the user's own recording, received with `picsart_drive_upload_ask` (`accept: 'audio'`) and transcribed with `picsart_media_transcribe` for its timing (give `text` when you have the script);
- the lines as captions, with no voice.

A child character's lines take a child's voice, cast as voice-over-generation says; say which voice was picked.
**Sound and voice.** The order (the picture first, the voice after), the sound step, voice fit, music and, in an episode, dialogue and lip-sync are laid out in [references/sound-and-voice.md](references/sound-and-voice.md): read it before you time the first line, and follow it for every clip and episode. Music under speech is keyed as [references/music-under-speech.md](references/music-under-speech.md) says, which it links.

**Rig abilities, one call each** (`picsart_scene_apply_preset`, `layerId` the rig layer):
- A jump moves the layer in stage px: `{"preset":"jump","layerId":"kid","params":{"start":1,"height":40,"landX":200,"landY":-60}}` (`landY` -60 onto a 60 px stool,
  +60 off it); the result's `phases` (`takeoff`, `top`, `landing`) are the seconds to key sounds to.
- A wave with a hop, or over a sit: apply `jump` or `sit` first, then the wave as a `clip` (rig-clip.md) on the same layer and time; it takes the arm and gives it back. Over a sit the `wave` preset's hand pops on cut-out rigs. A clip refused on a front view: use the `wave` preset, or wave as its own beat. A jump after a wave is refused.
- A layer whose position something else already moves (your own keys, a travelling `walk_cycle` or `acting`) takes the walk or
  `acting` with `travel: "in_place"`, and you move the layer; two writers on one position are refused. Read a preset's parameter
  types from `picsart_scene_capabilities` before passing one (an `acting` text parameter declared as a number is refused).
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
`returnSceneUrl: true` so it has its own `sceneUrl`: one document per scene, joined only at the end (cartoon-film §6).
A shot or place written to a file in your shell goes up with `picsart_upload_local_files` with `files: [{"name": "shot-2.json", "type": "scene"}]`:
a `.json` is taken as a scene only with that `type`.

### Motion, in this order

Take a motion at the first step that gives it:
1. **A preset, by intent.** `picsart_scene_capabilities` with `sections: ["motionPresetList"]` lists every preset with its category, tags and parameter names (add `tag:<name>` to narrow it); the table below is the slapstick starting point.
2. **A gesture no preset gives: a `clip`** (a bow, a head scratch), step by step as character-rigging's `references/rig-clip.md` says.
3. **A live `expression`** on the property, for anything that repeats, decays, orbits or follows another layer: `"animations": {"rotation": {"expression": "return 12*math.exp(-6*time)*math.cos(18*time)"}}`. A vec2 property (position, scale) returns `Vec.v2(x, y)`, never `{x, y}`.
4. **A few eased keys through `picsart_scene_patch` `animate`**, for a one-off pose or path: `{"op":"animate","layer":"lid","property":"rotation","keys":[[0,0],[0.5,-25,"ease_out"],[0.9,0]]}`; an easing shapes the move from its key to the next, so the last key takes none.
5. **Never keys sampled from a formula.** Evenly spaced keys on one track are a formula: a sine typed as eleven keys is an `expression`, a bounce typed as thirty is a preset or an `expression`. A helper in your own script that turns a formula into keys is the same thing; a script may compute places, preset parameters and expression text, and nothing else.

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

Stage every shot as [references/staging.md](references/staging.md) lays out, read before the first shot is built: one shot per beat with its size (wide, medium, close), at least 3 shots with the emotional beat a close, camera moves per cartoon-film §4, facing and frame edges.

## 5b. Join (episode only)

Join the shots as character-rigging's "Films are scenes of scenes" says: no joiner tool. Build a root scene with
one `scene` asset per shot (`uri` the shot's `sceneUrl`) and a `track` of clips in shot-list order, each clip's
duration its shot's. Put the shot list's transitions on the clips. Captions, if any, go over the root, and
background music goes on the root under every voice.

A caption's `font.family` is a catalog key whose file Picsart hosts, such as `inter-tight-900`; never a bare family
name such as "Inter". A caption never sits on a character or a prop. Before placing one, read the figures' extent in that shot (a rig's
`anchor.bounds` from `picsart_scene_build_model`, or `picsart_scene_query_layout` with `ids` naming the rig layer and
the prop), then put the caption in the band they leave free: `verticalAlign: "top"` when they stand low in the
frame, the bottom when they stand high, with a `margin` that clears the tallest figure at the caption's time. A shot
that fills both bands gets its caption at the side the figures leave, or only while they hold still. Look at a
contact sheet at each caption's time and move any caption that covers a face, a hand or a prop.
Choose and duck it as background-music says.
Validate the root with `picsart_scene_validate`.

## 6. Review

**The self-check before the editor review is required: neither the editor nor the export starts without it.** Run it as [references/self-check.md](references/self-check.md) lays out, read before the first check: the busiest beat first, then the whole window by tools, never from memory, each failure fixed through its own path and checked again, and in an episode each shot first, then the root and its continuity sheet. Name the results in your reply to the user before you open the editor.

REVIEW the preview with the user: open the scene in `picsart_scene_editor` (picsart-video-rules, REVIEW) and end
the turn. They tweak timing, positions and
colours there or in `picsart_scene_tune`, or ask in words. Nothing is exported until they approve the scene
you opened, unless they said in words to skip the review.

## 7. Export

Only after the editor review in stage 6 is approved (or skipped at the user's word; where the host cannot draw the editor, its fallback review on a draft preview export stands in): the final `picsart_scene_export`, 1080 by 1920 (16:9: 1920 by 1080) at 30 fps (an episode: the root scene). DELIVER the `downloadUrl`, naming each check that failed its bar and each shortfall you saw in the frames (a point that stops short of its target, a finish not applied) before any praise, and never saying the brief was met when you saw it was not, and for each character whether it was loaded from the library or newly drawn (DELIVER in picsart-video-rules), naming any character whose style is not the film's (or is unknown) as a style mismatch. Save the approved scene to
the library as kind `story` with `picsart_scene_library_save` (an episode: each shot's scene and the root scene), and say where it is kept. Say where each
described
character is kept.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `background-music`: `library/background-music/GUIDE.md`
- `character-rigging`: `library/character-rigging/GUIDE.md`
- `lip-sync-lines`: `library/lip-sync-lines/GUIDE.md`
- `motion-review`: `library/motion-review/GUIDE.md`
- `scene-building-basics`: `library/scene-building-basics/GUIDE.md`
- `visual-style`: `library/visual-style/GUIDE.md`
- `visual-styles`: `library/visual-styles/GUIDE.md`
- `voice-over-generation`: `library/voice-over-generation/GUIDE.md`
