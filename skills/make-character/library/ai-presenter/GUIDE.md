---
name: ai-presenter
description: Put a generated presenter on screen and keep them honest - lip-sync (the face on screen says the audio that plays), one take on the whole step narration, the head bubble and the head-and-screen split, the inputs for the avatar take (the voice is the voice-over-generation skill's), and the presenter's portrait - how to write it and how to check it before a take. Use when a video needs an on-camera presenter made from a portrait photo and a voice.
---

# Talking head

A promo where the presenter disappears after the hook loses the human thread. Keep them present in
some of the steps — as the top band of a head-and-screen split, or as a round bubble over the panel.

| Read this | Before you |
|---|---|
| `references/portrait.md` | write the presenter's portrait, or start a take from a portrait |

## The presenter is a locked character

A generated presenter is a recurring face, so they are made as a character before any take: drafted
and offered on the cast board, pictured as one sheet, confirmed by the user, cut into views and
saved locked, as the film-cast-design skill says. Where the cast board is not offered, the drafted
presenter and their sheet are shown and confirmed in chat instead; the steps stay the same. A presenter
made on their own, with no video around them, is the make-character use case's. The user confirms the presenter's sheet; the face is the ad, so the
self-approval film-cast-design allows a film's cast does not apply here. Every take, portrait and
start frame is made from the saved views in `imageUrls`, never from a prompt alone or a one-off
picture. A model that takes only `startFrame` gets an approved frame made from those views (the
checked portrait), since it has no field for the views themselves. A real person the user photographed stays their photo (film-cast-design,
`references/own-photos.md`).

## Native speech first

Some video models generate the speech with the picture, in sync. Before any voice line, check
`picsart_model_catalog` (`mode: "video"`, `concise: false`) for models whose description says they
generate synchronized or native audio, and keep those whose `picsart_model_params` take the portrait
(`imageUrls` or `startFrame`), hold the video's aspect ratio and run long enough for the line. The catalog decides; never pick one from memory.
The catalog names no speech language, so language is never a filter: for a line not in English,
the trade-off line says the model's speech in that language is not confirmed, and the Check hears it.

- **If one fits, it is the recommended route, quoted first** (picsart-video-rules, SPEND), with one
  line of trade-off: a native clip is capped at the model's longest clip, so a long monologue splits
  into several clips, and the face and voice are checked across them; a failed voice check redoes
  the video on the fallback route, quoted again (picsart-video-rules, SPEND). Where the model's `picsart_model_params`
  take reference audio (Seedance 2.5's `audioUrls`, in `extra`), every later clip gets the hook clip's audio there, to keep one voice: the portrait goes
  first in `imageUrls` (never `startFrame`, which takes no references), and on Seedance 2.5 the prompt says
  "IMAGE 1 — START FRAME" and "@Audio1 is used for the presenter's voice quality only", the words
  coming from the written line; on any other model the prompt carries no reference labels unless
  that model's own guide gives them. The line is the presenter's
  speech in the prompt, and the clip's own audio is the voice: no separate voice line for it. An off-camera line (an outro, a step the presenter is not in) is a native clip too, played as
  audio alone with the presenter hidden, so one voice runs through the video; when those clips
  cannot hold the presenter's voice (the Check), the whole video takes the fallback.
- **TTS plus a lip-sync take is the fallback** (below): when a native clip fails the Check on the
  line's language, the line runs longer than the model's longest clip, one exact voice (cloned or chosen) must match
  across many clips, or the user declines the native route or prefers this one.

## The quote

A presenter is quoted as one set before anything is made (picsart-video-rules, SPEND), each item
named with its price: the character sheet, the portrait or start frame made from its locked views,
every take, and the voice lines only where the route needs them (the lip-sync fallback, a line
off camera that no native clip speaks). Inside a recreation or a remix, this is the quote its use
case asks for at that stage.

## Lip-sync

**The face on screen must be saying the audio that is playing.** A talking head over a voice line
it did not speak is visibly out of sync and reads as fake. So:

- On the native route, when the whole step narration fits the model's longest clip, generate
  **one** clip on it and trim it per step as the fallback's take below (one voice, one clip's
  minimum billed); otherwise one clip per step line. A clip plays with its own audio unmuted and no
  separate audio layer, and `hook.duration` is the hook clip's speech length (its transcript's last word, or the last segment's end when that word has no time), not a probed
  voice line.
- On the fallback route, if the presenter appears during the steps, generate **one** `kling-avatar` take on the **whole
  step narration** (one voice line holding every step line, the same voice as the hook), and use
  that take for every on-screen step, trimmed to each step's sentence (the transcript's word times
  give the ranges; see the spoken-captions skill). Transcribe the take with `picsart_media_transcribe`,
  `text` set to the step lines and `async: false`, so its words follow the script; where recognition hears a different word count the times are
  spread estimates, so cut each step at a `cutPoints` time that falls at that step's boundary (within about
  half a second of its aligned time); where none does (recognition can join the lines into one
  segment), keep the aligned time and hear that boundary (when the lines pass the field's limit, leave `text` out and cut an untimed word at its segment's end). The take's own audio is the step voice-over: **unmute
  the presenter layer and add no separate audio layer for that step**. Only one layer plays it at a
  time.
