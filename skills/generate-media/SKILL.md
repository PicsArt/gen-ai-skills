---
name: generate-media
description: Make an image, video (Firegoat), voice, sound or song, or edit a product photo's background, enhance, upscale or vectorize a picture, relight or upscale a video, outpaint, dub a recording into a new language, change the voice, copy a reference video's motion, camera move. Commands /firegoat, /product-background, /upscale-*, /camera-move, /voice-change, /motion-copy. Models, prices, credits, Drive. Load it first for unattended work or a spend limit. Not for a video ad or story (make-scripted-video) or a video dub (dub-video). Load it before calling any Picsart model, generation or image tool.
metadata:
  uses: film-shot-generation, sd25-pe, sd2-pe, music-scoring, anime-prompting, layered-design-craft, scene-building-basics
  optional: layered-design-craft, scene-building-basics
  title: Generate media
  short-description: Make or edit images, video, voice, sound and music
  argument-hint: '[what to make or edit]'
  starter-prompt: Make an image, a video or audio from my prompt.
---

**Short commands.** When the first word of the user's message is exactly `/product-background`, `/upscale-photo`, `/relight`, `/camera-move`, `/firegoat`, `/upscale-video`, `/outpaint`, `/voice-change`, `/song`, `/motion-copy` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Make or edit an image, a video or audio

When you read `picsart_scene_capabilities` or the recipe index (`picsart_scene_recipe` without `name`), pass `useCase: "generate-media"`: the answer leads with what this job reads and names the rest in one line.

Read picsart-video-rules first. One job: the user asks for one piece of media, or one edit of a picture,
and gets it with no failed call and no surprise charge. A whole video project is another use case:
when the user wants their footage cut, a screen recording turned into a video, a film, a video ad,
promo or commercial (make-scripted-video) or an animated design, start that use case instead.

Before acting on a stage, load the skills in its row that apply to this job, also when the work resumes there.

| Stage | Gate | Skills |
|---|---|---|
| 1. What to make, and from what | ASK | — |
| 2. The user's files, as URLs | — | — |
| 3. The model and its settings | ASK | film-shot-generation, sd2-pe, sd25-pe, music-scoring, anime-prompting, layered-design-craft, scene-building-basics |
| 4. The quote | SPEND | — |
| 5. Run it | — | film-shot-generation |
| 6. Show it | SHOW | — |

A question that makes nothing (which models there are, a model's settings, a price, the balance, a
Drive folder) skips the stages: answer it as **Questions that make nothing** says, and charge
nothing.

## 1. What to make, and from what

