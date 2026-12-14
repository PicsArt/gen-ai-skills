# The self-check

The animated-story checks a built scene passes before the user's editor review; the use case's Review stage links here. "Beats: motion and order" and "Staging" are the use case's own sections; "Voice fit" is in [sound-and-voice.md](sound-and-voice.md).

**Episode:** check each shot yourself first (below), then the root; the user's reviews are the rounds of stage 1.

Check the busiest beat's 3 to 5 seconds first, then the whole clip, with the self-check's tools below on the live
scene, never an export, and look at every beat of it, not one still. Review it as motion-review says, with the review loop of cartoon-film §7 (stills at the extreme moments
on one contact sheet, sent to the user) and, for a character built here, character-rules' Check. The checks that matter:
- no torn, floating or missing part in any frame, and the far hand never vanishes in a walk;
- planted feet do not slip, the walk starts and stops cleanly, and the character stays on the floor line;
- a wave keeps the hand beside or above the head, never over the face;
- a held prop stays at its socket in every frame, and is picked up and put down without a jump.
- every character action passed the pose review of cartoon-film §7 (start, deepest pose, contact, prop swap, end, and a
  zoomed crop of each joint the action turns), and you tell the user which actions were visually checked, never only
  that the scene is valid.
- every camera move, cut and transition passed the camera review of cartoon-film §7 (start, middle and end of
  each move, both sides of each cut and transition).

**Self-check before the editor review (required; neither the editor nor the export starts without it).** The check is run by tools over the
whole window, from 0 to the composition `duration`, never over one beat and never from memory. Do these in order, and name the
results in your reply to the user before you open the editor: (1) `picsart_scene_contact_sheet` at about 2 frames a
second over the whole clip, looked at and sent to the user (at its default size, one sheet per round when the frames fit in one: a sheet holds up to 24, so a longer clip takes as many sheets as its frames need, each on its own span; `sheetSize: "large"` only for a detail one frame needs; never the same times twice on one version of the scene, though a revised scene re-checks the times that failed); (2) `picsart_scene_check_motion` at 10 fps over the whole
window (one call up to 100 s; a longer clip in consecutive bounded windows, each under the tool's 1000-frame limit, that together cover 0 to `duration`) on each character's foot and hand part layers and on the layer of any held prop, and `picsart_scene_lint_layout` at a frame in each beat;
(3) every point, reach and hand-over: `picsart_scene_query_layout` at the beat's time and compare the hand with its target
(a point that misses its target by more than a hand's width is a failure); (4) the voice-fit check below; (5) the beat check of Beats: motion and order, one `picsart_scene_check_motion` per beat on the character, on the background layers and on any prop, and the first appearance of each layer against its beat. A clip that was not
watched end to end by this check is not opened for review or exported, and you never tell the user you have not watched it: run the check
first. Fix each failure through its own path and check again, before you open the editor:
- no stretch longer than 1 s where the characters, their hands and their feet all hold still (`observedMin` and
  `observedMax` flat over that stretch in `picsart_scene_check_motion`), except the ending hold: add a beat or an idle,
  or shorten the clip (Voice fit);
- a prop's string, tail or strap never crosses a character's face or head unless the story says so (sheet): move the
  prop's socket or hold it in the other hand;
- legs cycle while a character moves, and nothing freezes for over 1 s except the end hold: also run
  `picsart_scene_check_motion` at 10 fps on a foot's and a hand's part layer (`<id>__leftFootArt`,
  `<id>__rightHandArt`, ids from `picsart_scene_query_layout`) and read `observedMin`/`observedMax`: a foot that
  never moves up and down, or a hand flat for seconds, lost its preset bindings, so reapply `acting` (or
  `walk_cycle`) and merge new keys into `content.parameters`, never replace it;
- a held prop sits in the palm and is layered right (no tool checks this; look at the sheet): hold it in the near
  hand, `heldBy` the near side (`right` on a rig as drawn);
- no torn or missing part, and nothing cut by the frame edge (sheet; `picsart_scene_lint_layout` only lists a
  layer mostly off canvas): move the layer's `transform.position`;
- characters and props do not overlap each other (sheet; `picsart_scene_lint_layout` compares whole frames and
  flags a pair that does not touch): move the layer's `transform.position`;
- whatever stands nearer paints in front: for each beat where layers overlap, read each layer's `zIndex` and bottom edge
  from `picsart_scene_query_layout`: the layer whose bottom edge stands lower is the nearer one and must have the higher
  `zIndex`; also read `groundPaintOrder` in `picsart_scene_lint_layout`. On a failure, move the nearer layer after the
  other in `layers`;
- the ending hold is 1 s or less (`picsart_scene_check_motion` shows when the last part stops): shorten the
  composition and layer `duration`;
- the voice-over starts on its beat: move the audio layer's `start`;
- voice fit: the scheduled end of the last line (its start, which already counts the lead and every gap, plus its probed duration) is within 1 s of the composition's end minus the ending hold: shorten or fill as Voice fit says.

**When to render a contact sheet.** Once per shot after it is built, and once after each fix to it, at the frames the fix touched.
Never one per preset applied, never before a shot is built, and never again on a scene that has not changed: each one costs seconds.

**Episode: continuity.** On the root, render one contact sheet with `picsart_scene_contact_sheet` across each shot
boundary and look: each character the same size and look on both sides of a cut, and screen direction kept
(who walked out right walks in from the left), and the next shot's first action starts after the transition. A mouth that does not move on its line: lip-sync-lines.
