---
name: make-comics
description: Turn a photo into a ComicMe creation - a comic, an illustrated tale, a video comic, a short reel, a quote video or an anime series - with the person in the photo as its hero, in a genre and art style they pick. Use for a comic from a photo, or the user as a comic hero.
metadata:
  title: Make comics
  short-description: Turn a photo into a comic, tale, video, reel or anime series
  argument-hint: '[the photo and the comic you want]'
  starter-prompt: Turn my photo into a ComicMe creation.
---

**Short commands.** When the first word of the user's message is exactly `/comic` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Make a comic from a photo

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "make-comics"`: the answer leads with what this job reads and names the rest in one line.

Read the `picsart-video-rules` skill first. One job: a photo of a person in; a ComicMe creation
out, with the person as its hero. ComicMe makes six things from a photo, each through its own
tool, and this use case covers them all: the user picks one and its settings on the setup console
(stage 1), then the photos, and every one is quoted before anything is charged. The stages below
are written for the comic book and apply to each of the others the same way, with that tool's
schema in place of `picsart_comic_create`'s (see "Each thing ComicMe makes" at the end). A poster
or a single picture is another use case: when the user wants one of those, start that use case
instead.

| Stage | Gate | Skills |
|---|---|---|
| 1. The setup, on the console | ASK | — |
| 2. The photos, as URLs | ASK | — |
| 3. The quote | SPEND | — |
| 4. Draw it | — | — |
| 5. Show it | SHOW | — |

## 1. The setup, on the console

A message asking to open Comic Setup again (the result panel's Open Comic Setup button sends one
after a creation) is this stage once more: open the console, with `heroImage` when the hero's photo
is already known, and treat its next lock as a new setup.

**`picsart_comic_setup` comes first**, before the photos and before a word of story. The console is
the ASK for everything at once, laid out as the Picsart app's menu: a story type (Series, Comic,
Fairy Tale or Aphorisms) and, under Comic or Fairy Tale, a format (Reel, Video or Book), which
together name the creation and its tool: a comic book (`picsart_comic_create`), a fairy-tale book
(`picsart_comic_create_tale`), a comic or fairy-tale video (`picsart_comic_create_video`, by its
`style`), a comic or fairy-tale reel (`picsart_comic_create_reel`, by its `style`), a series
(`picsart_comic_create_series`) or an aphorism (`picsart_comic_create_aphorism`), and that
creation's settings, every field the Picsart app asks: the two people's names (`heroName` and
`nemesisName`, `companionName` or `secondaryName`), for the comic the genre (`genre`), the art style
(`artStyle`), the tone (`tone`) and the premise (`premise`), with a `title` and a `plot` (`story` on
a reel) when the premise is Custom; for the others their own look the same way; for a series the
cast's names and roles one per line (`characterNames`, `characterDescriptions`), its episode count,
story idea (`storyIdea`), facts to keep true (`fixedFacts`), genres, one visual style (which carries
the audience, medium and anime style), a ready-made story type under the Realistic style, moods and
the launch (`firstEpisodeOnly`: the first episode alone, or the whole series); for an aphorism its
style and a ready-made quote or the user's own words (`text`, up to 120 characters); and on every
type but a reel the language, one of the app's 16 by its own name (`language`). A book or a video
starts at 3 pages and a reel runs 15 seconds, as the app fixes them: the lock carries those counts,
and more pages come from `picsart_comic_add_page` afterwards. It offers the values the app offers,
every one a value the tool's schema accepts, with the defaults chosen, so no value is written here. One panel, one lock: never a question in the chat for what the console asks. Read the
request before you open it (the `picsart-video-rules` skill's Asking): most say the hero and the
mood in one line ("make me a horror comic").

- Pass `creation` when the words name what to make ("make me a reel" is `reel-comic`, "a quote
  video" is `aphorism`), and what they decide as
  `suggested.selections` under the tool's own input names, one `suggested.why` line each: the
  genre the words name, a series' episode count when they said a number, its story idea when they
  told one, and the language (`language`, one of the app's 16 by its own name: "Español", "日本語";
  an English name such as "Spanish" lands on it too) they wrote in when it is not English. Pass
  only what the words decide; the console's defaults stand otherwise.
- Pass the hero's photo as `heroImage` when its URL is already known (stage 2), so the console
  shows it. Open the console in full screen where the host supports it.
- The console is the ASK. On `comic_setup_feedback` (`verdict: "locked"`), its `tool` is the one
  to call and its `selections` go to that tool unchanged, with `language` when present; its
  `estimatedCredits` is the cost the console showed next to the lock, for stage 3. That
  lock is the setup's lock; to change it later, open the console again with `current`: the locked
  values with the user's change applied, since the console seeds `current` over `suggested`.
- A "Custom" kind of story (`premise`, or a tale look's `talePremise`) means the user tells
  their own story, which the console asks for under the premise (a title and a plot). When the
  lock carries the plot, pass it on as it came; when it does not, the lock's reply says so: ask
  for the story then, in one question, and pass it under the inputs the reply names, which differ
  by tool and look: the comic's and video comic's `plot` with its `title`; a tale's `plot`; a video
  tale's `talePlot` and `taleTitle`; a reel's `story`. Any other kind of story needs none. Never ask
  for a story the user did not offer: a comic needs none, and only the series requires one, which
  the console collects.
- A narrated quote video, `picsart_comic_create_aphorism`, needs no photo: it is the console's
  Aphorisms type, where the user picks a ready-made quote (locked as its `text` and `author`) or
  writes their own (`text` alone; nobody is asked for an author), and it costs 45 credits, said
  before the yes. Offer it when the user
  asks for words on screen rather than themselves.

"Just make it" still opens the console: locking it is one tap, and it is where the defaults are
said (Asking, rule 6).

Where picsart-video-rules's `references/HOST.md` says the console is not served, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) what to make, then its settings, in
the chat instead, one question each, on `picsart_ask` where the host has no question tool of its
own: 2–4 of the schema's values with the default first, and one line on what each does. Derive
the tone from the genre or the user's words.

## 2. The photos, as URLs

After the lock, reuse a hero photo URL already returned by a Picsart tool in this conversation;
otherwise open `picsart_drive_upload_ask` (`accept: 'image'`) for it and any missing companion
photos. When opening the panel, say in its prompt that
a second person can join from a second photo: the friend of a comic or a video comic
(`friendImage`), the companion of a tale or a video tale (`companionImage`), the
`secondaryImage` of a reel. An anime series takes its cast in that one panel
(`characterImages`): the main role's photo first, then the secondary role's, then any other
character's, up to the schema's limit; the first is the protagonist. Ask for all of them in that
first panel, as the `picsart-video-rules` skill says under Asset URLs; the panel is the ASK, and
the URLs arrive with the user's next message.

Each goes in as an https URL a Picsart tool returned in this conversation, as those same rules
say (a link or an attachment with `picsart_drive_upload`, a photo in their Picsart Drive with
`picsart_drive_find`, which shows nothing); a file on disk,
where you can run shell commands, comes in with
`picsart_upload_local_files`, as its description says. The hero's URL is `heroImage`. One upload
serves the whole conversation.

## 3. The quote

The lock's `estimatedCredits` is the cost of this setup as the console showed it: the Picsart
price of one page, clip or episode times the count, the same price the tool charges when the job
starts. Quote the lock's `estimatedCredits`; when absent, use the selected creation's `price.credits`
from `picsart_comic_setup`, multiplied by the approved count. Then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says); no separate
preflight and no balance read are needed. Read `picsart_balance` only when a call is refused for
credits, to say what they have and what it needed. If neither source gives a price, say the amount is
unknown. A page or episode the tool could not make is not charged. When the result carries a link to top up, give it exactly as returned.

## 4. Draw it

One `picsart_comic_create` call (the lock's `tool`, for another creation), with every input from
stages 1 and 2. It answers with a job
receipt, not the comic: drawing takes a few minutes. Pass the receipt's `job` verbatim to
`picsart_job_status` until it reports the result, as the `picsart-video-rules` skill's Tools says.
While it
runs, say in one line that the pages are being drawn. Never call `picsart_comic_create` again while
its job runs: a second call draws and charges a second comic.

A FAILED job carries a user-facing `error`: give it, and offer another photo or fewer pages, which
is a new SPEND.

## 5. Show it

COMPLETED carries `result.pages`, each with its `page` number and `url`, the same pages in order
as image assets in `result.assets`, and `result.comicId`.
SHOW every page as a link, in order, with one line each on what it is: "the cover", "page 1".
Look at the cover as picsart-video-rules's `references/HOST.md` says under "Looking at an image", and say in one line what the
hero looks like in it. A number in `result.failedPages` is a page that could not be drawn: say so,
and that it was not charged.

Keep `result.comicId` in the project record: it names this comic in a later turn. Then offer one
next step in a sentence (another genre, more pages, a comic for the friend), and do it only on a
yes: it is a new SPEND.

## Each thing ComicMe makes

The console's lock names the tool. Each is a job like the comic's: the same stages, the same quote
before anything is charged, the same `picsart_job_status` polling with the receipt's `job`
verbatim, and never a second call while the job runs. The values and their defaults are in each
tool's own schema.

- **A tale**, an illustrated storybook: `picsart_comic_create_tale`, with a `setting`, `artStyle`,
  `tone`, `theme` and `premise` of its own and a `companionImage` for a second person; charged per
  page; its result carries `result.taleId`.
- **A video comic or a video tale**, drawn from the photo and narrated:
  `picsart_comic_create_video`, in the comic or tale `style`; charged per page; its result
  carries `result.url` and `result.videoId`.
- **A reel**, one short vertical clip of 15 seconds as the console fixes it (the tool's
  `durationSeconds` takes 4 to 15 in the chat): `picsart_comic_create_reel`, with the user's own
  `story` when they told one and a
  `secondaryImage` for a second person; charged once; its result carries `result.url` and
  `result.episodeId`.
- **A narrated quote video**, no photo needed: `picsart_comic_create_aphorism`, with the `text`
  (and a ready-made quote's `author`) as the console locked them; charged once, 45 credits; its result carries
  `result.url`.
- **An anime series** of several episodes from a story idea and the characters' photos, as many
  as the schema's `characterImages` allows: `picsart_comic_create_series`, with `storyIdea`,
  `characterImages` and `totalEpisodes`; charged
  per finished episode, and the job runs a long time; its result carries `result.episodes`,
  `result.fullVideoUrl` when there is one, and `result.seriesId`. Each episode is a fixed 15 seconds:
  there is no duration input, so a different episode length cannot be made — tell the user before
  starting if they asked for one, and say the length and the per-episode charge before the quote.
  Episode by episode instead, when the user wants to see one before the next: the same call with
  `firstEpisodeOnly: true` plans the arc and makes episode 1 alone, charged as one episode; then each
  **next episode** is `picsart_comic_continue_series` with `seriesId` and, when they said what happens,
  `episodeIdea`, charged as one episode: say that charge, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), every time; its result carries
  `result.url`, `result.episode` and `result.episodeId`. A refusal naming an unfinished episode means
  `picsart_comic_retry_episode` with that `episodeId` first, charged as one episode, so SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says) again. A
  series made with every episode at once has no next one. `picsart_comic_export_series` cuts the finished
  episodes into one video, free; `picsart_comic_replan_series` rewrites the episodes not yet made for
  the user's `reason`, free, and the finished ones stay.
- **A video of a comic or tale that already exists**: `picsart_comic_export_video` with the
  `comicId` or `taleId` kept in the project record; free; its result carries `result.url`.
- **A video comic or tale made again** from the same pages: `picsart_comic_regenerate_video` with
  the `videoId` kept in the project record; free, and the earlier video is replaced, so say so first.

Before SHOW, inspect a free `picsart_scene_contact_sheet` of the video at its opening, middle,
ending and any suspect transitions; name visible artefacts or garbled lettering with their
times, then show the link. A series is shown episode by episode.
To add a logo, an end card or music to it, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) in one sentence whether to hand the video to
animate-design, and do it only on a yes.

## Changing a book that exists

A comic or tale the user already has, named by the `comicId` or `taleId` in the project record, is
changed without drawing it again. Each change is a job like the comic's, polled the same way with
the receipt's `job`, and its result carries the whole book's `result.pages` again.

- **More pages**: `picsart_comic_add_page` with `pageCount`; each added page is charged at the
  comic's per-page price, so say the count and that charge, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says). `result.addedPages`
  names the new pages: SHOW those.
- **A page drawn again**: `picsart_comic_rewrite_page` with the `page` number (0 is the cover);
  charged as one page, and the old page is gone, so say both, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says).
- **A page removed**: `picsart_comic_delete_page` with the `page` number; free, and it cannot be
  undone, so ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) first, "Delete page 2? It can't be brought back." / "Keep it", and call it only on
  the first.

## When a call fails

- **The photo refused** ("URL refused", a local path): get a URL (stage 2), then call again.
- **A setting refused:** read the value from the tool's schema, correct it, and quote again.
- **The job is not found:** the receipt was changed on the way back. Give what you have, and offer
  to draw the comic again, which charges again.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

