---
name: layered-design-craft
description: Make a still design - a poster, flyer, ad, cover or social post - as a layered design. One picture model makes it in layers, and each part (the background, each cut-out subject, each text, each shadow) comes into the Picsart editor as its own editable layer. Then its words change, its parts move or hide, and it leaves as a picture. Use when the user wants editable layers, a layered design, or a poster whose words or parts they will change later. Commands /layered-design. Not for a flat picture or an edit of one (generate-media alone) or a design from Figma (design-layer-import).
---

**Short commands.** When the first word of the user's message is exactly `/layered-design` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# A design in editable layers

generate-media loads this skill when the user wants a design whose parts they can change: a
poster, a flyer, an ad, a cover or a post. For that job it replaces generate-media's stages 3 to 6.
The user sees the price before the design, and the layers in the Picsart editor before the export.
It is a still picture: never open `picsart_scene_editor` for it.

## Credits at each step

The user sees what each step spends. Only the design charges; every other step is free.

| Step | Credits |
|---|---|
| 1. The brief | free |
| 2. The design | the `picsart_preflight` quote of the design call |
| 3. The layers | free |
| 4. Changes | free; a new picture for one part is a new design, quoted again as step 2 |
| 5. The picture | free |

- **Before the go-ahead:** in step 2, once the quote is in, show the five steps with what each
  spends, one per line, the quote in step 2's line ("1. Brief: free", "2. Design: about 40
  credits", "3. Layers: free", "4. Changes: free", "5. Picture: free"). A quote with no number says
  that the design charges and the amount is not known. When the go-ahead is asked on
  `picsart_ask`, pass the five steps as its `costs` too, in order: each `label` ("Brief",
  "Design", "Layers", "Changes", "Picture"), `credits` (0 when free, the quote for the design, or
  null when the quote has no number), and `current: true` on the design.
- **At each step:** open the step's message with its number, its name and what it spends ("3.
  Layers: free"). After the design, give its quote as an estimate ("about 40 credits, as quoted"):
  the result does not say what was charged.

## 1. The brief

You need what the design is for, the exact words on it (a headline, a line under it, a price, a
date), its look, and its frame. Every word on the design becomes a text layer the user can edit,
so get the words right first. Take what the request says; ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) only for what it leaves open, in
one question, the words first. The frame defaults to 3:4 for a poster or a flyer, 4:5 for a feed
post, 9:16 for a story and 1:1 when nothing says.

A picture of theirs that belongs in the design (their product, their logo) goes in as a
Picsart-hosted URL, as picsart-video-rules's Asset URLs says.

## 2. The design and its price

Write one prompt that names each part as its own element, top to bottom: the background, each
subject, each shadow or glow, and each text with its exact words in quotes and its type style. A
part the prompt names is a part the user can move.

The call is `picsart_generate` with `model: "gemini-nano-banana-3"`, the prompt, `aspectRatio`,
`resolution: "2K"` and `extra: { task: "svg_layering", thinkingLevel: "medium" }`, plus
`imageUrls` for the user's pictures. Quote that exact call with `picsart_preflight`, show the five
steps with what each spends, as Credits at each step says, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). On the yes, make it,
and follow the job with `picsart_job_status` until it ends.

The result is two files from one design: the `.svg` holds the layers and the `.png` is a flat
preview of the same design. SHOW the preview.

## 3. The layers

Call `picsart_scene_import_layered_svg` with the `.svg` URL as `svgUrl` and the `.png` URL as
`previewUrl`, each exactly as the result returned it. It is free. It answers with `sceneUrl`,
`layers` (lowest first, each with the name to show), `notes` and, only when the design could not be
split, `flat: true`.

- Say in one line how many layers the design has and name them top first ("5 editable layers:
  PEACH DAISY, Daisies, Candle, Shadow, Background"). Then say each of `notes` in plain words: a
  font that was swapped, a part that was left out.
- When `flat` is true, the design came in as one picture. Say so, and offer to make it again as
  a new SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) with each part named more plainly in the prompt, or to go on with the one picture.

Then put the scene into the Picsart editor at once: call `picsart_scene_create_project` with its
`sceneUrl` as `scene`, the design's name as `name` and the `.png` as `previewUrl`. It is free and answers at once. Give the
user its `editorUrl` as a link ("Open in Picsart editor"): the design is saved in their Picsart
account as a project, each layer editable there. Say each of its `notes` in plain words. When the
project fails, say so in one line; the user can still ask for changes and for the picture here.
End the turn.

## 4. Changes

Make each change the user asks for here on the latest scene with `picsart_scene_patch`, as the
scene-building-basics skill says. Each layer's `id` is the one in `layers`. A change the user makes
in the Picsart editor stays in that project and does not come back here.

- **New words:** set the text layer's `content.text`, one string per line. Keep its font, size and
  colour unless the user changes them.
- **Another font:** find it with `picsart_scene_fonts` and set the layer's `content.font.family`
  as that tool says.
- **Move, resize, turn or fade a part:** change the layer's `transform`. `position` is in pixels:
  a picture's centre, and a text's top edge at the point its alignment names (the left end, the
  middle or the right end). To hide a part, set `transform.opacity` to 0; to drop it, remove the layer.
- **A new picture for one part** (another product, other flowers) is a new design: quote it as
  step 2 does. The new design is a new scene, so make the user's earlier word changes again on it.

Check the scene with `picsart_scene_validate`, then save it as a new project as step 3 does, give
its link, say what changed, and end the turn.

## 5. The picture

When the user wants the picture here, export the latest scene once with `picsart_scene_export`,
`mediaType: "png"` and `startTime: 0`, and DELIVER it as picsart-video-rules says. The project in
the Picsart editor is this design's review: export with no `picsart_scene_editor` first, and never
say the review was skipped. The picture shows the design as it is here. When the user changed it in
the Picsart editor, export nothing: say that the picture with their changes is exported from the
Picsart editor, and that a change asked here starts from the design as it is here.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `design-layer-import`: `../../../animate-design/library/design-layer-import/GUIDE.md`
- `scene-building-basics`: `../scene-building-basics/GUIDE.md`