- If the budget covers only the hook take, the presenter does not appear in the steps. Never loop
  the hook take or freeze a frame as a stand-in.
- Price the longer take alongside the hook take. Whether the presenter appears in the steps is the
  user's choice, and the use case asks it.

## The voice and the take

- **Voice.** The voice lines are made as the voice-over-generation skill says. When the presenter appears in
  the steps, the step lines are one line instead (above). A native clip needs none, and on the native route no line does (above).
- **Presenter.** On the fallback route, an on-camera line is a `kling-avatar` take through `picsart_generate`: one face
  portrait (`imageUrls`) plus that line's voice as the speech audio — the catalog names it
  `audioUrl`, singular and required. `picsart_generate` has no field of that name: it goes in
  `extra`, with every other setting `picsart_model_params({ model: "kling-avatar" })` lists, under
  the exact names it gives rather than names from memory. There is no duration
  parameter: the clip runs as long as its audio, so the line's length IS the clip's length. Quote
  each take with `picsart_preflight`. Before its voice line and portrait exist it may not price;
  then quote it as a paid call whose amount is not known in advance (picsart-video-rules, SPEND), and never
  generate its inputs to get a number. Keep on-camera lines few: takes are slow and paid.
- **Direction in every take's prompt.** A take with no direction comes back slow, flat and
  slouched. Every take's prompt (a native clip's and a `kling-avatar` take's alike) names four
  things: the pace (brisk, at about the reference's speaking rate when there is one; a rewritten
  line instead at the rate that fits its words into its approved time slot), the energy,
  the voice's character (age, warmth, register), and "upright posture, shoulders back", unless the
  shot being matched holds another posture (leaning over a counter, bent to the work): then that one.
- **Portrait.** Every take inherits its portrait's flaws, so the portrait passes the check in
  `references/portrait.md` before any take is generated, whether it was generated or uploaded.

## Head bubble

**Head bubble.** The presenter clip, `fit: "contain"`, framed on the face with the screen-recording-layouts skill's
panel formula (scale up so the face fills the circle; `cover` would crop the face away when the
clip is landscape and the face is off its centre), masked with a `rect` whose `roundness` is half its size (a circle; ≈ 300–340 px at 1080
wide), with a 4–6 px rim shape behind it. Place it in a panel corner that the step's focus point
never visits, outside the platform's UI zones (the right-hand action rail and the bottom caption
area on TikTok and Reels) and clear of the caption band. If the focus moves into its corner, move
the bubble to the opposite corner at a cut, never during a zoom. Enter it with a 0.25 s fade and a
scale from 0.85 (the rim is a shape, so fade it with `opacity` keyframes; the fade presets do not
apply to a shape layer); it holds still while the recording zooms, so the eye has one fixed point.

**While masks fail, nest the bubble.** Render one frame of the masked bubble before relying on it,
as the screen-recording-layouts skill says of masks. If that frame fails and the same frame without the mask
renders, clip the bubble by nesting as the screen-recording-layouts skill clips a panel, with a `scene_ref` to a
nested scene the bubble's size, framed on the face. Don't wait for the error to name the mask: on
Dev on 2026-10-01 the masked bubble failed with a generic error about downloading asset URLs, and
the nested bubble rendered and exported. The nested bubble is square (screen-recording-layouts), so give its rim a
`roundness` no more than three times the rim's width, so the square's corners stay inside the rim.

## Head and screen

**Head and screen split.** The presenter band keeps the face in its upper half, eyes near a third of
the band's height; the panel below frames the result. It is the best handoff out of the hook: cut
from the full-frame hook to the split on the next line, and the presenter carries the viewer into
the product.

## Check

Verify every presenter layout with `picsart_scene_contact_sheet` before review: the face fully
inside the bubble or band, not cut at the chin, and nothing covering the focus point at the reveal.

