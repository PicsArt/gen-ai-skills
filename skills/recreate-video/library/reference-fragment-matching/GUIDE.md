---
name: reference-fragment-matching
description: Rebuild a reference video as a scene one fragment at a time - split the reference into spans where one arrangement holds, take a census of each, measure every beat, build it, then check it against the reference on motion and on appearance until it matches - and join the fragments without tearing their seams. Use when a scene must reproduce a reference clip, or when one part of a recreation does not match its reference. A whole recreation starts in recreate-video.
---

# Fragment matching

**This skill is a stage of the recreate-video use case.** Before you act on a recreation, new or
carried on at any stage, load recreate-video if it is not loaded: its flow says which stage you are
at, what the user has agreed, and what to ask next. Then come back here for the stage's work.

Two laws:

1. **Measure, don't guess.** Every invented motion or timing has been wrong on its first render.
   Numbers come from the reference's pixels, through the tools, never from imagination.
2. **One fragment at a time.** Split the timeline into fragments and match each one against the
   reference until it holds, then move on. Never tune the whole clip at once.

**What it can rebuild today: flat-background motion graphics** (app and product promos: cards,
bars, chips, chat, grids) **and illustrated templates** (photo or clip slots dressed with stickers,
doodles and cut-out shapes). As motion, live action, kinetic typography, particles, 3D and character
animation are out of reach. Say so before building, rather than deliver a plausible-looking wrong
recreation. Live action shown inside a layout, or under its graphics, is a content slot: the layout is rebuilt here and the
footage in it comes from the user, or the slot takes a stand-in as recreate-video says.
A person in such a slot may instead be generated, as recreate-video's People on screen says.

The tools here read only a hosted reference. Frames you grabbed yourself carry no reliable times, so
nothing is timed from them.

Read this before you need it:

| File | Read it before you… |
|---|---|
| `references/seams.md` | plan more than one fragment, or join fragments into one scene |
| `references/slot-census.md` | write the fragment plan: what each slot, insert, seam, caption and end card does |
| `references/whole-clip-diff.md` | show the user any draft: the whole clip against the reference, second by second |

## The loop

