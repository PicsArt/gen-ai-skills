---
name: anime-prompting
description: Prompt image and video models for an anime look - a style key frame approved first and reused, the style named as a drawing treatment (never a studio or an artist), a fixed character line, the route for a person talking to camera (restyle the footage, or animate the key frame on its voice), and every generated frame kept free of text, captions, signs and logos. Use when the user asks for an anime image or video, or to turn their photo or footage into anime.
metadata:
  category: authoring
  version: '1.0'
---

# Anime prompting

An anime look is a set of drawing choices held in every frame: how the lines are drawn, how the
colour is filled and shaded, and how much the background is painted. Name those choices; never
name a studio, a director, an artist or a show. A name copies someone's work and drifts with each
model; a described treatment travels to every model the same way.

## No text in a generated frame

Never ask for text, captions, subtitles, signs, labels, logos, watermarks, speech bubbles or
sound-effect lettering in a generated picture, and say in every prompt that there is none. Models
draw letters badly, anime prompts invite stray lettering, and text in the picture cannot be taken
out afterwards. When the user wants words in it (a shop name on a sign, a title), they go on
afterwards as an edit layer over the finished picture or video, and only when the user asks for
them: generate the sign or surface blank, then add the words as a text layer.

- Write it as what the picture holds: "the picture holds no text, letters, logos or watermarks
  anywhere; the walls and the microphone are plain and unlabeled". Name the blank surfaces where
  lettering would go (walls, screens, mugs, shirts, signboards).
- Where the model has a negative prompt (`negativePrompt` in `picsart_model_params`), add: text,
  subtitles, captions, letters, words, kanji, katakana, logo, watermark, signature, speech bubble,
  sound-effect lettering. A model without one gets the positive line only: a "no X" phrase on such
  a model can draw X.
- Never write "manga", "comic", "poster", "title card" or "cover" in a prompt for a picture
  without text: those words bring lettering with them. Write "2D animation" or "anime frame".
- A source with burned-in captions or a logo (most social videos) is cleaned in the key frame
  first: its prompt says to remove every caption and all lettering. The restyle prompt then says
  the captions are removed too. Check that they are gone; a model that keeps them redraws them as
  garbled letters.
- Check every result for lettering before the user judges it (Check before you show it).
  Generate every anime picture and clip with `technical: true` and asynchronously (never
  `async: false`, whose result shows at once), key frames, drafts and a standalone image alike, so the progress card does not show it before that check, then SHOW
  the ones that pass. A paid take that fails the check is still reported: name it, what it cost
  and what failed, and never leave it unmentioned. Where generation goes through a plan whose
  result card shows the take before you can check it (`technical` does not apply there), check
  it next, before you present or reuse it, and name any lettering found.

## The look is the user's choice

"Anime" means different looks to different people. Unless the user named one, ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which look
before the first paid call: offer four looks from the looks table below (modern TV anime marked
recommended, 1990s cel anime, painted anime film, pastel anime), each in one line of what it
looks like; early digital anime is taken when the user names it. Four options fit every host's
question card, `picsart_ask` and its text fallback alike. For a video, put a second question
in the same call's `next`, not among the look options: whether to see the look on a key frame
before any video ("Key frame first (recommended)" or "Straight to video"); the key frame is a
still the user asks for, so picsart-video-rules's SPEND rule 8 allows it. Their answer sets the
style line for the whole job. When they cannot say which look and chose "Key frame first" (or
asked for an image), offer to draft one key frame per look with `items` (one prompt each, its
own style line) and let them pick by eye; after "Straight to video", keep the look they picked,
take the recommended one only when they left the look open, and buy no stills.

After "Straight to video" there is no key frame. With no photo, footage or voice recording, the clip is generated
from the prompt alone on a text-to-video model (`inputType: "t2v"`): the subject and place, the
chosen look's style line, the face design and the no-text line. With the user's photo, or a
frontal frame of their footage, that picture goes in as a reference (`imageUrls`), never as an
exact start frame (`extra.startFrame`): an exact start frame opens the clip on the unstyled photo,
with any logo or lettering it holds. A model whose `imageUrls` is its start image (as
`picsart_model_params` describes it) counts as an exact start frame: pick one that takes the
picture as a reference. A voice recording alone goes in as the model's audio reference, on a
model that takes one with no picture. Every route below then reads "key frame" as that reference.

