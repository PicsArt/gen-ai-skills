# Animated-story flow

The order of work for a short film in one of the styles here. Cast, scene table and sound follow
the `character-rigging` skill's `references/cartoon-film.md` (read with `picsart_scene_recipe`, `name: "character-rigging"`); this page is where the style
comes in and how a film is assembled and saved.

## 0. Intake and the story

In interactive pace, if the user asks to pick a style before giving a story, open the picker in §1 immediately. Otherwise settle in a few lines: the purpose, the format (9:16, 1:1 or 16:9), the length, the audience,
and one line, "what the viewer should feel or do". The voice and the music are asked later, once the story is approved
and the picture is built; a style whose `score` is `first` is the exception for music, offered after the plan is
approved and before any shot is built, since its beats are timed to it ("Score last"). Then shape the story:

1. **A true process or idea** carries the film, with one anchor hero the eye returns to.
2. **A held beat of silence** sits just before the payoff, and the end comes back to the start, changed.
3. **A recurring thread** (an object, a colour, a sound) runs through, and every cut has a link: a match on shape,
   motion or colour, a word that hooks the next shot, or a sound that does.
4. **The format is drawing method, stage and clock** (what draws it, what it is drawn on, how it keeps time), so films
   do not all become "title, three bullets, logo".
5. **Act the idea, do not label it.** Show the thing happening; a caption confirms, it does not carry.
6. **The picture first, the voice after.** Time the shots silent from estimated line lengths (words ÷ 2.3 + 0.4 s);
   make the voice only after the user accepts the first render, and when the real lengths arrive a slot that can grow
   grows to fit and you say so. When the picture's length is fixed (a generated take, or a length the user set), the
   line is shortened and made again instead. A recording the user already sent is real from the start: time to it at once.
7. **Banned machine defaults:** a centred title on a gradient, everything fading in, labels pinned to corners, a
   logo sting, a stock swoosh.

## 1. The picker

1. Use a style the user already named. In unattended pace, assume the best fit from [the animated-story list](animated-story-styles.md) with a story or Classic cartoon without one. Record the assumed style in `openDecisions` with its free preview. Follow picsart-video-rules’ unattended pace and stop before a step that locks the choice or spends on it.
   For an interactive style choice before the story, open `picsart_scene_picker` immediately with `source: { catalog: "animated-story-styles" }` and
   `selection: "one"`. The default on a skip is Classic cartoon. With a story, read only [the film ids, labels and notes](animated-story-styles.md).
   Rank 4 to 6 fits, best first, and send those ids in `order` and `recommended` inside the same `source`.
   The first recommended id is the default on a skip. Both calls offer every film style with its catalogue preview and category.
   Once the picker opens, end the turn. On the next turn read its `scene_picker_feedback`. If `selected` is empty, follow the comment and offer revised choices if needed. Apply the default only on an explicit skip. A comment that names a story, a title, a character or an idea is the story, or its seed: write the plan from it and never ask which story or what happens.
   Once a style is settled, match its label in [the style index](style-index.md) and read that style's recipe.
   If the host cannot draw the picker, use the film labels and previews from the index for its text choice.
   If the server lacks the compact list, rank from the index. If the picker lacks `source`, build the same cards from the index as
   `scenes`, following its chip order and recommendation rules, with `selection: "one"`.
2. In interactive pace, ask the rest in one panel: palette (take the style's own or the user's brand colours,
   keeping the style's one hero colour), length, and the facts the film must state (names, numbers,
   places). Wait for the answer before drawing in interactive pace. In unattended pace, put the outstanding questions and assumptions in `openDecisions`. Use the recommended palette and length for free work. Leave missing names, numbers and places as placeholders until confirmed.
3. For a rigged story or explainer, prove the style in its prescribed built,
   in-action review; for other styled films, show the style frames and ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) for approval before animating them.

## 2. The rough cut

1. Write the shot list: one line per shot with its place, who acts, what happens and its length.
2. Make every shot an ordinary scene that holds a **name card**: a plain card reading the shot's name and
   number, at the shot's final length. A card marks a shot not yet drawn.
