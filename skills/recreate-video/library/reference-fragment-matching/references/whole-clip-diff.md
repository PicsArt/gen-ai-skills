# The whole-clip comparison

Each fragment's checks can hold on their own window, and a draft can still miss what a viewer sees in
the first watch: an insert with the wrong action, a caption that pops where the reference types,
a cut where the reference wipes. So before the user sees any draft, compare the whole clip with
the reference, second by second, and read every pair yourself. One recreation went to review
without this and the user found eight gaps in one watch that every per-fragment check had cleared.

## Make the pairs

Never export the joined draft for this comparison: an export opens a result card the user can play
before the comparison is done, and picsart-video-rules's Preview and export allows none here. Look
only at stills and scene data. That holds for the whole-clip checks in `references/seams.md` too: before REVIEW,
the seam stills stand in for its video checks, which wait for a render picsart-video-rules allows.

**The times.** The scene starts at the reference window's start, so a draft time `t` pairs with
reference time window start + `t` (for a window from 10 s, draft 0.5 s pairs with reference
10.5 s). When the plan dropped or moved a fragment, pair per fragment instead: a draft time inside a
fragment's draft window pairs with its source window's start plus the same offset into it (with
11–12 s of a 10–15 s window dropped, draft 1.5 s pairs with reference 12.5 s). Take four a second over a transition, one a second over a hold, and add one inside every
insert and every transition the slot census recorded, however short: a 0.15 s insert can fall
between two quarter-second samples and be dropped unseen.

**Both sides from `picsart_scene_contact_sheet`, in batches of at most eight.** It renders at most
eight `times` per call and thins the rest without saying which. So split the paired times into
batches of eight or fewer, and for each batch make two calls with the same `resolution`: the draft
scene at the draft times `t`, and the reference passed as `media` at each draft time's paired
reference time, as worked out above (window start + `t`, or the per-fragment time).
Check that every time you sent came back before you read the batch. A sheet lays its frames out in
time order, so after a reorder its tiles no longer line up: match each pair by the recorded draft
and reference times, through each tile's or frame's `time`, never by position.

**When you cannot see the frames.** A sheet that comes back without a picture you can open (its
`sheet` null, or an image that will not load): open its frame URLs instead, pair by pair. When those cannot be seen either, the comparison has not run, and the
draft is not checked. Never say it is. REVIEW may still open, but write that warning before you
call the editor, and open your reply with it, never with the draft being ready or open: "I could not compare 0–15 s with
your reference, so those seconds are unchecked." Name the uncompared seconds in it, and after it
any gap a fragment still carries from stage 6; never say a fragment passed when it did not.

- **On the user's computer**, with ffmpeg, as picsart-video-rules says under The user's computer:
  download both sheets' frames, lay each reference frame over its paired draft frame, and add their
  difference (`blend=all_mode=difference`) beside them. Both inputs of the blend must be the same
  size, so scale the reference frame to the draft frame's size first (`scale2ref`). Name filter
  labels with a letter and a digit (`[r1]`, `[m1]`): a one-letter label such as `[a]` or `[v]` is
  read as a stream and the graph fails.
- **Otherwise**, read the two sheets of each batch side by side, pair by pair (or their frame URLs,
  when a sheet is null). There is no
  difference image on this route: compare the pairs by eye.

## Read every second

For each second, write one line: what the reference shows, what the draft shows, and whether they
match. Read the pairs for how the draft differs, and, on the computer route, the difference image
for where. A bright area in the difference is either the user's own content (expected) or a gap;
say which. Go through the slot census (`references/slot-census.md`) for each slot as you reach it.

## The gap list

Every mismatch goes on one list in the project record, each with its time, what the reference does,
what the draft does, and the fix. Fix each one in the fragment it lives in, check that fragment
again, and run the comparison again on the seconds it touches. Within picsart-video-rules's fix
rounds, a gap still open goes into the REVIEW line in plain words ("the end card fades where the
original slides up"). Never send a draft whose gap list you have not read through.

`picsart_media_flow_diff` over the whole window ranks two versions once a render is allowed; it
never replaces reading the pairs, which is what finds a wrong action or a missing reveal.
