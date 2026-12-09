---
name: make-scripted-video
description: Make a video ad, or any short video that tells a story or follows a script, in any genre or style - script and price, then a draft. Not for a film or movie (movie-producer), a series (make-short-drama) or a single-moment clip (generate-media).
metadata:
  uses: film-story-writing, film-cast-design, film-shot-generation, film-cutting, film-finishing, background-music, scene-building-basics, quality-review, sd25-pe, sd2-pe, anime-prompting
  optional: anime-prompting
  title: Make an ad or scripted short
  short-description: An ad or short scripted video, script and price first
  argument-hint: '[what the ad or clip is about]'
  starter-prompt: Make a video ad for my product.
argument-hint: '[what the ad or clip is about]'
---

# An ad or a short scripted video

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "make-scripted-video"`: the answer leads with what this job reads and names the rest in one line.

Read picsart-video-rules first. One job: a short scripted video from generated footage, an ad or any
other short that is not a film, where the user sees the script with its price, any cast choice with its own quote, and
then the video. Camera, shot and finishing craft choices are yours and are recorded.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.
`(anime)` applies only when the look is anime.

| Stage | Gate | Skills |
|---|---|---|
| 1. The script and its price | ASK, SPEND | film-story-writing, film-shot-generation, sd2-pe, sd25-pe, anime-prompting (anime) |
| 2. Cast, places and props | SPEND, ASK | film-cast-design, film-shot-generation, scene-building-basics |
| 3. The draft | SPEND, REVIEW | film-shot-generation, film-cutting, scene-building-basics, quality-review |
| 4. Finish and deliver | SPEND, DELIVER | film-finishing, background-music |

## Before you start

**Route first.** Where your instructions name this use case as your home, a chat's first request is made in this use case, whatever it names: the user opened the chat from this use case's own entry. The rows that turn a request away are for later requests; a saved project record resumes where its row says, first request or not.

| The user brings | Route |
|---|---|
| An ad: a "video ad", promo or commercial from generated footage, one shot or several, with a story or characters or not | This use case, from stage 1 |
| Any other short video that tells a story or follows a script, whatever its genre or style, with the user's photo in it or not, when the user does not call it a film or a series | This use case, from stage 1, even when it is one clip. It has no product or offer: its script's hook is the user's own moment |
| A film or a movie: what the user asks for is itself one, with or without a story yet. A movie trailer, a movie character or a film style asks for a trailer, a character or a style, not a film | Not this use case: start movie-producer, whose first call is the look console |
| A drama series, a pilot or an episode | Not this use case: start make-short-drama |
| An animated ad from a logo, product photos or a design | Not this use case: start animate-design |
| A picture, a voice, a sound or a song, or a picture or a clip to enhance, upscale, relight or dub, with no video to script | Not this use case: start generate-media |
| The user's own footage to cut into a video, one clip or several | Not this use case: start edit-footage |
| An ad or clip already under way (a project record with `mode: "ad"`) | Resume: read the record, say where it stands, continue at its stage. The record's `stage` is movie-producer's number (3 the script, 5 the cast, 6 and 7 the draft, 8 and 9 the finish), not a row of the table above |

**The production stages are movie-producer's.** Load movie-producer for its stages 5 to 9, its
gates, its project record and its references, and run them as written with the replacements below.
Its "Before you start" and its stages 1, 2 and 4 do not run here: there is no look console, no model
board and no shot-list board in this use case.

## How it runs

- **No boards for the craft.** No `picsart_film_setup`, no `picsart_model_choose` and no
  `picsart_film_shotlist`, even where film-story-writing names them, and no camera, lens or shot
  question. Choose the look and the frame
  yourself (9:16 unless the user named another, the runtime they said, otherwise 15 to 30 s), and
  the model: the first candidate in movie-producer's stage 3 table whose params hold the ad's frame and runs,
  unless the user named one. Where the host makes the credit offer, it goes under the script, as
  film-shot-generation's `references/credit-offer.md` says.
- **The script is the one question about the ad.** Write a short script with film-story-writing: the hook in its
  first 2 s, the product or offer the brief names, one ending. Plan the shot cards and pack the runs
  yourself with film-story-writing and film-shot-generation, and keep them in the record; the user
  sees the script, not the shots. Show the script in plain chat with the draft's price and the
  supported finish route beside it (`picsart_preflight`), naming its resolution and whether it
  finalizes the same take, upscales it or generates a new take; do not substitute a lower-resolution
  fresh-generation quote for draft finalization: the script's yes is the draft's SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says).
- **Cast as movie-producer's stage 5 says.** Every person, mascot and product the story handles gets its locked
  pictures, faces included, exactly as that stage and film-cast-design say; a background figure nobody
  handles gets none, as film-cast-design says. A place in 2 or more runs, or whose scene cuts between
  walls, gets its wide and room map. Each is quoted under its own SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) and locked before the
  draft. No key frames, scene pictures, storyboard or
  animatic unless the user asks; the only animatic question is rule 8's, for an ad over 30 s where
  one pays off.
- **Straight to a cheap draft, then the finish on a yes.** Shoot every run as a draft (movie-producer's stage 6),
  every prompt still compiled and verified (picsart-video-rules's SPEND rule 9), cut it (its stage 7),
  and REVIEW the draft cut. The final resolution is a new SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), asked only on the user's yes to
  the draft, as picsart-video-rules's SPEND rule 5 says.
- **Finishing is yours too.** In movie-producer's stage 8, pick the colour look yourself and record it, never asked.
  Draft the music brief as the background-music skill says and put its price on the finish's
  SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote and the balance give (credits, or US dollars for an API balance) and what is left after ("About 40 credits, 120 left after this. Go ahead?"), or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this task" / "No"; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, with those options, on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". A yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this task", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) line as an option the user can take or leave, never its own ASK.
- **Gates read the record.** Set `mode: "ad"` in the project record, so a resume stays in this
  use case. A stages.md line about a board this path skips is met by the choice recorded in its place:
  write "chosen in ad mode" beside it.
