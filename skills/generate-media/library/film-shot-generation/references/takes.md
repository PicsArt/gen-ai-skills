# Takes: check, judge, accept

## Find the real cuts

Probe every take with `picsart_media_probe` first: its real duration, not the one asked for,
bounds its last shot. Find the cuts every take **actually made**, not the planned times. Look around each planned
cut on `picsart_scene_contact_sheet` frames (`cut − 1/fps`, `cut`, `cut + 1/fps`, and a second
either side when the cut is not there), and note each where the picture changes. Record the
actual times on the run. **A take whose cut count differs from the plan has failed**, before
anything else is judged.

These times are a check and a record, never edit points. The take goes into the cut whole, as one
clip exactly as generated (film-cutting): it is not split at its cuts, and nothing trims it unless
the user does.

## The ends and the head count, before anything is shown

A take drifts most at its edges: a person appears or vanishes, the first or last second breaks, a
face changes. Before a take is shown in any form (alone, in the cut, as the frame a later run
continues from), take one sheet of it with `picsart_media_video_stills` (free; `labels: true`):
`times` in its first second (0.2 s, 0.8 s), at the middle of each shot, and in its last second
(the probed duration − 0.8 s and − 0.2 s). On every still:

- **count the people** and name each against the `visible` list of the shot card playing at that
  time: one more or one fewer is a failure, a stranger at the back or in a doorway included. A
  crowd tag counts as the number its card plans for it (six at the bar), not as one person. A take
  with no shot card (a presenter take from a portrait and a line) is held to its planned people:
  one presenter, the approved portrait;
- each face against its approved views and against its own face in the take's middle;
- the first and the last second are still their shot: no frozen, melted, morphing or flashing frame.

**A take that fails is not shown as done**, not cut in, and not continued from. Say what broke,
with the still's time and the card ("at 13.8 s a third person stands behind Mara and Teo; the card
has two") and look for a free fix first, as `SKILL.md` says under Dispatch and follow. When there
is none, or it falls short, name the clause that likely let the fault in (`references/repairs.md`) and
offer the one re-roll of that run, quoted, with the go-ahead the use case asks for a repair. Never
re-roll silently.

## Judge it before the user does

Look at 3–4 frames inside each candidate shot (around a quarter, half and three quarters), not only
its first (picsart-video-rules, Asset URLs), on top of the ends above. Then check:

- identity, wardrobe and place match the approved views;
- no bad hands or teeth, extra fingers, drifting or duplicated objects, pseudo-text;
- every planned cut is there, near its time, as a hard cut: not a morph, a dissolve or a whip;
- the camera move matches the card;
- movements and eyelines carry through the internal cuts and across the run edges;
- every shot keeps the START FRAME's visual style when the run has one, otherwise the place's wide
  and the look's; flag any drift in the existing review;
- light and colour hold with the neighbouring takes;
- every line's last word finishes before its shot ends, with its beat of silence;
- every line is heard in the take's own audio, in the script's language; when its speaker is on
  screen it comes from their moving mouth (a `voice-over` or `pov` line is judged by ear alone),
  and each speaker's face and voice hold with their other takes.

Acting, lines, lip-sync and voice are judged by the user in review, and by you listening where the
host lets you. Say that the words were not checked against the script by a tool.

Keep what you observed for the review. Never report that a take passed.

## Review

The user reviews takes inside the cut, never one by one: once the takes the cut needs have landed
(the use case says when), every take in story order, each one clip, as generated, and what you
observed in each said there. A retake replaces its candidate in the timeline; two versions of one
shot never play end to end, and the earlier one stays in the record, restorable. Trims and splits
the user makes there are theirs: record them, and never open a separate review for the pieces.

## Keep a frame

A frame the user marks, or the best frame of a shot whose face is right and whose motion is wrong,
is exported at native size and kept as that cut's `FRAME REFERENCE`. Rewrite only the failed
movement.

## Accept

On acceptance: the run's take and its actual cut times go into the record, its final prompt and
token stay beside it, the take goes into the selects as one clip, and every shot in the run is `final`.
