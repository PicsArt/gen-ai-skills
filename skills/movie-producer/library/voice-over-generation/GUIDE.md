---
name: voice-over-generation
description: Generate a voice-over from written lines - one voice line per script line in one voice, as one batch, the words alone (a character's line also opens with an emotion tag) with pace and energy in the model's own fields, names spelled as they sound, and every line's real length probed before anything is timed to it. Use when a video needs a generated voice, with a presenter on screen or with no face at all. Commands /voiceover.
---

**Short commands.** When the first word of the user's message is exactly `/voiceover` (with the slash, or bare as a label: "repost this to TikTok" is no command), read [COMMANDS.md](COMMANDS.md) first and start from that command's preset. Match the whole name: `/clips` is not `/clipper`.

# Voice-over

A voice line is a generated clip of one line of the script. The lines are written by whoever needs
them (a presenter's script, a step's narration); this is how they become audio that the picture
can be timed to.

- **Voice.** One voice line per script line, in the same voice, generated with `picsart_generate`
  as one batch (picsart-video-rules, SPEND). Pick the voice model with `picsart_model_catalog`, and read
  its voices and inputs with `picsart_model_params`.
- **A line spoken on camera may need no voice line.** When a video model generates it with the
  picture (ai-presenter's native route, a film's takes), the clip's own audio is the line; voice it
  here only on the fallback route. A clip that already speaks a line off
  camera (ai-presenter's native route, a film's `voice-over` and `pov` lines in its takes) needs no
  voice line either; elsewhere, narration with no face on screen gets a voice line here.
- **A child character gets a child's voice, or the user is told.** List the speech model's voices with
  `picsart_model_params` and `voices: { query, limit }` (ElevenLabs): search `child`, then `kids`,
  `cartoon` and `cute`, and read the descriptions and tags. Voices in the kids or animation category come first; pick
  from the top results by description, not by position. Send the voice's `id` as `voiceId` and say which voice was
  picked by name; its `previewUrl` lets the user hear it. When the platform refuses a voice request as content
  involving minors, stop: never reword it to get past the refusal. When no listed voice reads as a child's, the
  user is told plainly: "no child voice available, using a young adult voice".
- **Never a voice named after a real person.** Some speech models list voices whose name or `id` is a
  celebrity's (a singer, an actor). Skip those, even when the description fits best, and pick from the
  rest by description.
- **Character lines: `eleven-v3`, one emotion tag per line.** A character's dialogue is spoken on `eleven-v3`, each
  line opening with a tag for the mood the acting shows at that beat (`[sad]`, `[excited]`, `[whispering]`), and every
  line of that character keeps the same voice `id`. `eleven-v4-turbo` is for plain narration. The tag is the one thing
  besides the words that goes in the text.
- **The rest of the line is only the words.** Energy and pace go in the model's own fields, as
  `picsart_model_params` names them, never typed into the text. Spell an unusual name the way it
  sounds in the line you send, and keep its written spelling for the captions and the text on
  screen. Pass a language as its two-letter code (`en`), never a region code, unless the model's
  fields list that exact value.
- **Transcription and captions.** Pass the original written script as `text` to
  `picsart_media_transcribe` only when the speech follows it and it fits within 800 JSON-encoded
  UTF-8 bytes, including quotes and escapes. For a longer script, pass only the bounded spoken
  line that matches the clip, or omit `text`. Keep brand and name spellings (Picsart, for example)
  in captions rather than phonetic generation spellings. When the words differ, omit `text` and
  keep recognized words and measured times, correcting only spelling. Script alignment may
  return estimated times; never call those measured (spoken-captions).
- **Length.** Speech runs at about three words a second, so a 4 s step holds about twelve words.
  Probe every voice line's real length with `picsart_media_probe` before anything is timed to
  it. When a line is longer than the time it has, a picture that can grow (a built scene, a still,
  a screen step) holds until the line ends and you say so; the line is never cut. Only when the
  picture's length is fixed (a generated take, a length the user set, such as a 30 s ad) is the
  line shortened, and only that line is generated again.
- **A failed batch gets one retry, inside what the user approved.** When the voice batch (or some of its lines) fails
  because the speech model itself errors (a server error, not a refusal), take the next speech models
  `picsart_model_catalog` lists, with a voice of the same kind from each model's own voices (`picsart_model_params`),
  and quote the whole retry on each: the failed lines plus any lines of the same character that must be made again. A
  yes covers what was quoted, once (picsart-video-rules, SPEND rule 3), so a retry on another model is a new run and
  needs a new yes, whether or not the first attempt charged. The one exception is a spend limit the user stated in
  words: then switch automatically to the first model whose whole-retry quote is no higher than that limit minus
  everything already spent on this request (the lines that succeeded included, and a charge counted unless the tool says
  it was not made), generate the complete quoted set once, keep the lines that worked for the characters the failure did not touch, and say it in one line ("ElevenLabs
  failed, so these lines were made on <model>, within your limit"). Otherwise SPEND (the question itself carries the quote, whatever form asks it: the amount in the unit the quote gives (credits, or US dollars for an API balance) ("About 40 credits. Go ahead?"), with no balance read before it, or, where no amount is known in advance, that it charges and that the amount is not known ("This charges; the amount is not known in advance. Go ahead?"), since a quote only in the text before a question may be folded away or covered; one quote and one ask per stage (the cast, the takes, the matte), never the whole job before its first stage, so one yes covers the stage as quoted (a higher requote asks again); a cap you propose is worded as yours ("I suggest a cap of N"), never as the user's limit; the options, the same on every question surface: for a quote in credits, "Yes, go ahead" / "Yes, up to N credits for this stage" / "No", N being the stage total; for a quote in US dollars, or none, "Yes, go ahead" / "No" alone, never the credit-limit option, and no credit spend limit covers that call, since no credit limit can be checked against it; get the yes with the question tool `references/HOST.md` puts first for your host, where it names one, with those options; otherwise, on ChatGPT and Codex as plain chat text, the question and those options numbered in one message, answered by the user's typed reply, never with `picsart_ask` or a choice tool, since ChatGPT takes no answer an app sends for the user as consent to spend; with those options on any other host with its own question tool, such as AskUserQuestion, else `picsart_ask`, found as picsart-video-rules says; never as a typed question unless both fail; only then those options numbered in one message; unless a spend limit the user stated covers it: N credits or an explicit no-limit ("as much as needed"), never inferred from words like "go ahead". Off ChatGPT and Codex, a yes on a `picsart_ask` panel to the quote it carries is the user's own yes: "Answer: Yes, go ahead", "Answer: Yes, up to N credits for this stage", or a model option the panel offered with its price, or with its charge said to be unknown until it runs, which approves that option's quote or disclosed charge; call the charged tool in that same turn and never ask for it again in chat. On ChatGPT and Codex the user's typed yes approves it the same way. "No", or any other answer, is not a yes: nothing is charged, and no spend limit overrides it. Within it, ask nothing: quote it in one line ("About 8 credits; 12 of 20 left after this"), call it, then say what it spent and what remains, keeping a running total that includes failed calls, and stop to ask before the first call that would cross it: a limit you proposed is a working budget, so ask to extend it with what is spent and what the rest costs, from the quotes and running total in this conversation, no file needed; a cap in the user's own words is firm: even when nothing fits inside it, ask the way the quote was asked (what fits, if anything / raise the cap / stop), never a typed list where a question tool asked it. A money amount is asked once to restate it in credits; in unattended pace, never ask: call only with a consent or a stated spend limit already recorded, otherwise write the quote to pendingSpends and stop, as picsart-video-rules says): ask once with the cheapest
  quote and its price, and generate nothing until the user agrees. Never mix two models inside one character's lines: a character with a failed line has all of its lines made again on the new model, in that one quoted set and never twice.
  Ask the user too when the
  retry fails. A refusal for content, a credit error or a bad input is not a model error and is not retried this way.
- **A `422 invalid_text` is the provider's content filter on that one line.** Reword only that line (a mnemonic or a blunt
  phrase is the usual cause), say so to the user in one line with the new wording, and keep every other line as it is.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `ai-presenter`: `../../../edit-footage/library/ai-presenter/GUIDE.md`
- `spoken-captions`: `../../../animated-explainer/library/spoken-captions/GUIDE.md`