Read the request before you ask (picsart-video-rules's Asking). Most say all of it: the medium, the
subject, and any picture or clip to start from. Say back what follows from it in one line ("a 9:16
image for a story"). ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) only for what is open and changes the result: the medium when it is not
said, the frame when the destination does not set it, a voice or a song when "audio" is not said.

**A design with editable layers** (a poster, a flyer, an ad, a cover or a post whose words or parts
the user will change later) is made as the layered-design-craft skill says: load it, and it
replaces stages 3 to 6 for that job.

An edit names its tool by what it does to the picture:

| The user wants | Tool | Its input |
|---|---|---|
| The background removed, the subject cut out | `picsart_image_remove_bg` | `image` |
| The background replaced ("put it on a beach") | `picsart_image_change_bg` | `image`, and `prompt` for the new background |
| Sharper, cleaner or bigger | `picsart_image_enhance` | `image`; the model sets the size |
| A vector, an SVG | `picsart_image_vectorize` | `image` |

Each picks its own model. Before a vector of a photo, say once that photos vectorize poorly and
logos, icons and simple graphics well. Anything else is made with `picsart_generate`.

**A video relit** (a new light, another time of day, other weather) is an edit too, of a video the
user already has. Get the video's URL (stage 2), then open `picsart_media_choose_video_effect` with
it as `video`, and end the turn: the user picks a ready-made look there, or builds their own
lighting. Set `recommended` only when they named a look; never pick one for them. The answer
(`video_effect_choice`) names the look. After the quote (stage 4), apply it with
`picsart_media_apply_video_effect`, to the answer's `video` when it carries one: an `effect` id
goes in as `effect`, and `effect: "custom"` with a `lighting` URL goes in as `lighting` alone. The
relit video is a new copy at the same length, and the original stays as it was. A change no look
covers is a video made with `picsart_generate` from that video and a prompt.

**A change to a video or recording they have** is made with `picsart_generate` too, from their file
(stage 2), with the model its row names. Pick it by that id, never by its place in a list: a
catalog search sorts other models first. When the id is missing, run the row's
`picsart_model_catalog` search and take the row whose description does that job:

| The user wants | The model | Its search, if the id is missing | Its inputs |
|---|---|---|---|
| A video upscaled, sharper or bigger | `topaz-upscale-video`; `flux-video-upscale` for a clip of at most 20 s and 2K | `mode: "video"`, `purpose: "utility"`, `inputType: "v2v"`: an upscaler | `videoUrl` |
| A video outpainted to a new aspect ratio | `ltx-v2.3-outpaint`; `ltx-v2.3-reframe` for a ratio it does not list (`4:5`, `5:4`) | `mode: "video"`, `purpose: "edit"`, `inputType: "v2v"`: an outpaint; for `4:5` or `5:4`, `purpose: "utility"`: `ltx-v2.3-reframe` | `videoUrl` and `aspectRatio` (all `ltx-v2.3-reframe` takes); on `ltx-v2.3-outpaint` also `duration` from `picsart_media_probe` and a `prompt` for what fills the new edges |
| A picture outpainted to a new aspect ratio | the image model of stage 3 | — | the picture first in `imageUrls`, the new `aspectRatio`, and a prompt that keeps the picture as it is and extends it to the new edges |
| A speech recording (audio only) dubbed into another language | `eleven-dubbing` | `mode: "audio"`, `purpose: "edit"`, `inputType: "sts"`: a dubber | `audioUrl` (an audio file of the speech) and `language` (an ISO 639 code), in `extra` |
| The voice changed, the words and timing kept | `eleven-sts-v2` for English, `eleven-multilingual-sts-v2` otherwise | `mode: "audio"`, `purpose: "edit"`, `inputType: "sts"`: a voice changer | `audioUrl` (their voice recording) and a `voiceId` from `picsart_model_params`, in `extra` |
| Their video or footage turned into anime (restyled) | the video edit model the anime-prompting skill's route picks, read before this table's other rows | `mode: "video"`, `purpose: "edit"`, `inputType: "v2v"`, `acceptsVideo`: a restyle that takes a reference picture | `videoUrl` and the anime key frame in the field the chosen model declares for a reference picture (`imageUrls`, or `extra.startFrame` where the editor declares that instead), as the anime-prompting skill says |
| Their photo moving as a reference video moves | `kling-motion-control-v3`, or `kling-motion-control` | `mode: "video"`, `purpose: "utility"`, `inputType: "i2v"`: a motion transfer | the photo (a person, upper body in frame) in `imageUrls`, the reference as `videoUrl` |

A video to dub is the dub-video use case when dub-video is among your skills: load it and go on
there. Otherwise say that here you can dub only its sound: the result is a new audio track, not a
video, and the user puts it under their video themselves. Ask for the speech as an audio file
only once they want that. A recording dubbed here goes in as the audio; ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) the language only when they have not said it. A voice change takes an
audio file: when the user has only a video, say that it needs the speech as an audio file, and go
on when they give one.

Before any paid call for a motion copy, a dub, a voice change, or a Firegoat video from a frame or
reference with a real person's face or voice, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) once whether the person shown, or everyone who
speaks in the recording, is the user or agreed to it.
On a no, make nothing, and say in one line that it needs that person's agreement. This consent is
never assumed: in unattended pace, write it to `openDecisions` as `blocking` and stop before the paid call.

A file they bring stays as it was: the result is a new copy. After an outpaint, check that the
original part of the frame came back unchanged, and say so if it did not. A dub or a voice change
returns the new audio; give it as returned. Putting someone into a video of theirs, the place and
camera kept, is the recast use case, not a motion copy.

## 2. The user's files, as URLs

Every input is a URL: `image` on the edit tools, `imageUrls` and `videoUrl` on `picsart_generate`, and a model's `audioUrl` in `extra`.
A URL a Picsart tool returned in this conversation is passed as it is, except a HEIC photo's (picsart-video-rules's Asset URLs).
Otherwise:

- **A file on disk, and you can run shell commands:** call `picsart_upload_local_files` with each
  file's `name` and `bytes`, run each command it returns with the path in place of `{path}`, and
  read the URL from what the command prints, where the tool's description says it is. The copy is
  temporary: to keep the file, save it with `picsart_drive_upload` (`url`, `name`).
- **A file you cannot reach:** call `picsart_drive_upload_ask` and end the turn. The URL arrives with
  the user's next message.
- **An attachment the host hands you as a file object** (`download_url`, `file_id`): pass it as
  `file` to `picsart_drive_upload`, and use the `url` in its result.
- **A file in their Picsart Drive:** find it as **Their Drive** says, and use its `url`, never its
  `downloadUrl`.

Upload a file once, and reuse its URL for the rest of the conversation. Never pass a local path to
a tool: when one is refused (`local_source_not_supported`, "Only https:// URLs or data: URIs"),
get a URL as above and call again.

## 3. The model and its settings

An edit skips this stage. For `picsart_generate`:

1. **The model.** When the user named one, use it. When they want to pick,
   ASK with `picsart_model_choose` where the host draws it, otherwise in text as picsart-video-rules's
   `references/HOST.md` says: three candidates from `picsart_model_catalog` (`concise: false`), each with what it is best
   for here, one marked recommended. When they want to look through all of them, open
   `picsart_model_show` with the `mode` and `purpose: "generate"` (`"edit"` or `"utility"` for a
   change to a file they bring, as its row in stage 1 says). Otherwise choose it yourself:
   - a change to a video or recording they have: the model its row in stage 1 names, by its id;
   - an image: `gpt-image-2.6-sunburst`, as picsart-video-rules's Image generation and supplied
     photos says. Use a supported generation ratio and frame/crop to a wider canvas; never
     silently switch models. Its `quality` is `max`, `xhigh`, `high`, `medium` or `low`,
     `complexity` is `high`, `medium` or `low`, and `resolution` is `1K`, `2K` or `4K`.
     It takes up to 16 `imageUrls` and ratios `1:1`, `3:2`, `2:3`, `16:9`, `9:16`, `4:3`,
     `3:4` and `auto`. Recheck the live schema; send neither `reasoningEffort` nor `negativePrompt`;
   - anything else: `picsart_model_catalog` with the `mode`, `purpose: "generate"`, the
     `inputType` (`t2v` or `i2v` for a video, `tts` for a voice line, `sfx` for a sound, `music`
     for a song, `v2a` for music written to a video) and `acceptsImage` or `acceptsVideo` when
     the user brought one. Take the first row that holds the frame, the length and the inputs the
     request needs, and its sound when the video should be heard (picsart-video-rules, SPEND rule 9). Music for a video they give (an ad, a montage, a reel) follows the
     music-scoring skill: music models differ in how they hold a length.

   **Someone sings in the video** (a music video, a character singing the user's song): before you
   offer a plan, a price or a model, read the Singing section of the film-shot-generation skill. The
   video model must be given the song. One singing close-up comes before the other shots: SHOW it,
   then ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) whether the singing convinces.

   A video's model is offered once, with cheaper ones beside it, where the host says to, as
   film-shot-generation's `references/credit-offer.md` says.
2. **Its settings.** For anything beyond `prompt`, read `picsart_model_params` for that model,
   and set only the settings it lists, with values it allows. A model's own settings, such as a
   start frame or a voice, go in `extra`. Correct a value whose meaning is clear without asking
   (`"1920x1080"` is `aspectRatio: "16:9"`); ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) when two readings give different results.
   Never take a setting from a model with a similar name. A start or end frame goes first in
   `imageUrls`, and the prompt names it: "IMAGE 1 - START FRAME". On a Seedance model (`seedance-…`), read
   the film-shot-generation skill's Seedance reference first: it says when a frame may use the
   model's own start frame field instead, and how its edit and extend prompts are written. Then
   write the prompt with the `sd25-pe` skill (Seedance 2.5) or `sd2-pe` (Seedance 2.0).
   An anime look (an anime image or video, or their photo or footage turned into anime) is
   prompted as the anime-prompting skill says, and its key frame goes in the input that skill
   names (the exact start frame field when the clip must open on the approved frame, otherwise a
   reference); a key frame the
   user asks for there comes before the draft take of stage 3 below.

   For an image depicting a person or prop, use the compiler's matching reference kind; for a
   scene image use `kind: "still"`, and follow SPEND rule 9's verification.
3. **A new video** (not a change to one they have) is drafted and prompted as picsart-video-rules's SPEND says (rules 5, 8 and 9): first
   as one draft take at the cheapest setting, with no stills before it, and every prompt compiled and
   verified, as the film-shot-generation skill says under Key frames and Compile and verify.

## 4. The quote

Every generation and every edit charges credits. Quote it, then SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says), as picsart-video-rules's SPEND
says. `picsart_preflight` takes the model and the planned `picsart_generate` inputs as `params`,
`prompt` included: it checks them against the model and estimates the price. Fix everything it
reports before you quote, except a file you do not have: leave it out, never invent a link.
`credits: null` means the price is not known, never that it is free. The edit tools give no quote
of their own: to price one, preflight the model id you will pass as its `model` (the default may
pick a different model). If that gives no number, say it charges credits and the amount is not
known in advance. A relight takes no `model` and gives no quote either: say the same of it.

