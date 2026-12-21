---
name: make-character
description: Make one AI character with no film - a person or an animal drawn as one photoreal reference sheet, the canvas's strip (full-body front, side and back, and a large face close-up, in one row), saved to the user's Picsart Assets. A character maker for an AI influencer, a mascot or a recurring face. Not for a film's cast (movie-producer), nor for a single picture of someone (generate-media).
metadata:
  uses: film-cast-design, social-posting, ai-presenter
  optional: social-posting, ai-presenter
  title: Make a character
  short-description: Design one consistent character and save it to your Assets
  argument-hint: '[who they are, or a photo of them]'
  starter-prompt: Make me an AI character.
---

**Short commands.** When the first word of the user's message is exactly `/character` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Make a character

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "make-character"`: the answer leads with what this job reads and names the rest in one line.

Read picsart-video-rules first. One job: one character, with no film, as one approved sheet saved to
the user's Assets. A film's cast is movie-producer's; a single picture of someone is generate-media's.
An influencer saved before who comes back for new content starts at stage 9.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.

| Stage | Gate | Skills |
|---|---|---|
| 1. Who they are | — | film-cast-design |
| 2. Their look | ASK | film-cast-design |
| 3. The quote | SPEND | film-cast-design |
| 4. The sheet | ASK | film-cast-design |
| 5. Save it | DELIVER | film-cast-design |
| 6. Their channel (new influencer) | ASK, SPEND | — |
| 7. Their first post (influencer) | ASK, SPEND | — |
| 8. Post it (influencer) | ASK | social-posting |
| 9. Their next content (saved influencer) | ASK | ai-presenter, social-posting |

## 1. Who they are

Draft the character's descriptor from the user's words, as film-cast-design's Descriptors says:
line-keyed, concrete, what you invented marked as a proposal. Give them a name and an @tag from it.
They have no voice line: this character is not cast to speak.

When the user brings a photo of the real person, the photo is the character, as film-cast-design's
`references/own-photos.md` says: skip stage 2, and keep the photo's own style.

## 2. Their look

ASK with `picsart_asset_choose_characters`, with no `film`, `flow: "film"` and this one character: their @tag as `id`,
`name`, who they are as `role`, and the descriptor's lines as `story`. The card opens on the
ready-made characters, with the look you `suggested` picked, and keeps your lines on its story tab.
Then act on `character_chooser_feedback` as film-cast-design's The starting point says:
`story` keeps your draft. A `preset` with `saved` reuses that asset without compiling or spending; deliver the saved character and skip the quote and generation steps below.
For a `preset` with neither `saved` nor `changes`, quote the sheet’s credit cost, compile with `sheetModel`, and save under
the preset’s own name so the next pick reuses it. That `preset` and `person` pass their `reference` on unchanged with only the
`fromStory` paths added from your draft, and `describe` rewrites the draft from their words.
A `preset` with `changes` carries what the user wants changed in that look: apply it as
film-cast-design says, and save the result under the character's own name.
A `saved` pick is one of the user's own characters: deliver it as it is, or, with `changes`, make its
next version as film-cast-design says, and in stage 5 save it under its own `tag` and project folder
as its next `sheetVersion`, never as `v1`.
A `photo` is the user's own photo of the person: the sheet is made from it as step 2's photo case
says, with any `changes` applied to the outfit and voice.

## 3. The quote

1. Use picsart-video-rules's image default unless the user chose another model; check its inputs
   and supported ratios with `picsart_model_params`.
2. Compile the sheet with `picsart_film_compile_prompt`, `kind: "sheet"`, that model as `model`,
   and the descriptor in `reference`, with the outfit by item as `reference.outfit` (or
   `reference.useOutfitImage: true` for an uploaded outfit image): a sheet with neither is refused. The look is the Picsart canvas's style line:
   `look: { "customTone": "clean photoreal reference sheet — realistic materials, soft even light ~5500K" }`.
   With a photo, the photo's style is the style: add
   `"usePhoto": true, "customMedium": "the reference image's own medium, kept as it is"` to
   `reference`, and pass
   `look: { "customTone": "the exact art style of the reference image — its medium, rendering, linework, shading, palette and level of detail, with no realism added" }`.
   Put the supplied original photo URL in `verifyWith.request.imageUrls` and in the actual
   generation's `imageUrls`, including on replacements. `usePhoto` alone attaches no image.
   Never leave `look` out: a sheet with no style line is refused. Send the prompt and supported
   `aspectRatio` as returned, at the model's highest resolution. Send `negativePrompt` only
   when the model supports it.
3. `picsart_preflight` the call and quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says).

## 4. The sheet

Generate it with `picsart_generate` and follow the job. The take's own card shows the sheet and
takes the user's note on it, so it is the review: never show the sheet
a second time, which asks the same question twice. Where no card shows the take, show the sheet.
Then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) in one line whether to keep it as it is. Read a note on the take ("My note on the
finished take …"), or a change typed in the chat, as film-cast-design's After your check says: a
change is surgical, and a new picture is quoted on its own. A yes approves the sheet.

## 5. Save it

Cut the approved sheet into its four views, as film-cast-design's `references/views.md` says, and
look at each. Save with `picsart_asset_save`: `tag`, `assetType: "character"`, `name`,
`descriptor`, `sheetVersion: "v1"`, `voice: { "nonSpeaking": true }`, the whole sheet as
`portraitUrl`, the views as `referenceImages` (the close-up first), `status: "locked"`, and no
`projectFolderUid`. A new version of a saved character is saved the same way, from the revision: its revised `descriptor`, the approved
new sheet as `portraitUrl` and that sheet's new views as `referenceImages`, never the old ones. Five fields differ:
its own `name` (`saved.name`, never the name drafted in stage 1), its own `tag`, the `projectFolderUid` it was saved with (`saved.projectFolderUid`, left out when the answer has
none), the next `sheetVersion`, and its saved `voice` carried over instead of `nonSpeaking` (changed only by a
`voice` line). Also save `identityReferences` with the supplied originals (`[]` for an
entirely generated identity). It lands in their Assets under
`Assets/Library/Characters`, where Picsart's canvas finds it too. Read `locked`, never `saved`.

DELIVER the sheet's `downloadUrl` and say in one line where the character is kept. For an AI
influencer (the user said influencer, creator or posting, or named a platform), go on to stage 6 when
they were made from scratch, or offer their first post (stage 7) when they already have a channel.
For any other character, offer one next step in a sentence (a film with them, another outfit as a
new version), and do it only on a yes.

## 6. Their channel (new influencer)

An influencer made from scratch (from no photo of a real person, and with no channel the user named)
needs a face and a voice for their channel before the first post. Offer both in one line, and make
each only on a yes:

- **A profile picture.** A 1:1 head-and-shoulders portrait of the saved character, centred, on a
  plain background in their colours, with room around the head for the platforms' round crop. Make
  it as stage 7's steps 1 to 4 say (model, references, quote and SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), review), at 1:1.
- **A channel description.** Their display name, an @handle from their @tag, and a bio in the
  character's voice: who they are, what they post and one reason to follow. Write one bio for each
  platform the user named for them, within its limit: TikTok 80 characters, Instagram 150, Threads
  150, X 160, Bluesky 256, and YouTube's channel description up to 1,000. When they named none,
  ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which in the same line as the offer. Writing it spends nothing. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) in one line whether
  to keep it, and change it on a note.

Picsart does not set a profile picture or a bio on their accounts: give the picture's `downloadUrl`
and the texts ready to paste, and say in one line where each goes (the profile or channel settings
of each platform). A platform where they have no account yet: they create it first on its website,
in their usual browser, or in its app; the connect panel signs in, never signs up. Then offer their
first post (stage 7).

## 7. Their first post (influencer)

A post is one image or one short video of the character, in their world. Read what the user already
said; ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) only for what is open: what they are doing and where, a photo or a video, and the
platform, which sets the frame: 9:16 for TikTok, Reels and Shorts, 4:5 for an Instagram feed or
Threads photo, 16:9 or 1:1 for X, and the frame of their main platform for Bluesky.
A photo cannot go to YouTube, which takes one video; say so when they name YouTube for a photo.

1. Pick the model as picsart-video-rules says (its image default for a photo), and read
   `picsart_model_params` for its ratios and how many reference images it takes. For a video, pick
   one that takes a reference image.
2. Compile the post with `picsart_film_compile_prompt` as `kind: "still"` for a photo or a run for
   a video, with the saved character's descriptor and references; check it with
   `picsart_film_verify_prompt` and send the prompt verbatim. Attach the saved character in `imageUrls`: the `identityReferences`
   first, then the close-up and the full-body front view. A video starts from an approved photo of
   them as its first frame, made the same way.
3. `picsart_preflight` the call and quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). Generate with `picsart_generate` and
   follow the job.
4. The take's card is the review. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) in one line whether to keep it. A note is a change to
   this take, quoted on its own; a face that drifted from the sheet is regenerated with the same
   references, never accepted.
5. On a yes, the post is approved: give its `downloadUrl`, and write the caption in the
   character's voice: a hook line, one or two lines, a question for the comments, and 3 to 5
   hashtags, with a YouTube title for a video. Show it with the post.

## 8. Post it (influencer)

Once the user approved the post, offer posting once, in one line beside it, as the social-posting
skill says: the platforms it can go to and that nothing goes out until they press the preview's
button. On a yes, run that skill with the post's URL and the caption from stage 7. A no ends it;
offer the next post instead (another look, another place), and make it only on a yes.

## 9. Their next content (saved influencer)

When the user picks an influencer saved before (from their Assets, by name or @tag) and asks for content,
find them with `picsart_asset_list` and use their locked row (descriptor, views, `identityReferences`).
Never make a new sheet. ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the kind in one line only when it is open, with six choices: A photo or a
carousel, A short clip, Talking to camera, An ad, A story or a series, Something else. Offer only a
choice whose route is still in this section, named for what is left ("A story" with no series route).

A photo is made by stage 7 here. A carousel is too, as a feed post, never a Story, one picture each, its
count agreed before the quote: at most 10, or 4 for X or Bluesky; it is one post preview with every
picture in order and one caption. A short clip, one action in one place, is stage 7's video steps.
Talking to camera goes to `ai-presenter`, with their close-up reframed to the platform's frame as the
portrait. An ad goes to `movie-producer`, in its ad mode. A story goes to `movie-producer`, with them in
the cast. A series with episodes goes to `make-short-drama`, with them in the cast. Them in the user's
own video goes to the `recast` use case. A cartoon goes to `animated-story`. A comic goes to `make-comics`.

Hand over their @tag, saved character and platform, so the use case that takes over asks none of it
again. Every approved post or video is offered for posting once, as stage 8 says.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `ai-presenter`: `library/ai-presenter/GUIDE.md`
- `film-cast-design`: `library/film-cast-design/GUIDE.md`
- `social-posting`: `library/social-posting/GUIDE.md`