1. **Split the reference.** `picsart_media_segment_shots` with the `source` and the window `t0`/`t1`
   returns fragments, each a `hold` (one arrangement holds still) or a `transition` (it changes),
   with a `suggestedStep`: how densely to look at it. When a window exceeds the measurement limit,
   the error names the limit when it can: split the reference into windows under it, one call
   each started together, and treat each seam between windows as a boundary to check. Look at a still either side of every boundary
   with `picsart_media_video_stills`: merge a boundary where nothing visibly changes, split a slow
   change it missed. A transition is real content and needs the densest work, never a gap to skip.
   Name each fragment by what happens in it ("the hero card shrinks and docks onto the input bar",
   never "fragment 3"), and work them in timeline order.
   Study the reference at its full frame rate: stills of every frame of the window, not a coarse contact sheet. A sheet at 3 fps hides the in-betweens, the drawing's timing (on ones, twos or fours) and any line boil, so it cannot say how the motion is drawn. Survey the whole reference this way before matching any part of it.
   **The survey is a gate.** No fragment is built until each fragment's beat table (step 3), the
   slot census (`references/slot-census.md`) and the sound census (step 2) are written in the
   project record (recreate-video's `recreation.md`). A contact sheet never stands in for them.
2. **Take the census.** Stills of the fragment at its `suggestedStep`. List everything that is
   there, not only what moves: each element's box, its fill or accent colour, its text, its corner
   radius. Motion checks cannot see a missing icon, a wrong accent or absent text, and those are the
   differences people notice first. Per element, also record:
   - **how it changes**: a rigid move, video inside its box, a mask reveal, a fade or twinkle, a flap
     or bend, a small idle motion, or none;
   - **its first and last visible time**, read on stills either side, not guessed from the motion;
   - **what it is tied to**: the container it moves with, or the element that drives its reveal;
   - **the sound** it lands on, when one lands with it.

   **The sound census.** Once for the whole window, beside the slot census:
   `picsart_media_analyze_audio` on the reference with `include` `["onsets", "energy"]`. List every SFX hit, whoosh, click and riser with its time and
   the beat it lands on, read from the onsets and checked by ear. Then the music's level under
   speech against its level between lines: the dip, measured once, as *Match a reference's dip*
   in the `background-music` skill says when it is among your skills; that one number lays the bed.
   Write both in the project record with the beat tables. A beat that lands on a hit is timed to
   the hit.
3. **Measure every beat** on its route (below) with the motion-tracking-from-video skill, and write the **measured beat table**
   before you build any motion: per beat, its start and end time, its start and end extent
   (position, scale, rotation), and the tracking result each number came from. A beat with no row is
   a beat you are about to guess. One agent measured a card's geometry on stills and invented its
   time: it built a 0.225 s, 15% shrink where the reference measures 1.40 s and 67%. The beat it
   tracked over time was the one it got right.
4. **Choose what carries each motion** before you write it. Elements that move because their
   container moves are one composition with the motion on it, never the same keyframes copied onto
   each member, which drift apart. A treatment that appears around an element in place is a look's
   fade, not a second layer. A reveal tied to a moving element takes its edge from that element's
   measured track, never from keyframes of its own.
5. **Build the fragment** as the scene-building-basics skill says, and check it as the quality-review skill says.
6. **Check it against the reference** (below). Fix, and check again, within the fix rounds
   picsart-video-rules allows. Then go on, and say what is still off.

### One route per kind of change

| How it changes | How to measure it |
|---|---|
| rigid move: slides, turns, grows | `picsart_media_track_motion`, each target set up as the `motion-tracking-from-video` skill says |
| video playing inside the box | the same, on the box: its row in the `motion-tracking-from-video` skill's "Choosing targets" table |
| the whole layout whips across | track one rigid element of it; everything else rides that motion |
| a reveal, a fade or twinkle, a flap or bend, a small idle loop, motion blur | as the motion-tracking-from-video skill says under "What the tracker cannot see" |

## Checking against the reference

Export your render of the fragment's window and compare it with the reference over the same
window. Each check answers one question, and none of them alone says the fragment matches:

| Question | Tool | It returns |
|---|---|---|
| Does each element move like the reference's? | the motion-tracking-from-video skill: `picsart_media_track_motion` on both, then `picsart_media_track_motion_diff` | `maxDev`, `meanDev`, `worstT` per element and channel |
| Does the whole frame move the same way: fade or move, direction, order, which area moves when? | `picsart_media_flow_diff` with `a` the reference, `b` your render, `t0`/`t1`, and `fps: "auto"` | a `score` to rank versions, clustered findings to act on |
| Is everything there, in the right colour, size and place? | `picsart_media_inventory_diff` with `a`, `b` and `times`: 3–5 per fragment | missing and extra elements, colour, size, position, text, corner radius |
| Does each element appear and leave the same way? | `picsart_media_video_stills` cropped to the element, the reference's and yours side by side, across its first and last visible times | how a reveal, a fade or an exit plays, which the other checks cannot see |

- **Check every fragment as you build it**, not the clip at the end: a
  fragment that is wrong is cheaper to fix before the next one is built on it.

- **Look at the fragment's density, not a flat rate.** On one clip a hold asked for a still every
  0.42 s and the transition right after it for one every 0.045 s. A flat 8 per second oversamples
  the first 3.4 times and undersamples the second 2.8 times, and the transition is where
  recreations differ. `fps: "auto"` on `picsart_media_flow_diff` scores each fragment at its own
  density.
- **Every inventory run reports one `plate` finding per side, scored 0.** It is the census saying
  which background it measured and what it left out, not a defect: read it, never chase it.
- **Numbers first, pictures second.** A still reads to within dozens of pixels; a tracking result,
  a layout query or a diff is exact. Spend stills on choosing targets, on what a number cannot say,
  and on the final look.
- **A mismatch is usually** a beat measured too sparsely (track it again, denser), the wrong
  carrier (a fade covering a jump in pose that should be one continuous move), or something the
  scene format cannot do. Say the last plainly; never bury a workaround in the scene.

## Rules that bite

- **Measure the reference before drawing anything.** Sample the palette from its frames, read every size and
  position off the pixels in the reference's own coordinates, and build in those coordinates. A first round built by
  eye reads as unrefined; lay your render beside the reference at the same scale before calling it done.
- **Never use the reference's own pixels as content.** A crop of the reference's photo in a content
  slot, or a whole frame, makes the appearance check score near perfect while proving nothing: the
  check compares your render with that same reference. Fill content slots with the user's own
  assets, or plain stand-ins, and expect colour findings on their content. A recreation is a document
  that could be re-rendered with other photos. When an element is a masked view of a larger picture,
  build the picture and the mask. Decorations are the one exception: they may be cut from a template
  the user owns (below). Leave those out of the appearance score, since matching them proves nothing.
- **Cutting a decoration out of the reference.** A still one is a cropped still: `picsart_media_video_stills`
  at one time with `crop` set to its box, hosted with `picsart_upload_urls` before it goes into a
  scene, since a still sheet is not kept. A still has no transparency, so over anything but a flat
  background it takes its background box with it.
  Unless it goes through `picsart_image_remove_bg`,
  which charges.
  Where the box would show, redraw it as shape layers, or use a cut-out PNG the user supplies.
  A moving one is the hosted reference on a media layer, cropped and masked to its box,
  and only over a flat background the recreation keeps: a mask cannot separate it from what is behind
  it, so over a content slot it would carry a moving patch of the original photo across the user's.
  There, redraw it as shape layers.
  Or generate it.
- **A layer's box is two fields.** `transform.position` is a point in composition pixels, top-left
  origin, and the layer's `anchor` lands on it. The anchor is the box's centre for every content
  kind except text, so measure each reference element to its **centre**, not its corner. Its size is
  `content.bounds` (`[w, h]`) on media and nested scenes, and `content.size` on a colour. Media
  without `bounds` fills the whole frame.
- **Text never reflows.** A scene has no wrap and no maximum width, so a long line runs straight out
  of the box around it. Break lines yourself with `\n`.
- **A frame at exactly the scene's duration renders black.** Take stills strictly inside it.
- **The same media URL may fill two boxes as it is.** Never make it unique per use.
- **Look at the diffs yourself before building on a subagent's measurements.** A subagent's
  summary is a claim, not a measurement. Before you build the next fragment on its work, or call its
  fragment done, run `picsart_media_inventory_diff` and `picsart_media_flow_diff` on that fragment
  in the main thread and read their findings yourself.
- **Keep what you measured**: the fragment plan, the beat tables, the tracking results and the
  checks, so the user can see what you saw.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `background-music`: `../background-music/GUIDE.md`
- `motion-pattern-library`: `../../../animate-design/library/motion-pattern-library/GUIDE.md`
- `motion-tracking-from-video`: `../motion-tracking-from-video/GUIDE.md`
- `quality-review`: `../quality-review/GUIDE.md`
- `scene-building-basics`: `../scene-building-basics/GUIDE.md`