## The key frame comes first

When the user chose "Key frame first", the job starts from one approved still, the style key
frame, and every later call takes it as a reference.

1. Take the frame to restyle: a still of the user's footage where the face is frontal, the mouth
   mid-word and the eyes open, or the user's photo. Upload it as picsart-video-rules says. With
   no picture or footage (an anime image or clip from a prompt), the key frame is generated from
   the brief on an image model: the subject and place, then the lines below.
2. From a picture, restyle it on an image model that takes one: "Redraw this photo as one frame
   of {the chosen look}, fully stylised, not a realistic redraw. Keep the same person, pose,
   framing and expression", then the face design, the character line, the chosen look's style
   line and the no-text line. Draft two (`count: 2`) and show them beside the source frame, then
   ASK (with the question tool `references/HOST.md` puts first for your host, where it names one; otherwise, for any closed choice, a multi-select included, so the options are buttons the user taps, the recommended one first: options that are pictures with `picsart_ask` on every host that has it (never takes a generation just made whose card offers the pick), found as picsart-video-rules says, so each picture shows beside its choice, and where its card cannot be shown or the call errors, with the host's own choice tool when it holds every option in one question (request_user_input takes at most three, AskUserQuestion four), each picture linked in the text before it, otherwise one numbered list that links every picture; any other choice on ChatGPT and Codex first with `picsart_ask`, found as picsart-video-rules says, then their own choice tool, such as request_user_input; on any other host with its own question tool, such as AskUserQuestion, then `picsart_ask`; only where all fail, the options numbered in one message; in unattended pace, never ask: write it to the project record's openDecisions with the answer you assumed, as picsart-video-rules says) which one, or what to change. No video is generated while a key frame waits for the
   user's approval: a frame costs a fraction of a video, and every video copies its look.
3. Keep the picked frame's URL for every call that follows, in the input the chosen model
   declares for it in `picsart_model_params`. An approved key frame the clip must open on goes in
   the model's exact start frame field (`extra.startFrame` on Seedance 2.5, with
   `aspectRatio: "adaptive"`, when the call has no other reference media); otherwise it goes in
   `imageUrls` as a reference. A video edit model takes it in the field it declares for one
   (`imageUrls`, or `extra.startFrame` where the editor declares that instead).

A photo redrawn with only "anime" and a line-and-shading style keeps its real proportions and
reads as a comic-book redraw, not anime. Name the anime face design every time: large eyes with
layered highlights, the nose a small tick of shadow, a small simple mouth, a soft pointed chin,
and hair drawn as clumps with sharp tips, one hard shadow shape and one shine band.

A film with several characters or places gives each one its own approved frame the same way.

Inside a film or a series (movie-producer, make-short-drama) the use case's own look step is the
only look approval: the chosen anime treatment is its style, no separate look question or key
frame is asked, and its cast references compile with the treatment as `reference.customMedium` in
`picsart_film_compile_prompt`, so the sheets are drawn in it rather than live action. This
skill's prompt lines and lettering check still apply to every still and shot it makes, except its
internal room maps, whose wall labels stay. On a scene picture or animatic panel whose model takes a
negative prompt, drop the compiler's medium words (cartoon, anime, illustration, painting) from it
and keep its lettering words.

## The prompt, in four lines

1. **What stays.** The person, framing, head moves, blinks and mouth on every word, timing; "the
   camera stays still" when it does.
2. **The character line.** Hair, eyes, face marks, clothes with their colours, props: written once
   and repeated word for word in every prompt for that character. A seed does not hold a face; the
   line and the key frame do.
3. **The style line.** One treatment from the table below, at most two anchors, then the
   background ("a simple painted background, less detailed than the character").
4. **The no-text line.**

Leave out what pulls toward a 3D or photographic render: "cinematic lighting", "4K", "render",
"volumetric light", "ray tracing", "skin pores", "photorealistic". On a model with a negative
prompt, add: 3D render, CGI, photorealistic skin, glossy plastic, soft gradient shading.