**Where a credit go-ahead is typed in the chat, never answered on a panel, ask it with
`picsart_model_confirm_run`** when it is listed and the quote is one `picsart_generate` call with a known price:
pass its `model` and `params` (every setting, `count` or `items` for several, and `standalone: true` when it is all
the user asked for). Its Generate button carries the price, so ask nothing in text, add at most one line on a
warning or on the final's price beside a draft's, and end the turn. The press is the yes and has already started the
run: on `generate_confirm_feedback` with `status: "started"`, never call `picsart_generate` for it and never ask
again; the card shows the progress and the result, so skip stage 5 and do not show it again. `submitting` means wait.
A yes typed in the chat, with no such answer, counts as before: call `picsart_generate` yourself. The card replaces a
question, never adds one: when a spend limit covers the call, or the user picked a model with its price, call
`picsart_generate` at once. An edit tool, a price that is not known, or a card that fails to open is asked in chat.

Never read `picsart_balance` before a charged call: it shows a balance card each time. When a call
is refused for credits, read it once, say by how much the balance is short, and offer what
costs less: fewer outputs (`count`), a lower resolution or a shorter length, or a model that costs less or
nothing. When the result carries a link to top up, give it exactly as returned.

## 5. Run it

- Several outputs of one prompt are `count` on one call; several different prompts
  are `items` on one call, on different models too where an entry takes its own `model`
  (picsart-video-rules's SPEND, rule 4). Never loop calls: each call draws its own
  progress card.
- A generation answers with a job. Follow it with `picsart_job_status`, passing the job and the
  `model`, and wait on it as picsart-video-rules's Tools says. With `count` or `items` the top-level `job` is only the first: pass
  each handle in `jobs` (an `items` entry's are in its own `jobs`) as `job`, one call each. Where
  the host draws widgets, the generation's card follows its jobs and posts the results back, so
  never ask the user to wait. Never send a generation again because it seems slow or the host
  timed out: it has usually finished and charged. Check the job, and for an `async: false` call
  look in their Drive first.
- A result belongs to their Drive only when it says so (`drive`). With `folderUid`, a sync result
  is filed there before it returns (`drive.uid`); an async one is filed there by its card, which
  reports each `driveUrl`. Without a card, check each completed job: `drive.filed: true` means it
  is already saved; otherwise save only outputs absent from `drive.filedOutputs` with
  `picsart_drive_upload`. Check each `batch` row the same way.

## 6. Show it

SHOW each result, with one line on what it is: what was made, not how. Then offer one next step in
a sentence (another take, a different frame, an edit), posting it first where picsart-video-rules'
DELIVER says, and do it only on a yes.

## Questions that make nothing

All of these are free. Answer in a few lines; never paste a whole list or table.

- **Which models there are:** open `picsart_model_show` with the `mode` they asked about, so they
  can look through them. When you only need the list yourself, read `picsart_model_catalog`
  instead.
- **What a model can do:** read `picsart_model_params` and say the gist: what it takes and its
  limits.
- **What something would cost:** `picsart_preflight` for the price. Give it, and make nothing
  until they say yes (stage 4). Add the balance only when they ask for it too.
- **Their balance:** `picsart_balance`. Give it exactly as returned.
- **Their Drive:** `picsart_drive_list` with no `folderUid` lists the top level. To open a folder,
  read its `uid` from `folders` in that result and pass it as `folderUid`, with `type` to keep one
  kind of file: `folderUid` takes a uid, never a folder name.
- **A file or folder they name:** `picsart_drive_find` finds it and shows nothing, and reads what
  a folder holds with its `uid` as `folderUid`; open the Drive browser (`picsart_drive_list`) only
  when they ask to browse.

## When a call fails

- **Not enough credits:** read `picsart_balance`, give the balance and what the call needed, and
  offer what costs less (stage 4). Never call it again until the user says they are ready.
- **Not signed in:** making and editing need a signed-in Picsart account. Say so in one line and
  stop; the host asks them to sign in. Never retry.
- **A setting refused** ("Invalid parameter", "Unsupported value", a length past the model's
  limit): read `picsart_model_params`, correct the value, and quote again if the price changed.
  Never send the same settings again.
- **The model is not found:** find its id with `picsart_model_catalog` (`provider` with the part of
  the name you have), then call again with the id it lists.
- **A local path or a file refused:** get a URL (stage 2), then call again.
- **The model is busy or the service errors:** say it is busy right now, and offer to try again
  in a moment or with another model. Never loop the retry yourself.
- **A link from earlier stopped working:** find the file in their Drive (`picsart_drive_find`),
  or offer to make it again.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `anime-prompting`: `library/anime-prompting/GUIDE.md`
- `film-shot-generation`: `library/film-shot-generation/GUIDE.md`
- `layered-design-craft`: `library/layered-design-craft/GUIDE.md`
- `music-scoring`: `library/music-scoring/GUIDE.md`
- `scene-building-basics`: `library/scene-building-basics/GUIDE.md`
- `sd2-pe`: `library/sd2-pe/GUIDE.md`
- `sd25-pe`: `library/sd25-pe/GUIDE.md`