3. Write the joiner scene last: it places each shot (a `scene_ref` to the shot's saved scene) in order, with
   the cuts and any shared sound. Play the rough cut to judge pacing and length before drawing anything.
4. The final export refuses while a card remains in any shot.

## 3. The shots

Draw one shot at a time with the style's reference and [FRAME.md](FRAME.md). A hosted scene URL never
changes, so a finished shot does not replace its card at the same address. Each landing is:

1. save the finished shot (a new URL);
2. re-save the joiner pointing at that new URL (a new URL too);
3. post the fresh joiner link to the user.

A character drawn for a shot comes through the part-sheet flow (the `character-rigging` skill), except in a `poses` style. Every arm and leg is two pieces, upper and lower, in every style; read the style's "On a part sheet" before drawing, because a limb drawn as one tube or line is refused. Lip-sync needs a `rig` cast, or a `shapes` character that has a face and a `mouth` chart ([shapes-character](shapes-character.md)); a face-less `shapes` figure (silhouette, stick, woodcut, stained glass, pixel) cannot talk.

In a `poses` style no character is rigged or cut into parts. Each shot is planned by its key poses before any picture is drawn; each pose is one generated picture, an edit of the character's base with the base passed as the style reference, cut from white and held whole. The style's "Shots" section names the beats (an action beat, a calm beat, a reaction) and the effects and camera that move each one. A character talks by swapping only a mouth patch taken from an edit of the pose, so lip-sync works without a rig.

### The style picture

An image model follows a picture of a style far more closely than its description, so in a style whose `cast` is
`pictures` or `poses` no picture is drawn from the recipe's words alone. Before its first picture is generated (a
character's base, a place, a prop, a background plate), take one still of the chosen style's own tile, once per film:

1. `picsart_media_video_stills` on the chosen row's `previewUrl` in [the style index](style-index.md), with
   `times: [0.5, 1.5, 2.5]` and `labels: true`. Look at the sheet and pick the time where the characters show
   whole, faces clear and eyes open, with no effect (a flash, speed lines, a title) over them.
2. The same call with that one time, `columns: 1` and `tileWidth: 1280`: its `url` is the style picture. Keep it
   in the film plan. The link is temporary, so take it again when a generation refuses it.

Pass the style picture as the last `imageUrls` entry of every picture drawn new in the style: the first
character's base, each later character, creature, prop and place, with the earlier pictures the recipe names
before it. An edit of a picture (a view, a pose, a part edit) passes only the picture it changes, as the recipe
says: that picture already holds the style. The tile still is a style reference only: a film set somewhere else draws its own place. Add these sentences to the end of the prompt of a picture drawn new with the style picture, never of an edit:

> The last reference picture shows only the style: match its line, shading, colour, light and the shapes of its
> eyes, faces and bodies, but do not copy its characters, their faces, hair or outfits, its place or its layout.
> Draw the place, characters and props this prompt describes, even where they differ from the reference.

A style with several looks ([picture cut-out](picture-cutout.md)) passes the style picture only when the look
picked is the one its tile shows; the user's own picture of a look takes the still's place. A style whose `cast`
is `shapes` or `rig` takes no style picture: no generation in it (an SVG, a character, a place, a prop or a plate)
gets the tile's still. The inputs its own recipe names (a band layout, an earlier picture) still go. The still is a reference for `picsart_generate` only, never an input to a cut or a
build, and never saved as a character's or a place's picture.

Never describe a landing as overwriting the card's file, and never reuse an old link after a landing.

When a style is built from a reference film or a reference frame set, measure it first (palette, sizes, positions
and step rate: the `reference-fragment-matching` skill, "Measure the reference before drawing anything") before the
first shot is drawn.

Before a shot lands, run [the QC pass in FRAME.md](FRAME.md#the-qc-pass) on it: a viewer's pass first, then the
per-shot pass table. Before the joiner is sent, name the film's weakest shot and fix that one first; judge the
whole film on a phone-size contact sheet at one frame per second, where the style's signature must show in every frame.

## 3b. The style's finish

The chosen style's finish goes into the first scene you write, never as an extra afterwards: its stepped rate (a divisor of
the root fps), its film or paper look on the `scene_ref`, and its title card or iris. Each recipe names it in its
"Finish" section; follow that section and do not restate it. A style whose "Finish" says no finish needs none.

## 4. Score last

The style's `score` says when. `last` (the default): music and sound effects go in after the picture is locked,
cut to its final lengths, as in
the `scene-video-edits` recipe. `first`: the beat
table is written before the shots and the picture is keyed to it.
