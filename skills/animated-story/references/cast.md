# Cast (stage 2)

Read at stage 2, before the cast board opens, and again when a character is added or rebuilt. Saving once and placing by reference (**Pick**) stay in the use case's SKILL.md, since every shot uses them.

A style whose `cast` is `shapes` builds no rig: its characters are drawn as that style's recipe says (**A shapes character** in [new-character.md](new-character.md)), and this stage places and checks them, never rigging them. A style whose `cast` is `pictures` opens the cast board first, and a ready-made pick (`choice: "ready"`) or a saved one with a `libraryId` (`choice: "saved"`) goes straight to Pick, with no picture asked for or drawn; every other character is cast **From one picture** (below): the pose list per beat comes first, then each base picture, its sheets and plot poses as character-rigging's `references/picture-sheets.md` lays out; it never offers a part sheet. A style whose `cast` is `poses` builds no rig and cuts no parts: draw each character's base, save it, then per shot generate only the key poses that shot's beat needs, each an edit of the base, as the style's "Shots" section says. Only a `rig` cast is built, as below.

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

**A new character's look.** Once you know which characters are drawn new (Describe or From one picture), settle their look before the first
quote; a look the user's words give (build, hair, clothes) is used as given. For the rest, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once for the whole cast, in ONE text question,
never a picker or board: 2 or 3 looks that fit the story and style, one line each with build, hair and outfit colours (a cast's line names every new
character), then an open line for the user's own. Each gets its own main outfit colour, never blue by default, named per garment in `{outfit}`.

**Character pictures are transparent** (base, pose, view): transparent PNG, else `picsart_image_remove_bg`. A picture a cut
reads (a sheet, Woodblock's paper) keeps its ground.

**Build a new character** by its path, each laid out in [new-character.md](new-character.md):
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