| Look | The style line |
|---|---|
| Modern TV anime (default) | clean thin dark lineart of even weight, flat cel colour with one hard-edged shadow tone, crisp highlight shapes on hair and eyes, bright clear colours |
| 1990s cel anime | thick ink outlines, slightly muted warm palette, hard two-tone shadows, soft film grain, a held-pose limited-animation feel |
| Early digital anime | cleaner thin lines, bright saturated digital colour, a soft glow on the highlights |
| Painted anime film | cel-shaded characters over richly painted skies and backgrounds, soft natural light, warm air |
| Pastel anime | thin tinted lines instead of black, soft cel shading in pastel colours, gentle light |

## Choose the route

Read each candidate's settings with `picsart_model_params` and its price with `picsart_preflight`;
the catalog changes, so pick from what it lists today (`picsart_model_catalog`, `mode: "video"`,
`acceptsVideo` or `acceptsImage`).

| Route | What it keeps | What it loses | Fits |
|---|---|---|---|
| **Restyle the footage**: a video edit model with the source as `videoUrl` and the key frame in the reference field it declares (`imageUrls` or `extra.startFrame`) | the real performance: head moves, gestures, the mouth on the real words, the cuts and zooms | style strength; identity and lines drift late in a clip; flicker at hair and hands | a person talking to camera; anything whose timing must match |
| **Animate the key frame on its voice**: a talking-portrait model with the key frame and the speech audio | a steady drawn style and a clean face | the real body motion and gestures, rebuilt from one still; cuts and zooms | a short line where the style matters more than the gestures |
| **Animate the key frame from a prompt**: an image-to-video model with the key frame as start frame | the style | the real motion; speech must be lip-synced afterwards | a shot with no one speaking |

For talking footage, restyle first: only the restyle keeps the mouth that already matches the
audio. A talking-portrait model re-animates the face from one still, so gestures and head moves
are new; say so when you show it.

## Restyle without flicker or drift

- Restyle one stretch of at most about 5 to 6 seconds per call, cut at the source's own cuts and
  zooms; stability falls in the second half of a longer stretch. Join the pieces in an edit.
- Keep each piece's prompt and key frame the same, so the joins match.
- Change one thing at a time between drafts: the strength preset, the reference, or one prompt line.
- Faces and hands break first, then busy backgrounds. A plainer background holds better.
- An edit model that keeps the source frame as it is can keep the source's burned-in captions
  too; a preset that reimagines freely can swap the person for someone else and turn props into
  other things. Draft each candidate model on the same short piece and compare before the
  whole video.
- Turn the model's own audio off (`generateAudio: false`, or keep the source's sound where the
  model offers it). Lay the original voice back on in the edit whenever the model's audio drifts
  or is missing: the voice is never regenerated.

## Lip-sync on a drawn face

A speaking clip generated from a picture or a prompt (not a restyle) keeps the model's own audio
for every spoken sentence, with its audio on. Scripted lines are written in the prompt and voiced
by the model. A user's own recording goes in as the model's audio reference, on a model that
declares one; on Seedance 2.5 an audio reference cannot sit with `extra.startFrame`, so the key
frame then goes first in `imageUrls`, named "IMAGE 1 - START FRAME" in the prompt.
A clip generated silent (`generateAudio: false`) with the voice laid on afterwards always drifts
off the lips, because nothing timed the mouth to those words; tell the user so before that route,
never after. Laying sound on afterwards is fine only where the mouth already matches it (the
restyle) or for music and effects under the voice.

A lip-sync pass over a drawn face can paint a photographic mouth and teeth onto it. Prefer a route
that keeps the original mouth (the restyle). When a talking-portrait model is used, give it a
frontal key frame with the mouth slightly open, and check the mouth stays drawn.

## Check before you show it

Look at a contact sheet across the whole clip (`picsart_scene_contact_sheet` on a scene of the
clip, or stills at 1 s steps) and at the first, middle and last frames full size:

- no letter, caption, sign, logo or watermark anywhere, the source's captions included;
- the same face in the last second as in the first, and the outfit colours held;
- the mouth stays drawn, with no photographic teeth; whether it opens on the words can only be
  judged by playing the clip with the original audio: say it is unchecked and ask the user to
  watch it with sound, unless someone did;
- lines hold still where nothing moves (no boiling background);
- the cuts and zooms land where the source's do.

Name what failed when you show a draft; never present a draft with lettering in it as a pick.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.