**A swapped actor gets their own framing.** Each actor's head sits at a different height, so a
push-in framed for one actor cuts the next one's head off. When the actor changes, for a language
version or a recast, re-frame every shot from the new actor's matte:

1. Per shot, take stills of the new actor's matte with `picsart_media_video_stills` at the
   push-in's first and last visible frame, and read the head top: the highest opaque row. The
   tool takes source seconds, so map each timeline time through the matte's trim and speed:
   source = `trim.in` + (time − layer start) × speed, held at `trim.out` once it passes it (the
   footage freezes on its last frame). A negative speed plays back from `trim.out`: source =
   `trim.out` + (time − layer start) × speed, held at `trim.in`.
2. Set the push-in's end `scale` and `position` so the head top stays inside the frame, a little
   below its top edge, at the tightest frame of the move.
3. Retime or re-frame the cutout, then run `picsart_scene_validate`. A `mask_trim_drift`,
   `mask_transform_drift` or `mask_keyframes_drift` warning means the matte did not move with its
   layer; pass `fix: "mask_sync"` to sync it.
4. Look at the first and last frame of each push-in in `picsart_scene_contact_sheet`.

Never copy another actor's framing, scale or keyframes, even between versions of the same video.

Look at every take before it goes into a scene, with frames from its first second, its middle and
its last second, and generate again on any of these:

- the mouth moves while the line is silent, or stays still while it speaks;
- a second mouth, or one that slides off the face;
- a blurred or smeared mouth, or teeth that melt into each other;
- a face that drifts from the portrait's, or eyes that never blink;
- a seam at the jaw or the neck;
- the last word clipped: the take ends before its voice line does;
- on a native clip, words that are not the script's or not in its language, or a face or voice
  that differs from the presenter's other clips.

## Pace gate

A take that pauses longer than its reference reads as slow, however good the face. When the take
copies a reference's speech, check its pace before it goes into a scene, against the span of the
reference it replaces (a fragment's take against that fragment's speech, never the whole reference):

1. Transcribe that span of the reference and the take with `picsart_media_transcribe`, `async: false`.
2. Compare the pace and each gap between lines, gap for gap. Where the take speaks the reference's
   own words, the pace is the speaking rate (words per second over the speech, pauses left out);
   for a rewritten line it is the line's spoken length against its approved time slot.
3. Shorten every gap more than about 0.25 s longer than the reference's same gap to the
   reference's length: trim only the excess silence, keeping as much pause as the reference has.
   Find both edges of each pause, in the reference and in the take, before comparing or trimming:
   the word times give them, as in Lip-sync above; where two lines come back as one untimed
   segment in either clip, read the pause's edges off that clip's loudness curve
   (`picsart_media_analyze_audio`) only where its audio is the voice alone, so the target gap is known and no trim cuts into speech.
   A loudness curve measures all sound, not speech: where music or an effect plays through the
   reference's pause, take that pause's edges from a voice-only track of the reference; with none,
   that gap is unknown, so trim nothing against it, keep the take's own pause there, and tell the
   user which gap went unchecked. A trim inside one shot jumps the face,
   so it goes where the reference cuts to another shot, and the jump hides in that cut. Where the
   reference holds one shot across the gap, add no cut: that line is made again at the
   reference's timing (step 4).
4. A take still clearly slower than the reference span once its gaps are cut (about a tenth fewer
   words per second, or a rewritten line overrunning its slot), or with a long gap inside one held
   shot, is made again, priced again (picsart-video-rules, SPEND). On the native route that is a new
   clip, its prompt giving a brisker pace only when the speech is slow, and the line's timing when
   only the pause is long. On the fallback route the voice line sets the pace, and the take only
   follows it, so a new take on the same voice line keeps the same pace: when only the pause is
   long, shorten that pause in the voice line itself first (trim its excess silence there, as
   above), then a new take on it; when the speech is slow, generate the voice line again with a
   brisker pace in its own fields (the voice-over-generation skill), then a new take on the new
   voice line, never on the old one.

A generated presenter is AI-made. Say so when you deliver, and tell the user to switch on the
platform's AI-content label when they post the video.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `film-cast-design`: `../film-cast-design/GUIDE.md`
- `screen-recording-layouts`: `../../../edit-footage/library/screen-recording-layouts/GUIDE.md`
- `spoken-captions`: `../../../animated-explainer/library/spoken-captions/GUIDE.md`
- `voice-over-generation`: `../../../animated-explainer/library/voice-over-generation/GUIDE.md`
