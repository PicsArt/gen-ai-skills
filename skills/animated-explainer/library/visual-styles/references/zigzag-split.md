# Zigzag split

A white zigzag cuts a photo into two pieces that pull apart to reveal the next shot.

## Palette and colour roles

| Graphic | Colour |
|---|---|
| Seam | `#FFFFFF` |
| Fallback ground | `#17171E` |

## The medium

Choose views with a clear band across the middle. The two halves start as an exact copy of the outgoing picture.

## Fit the inputs

With a single photo, open onto a closer crop. For a sequence, keep every split vertical and reveal a distinct next shot. When a clip splits, both halves must show the same moment until they clear.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Run crop and position changes at the scene rate. |
| Held | Both masks stay in place until the seam completes. Video keeps playing underneath. |

**Boil.** Keep contours steady.

**Line width under a zoom.** Hold graphic edges at a constant screen width.

## Motion habits and transitions

Trace two shallow white teeth across the middle. Keep both halves on the same horizontal centre throughout. The top travels straight up and the bottom straight down. Hold the masks until the stroke reaches the edge, ease out of rest and accelerate through the last third of a half-second split. In the six-second example, separation starts at 1.0 and 3.5 seconds.

For continuous video, use hand-keyed masks on overlapping media layers. Keep both halves playing from the same in-point at the same speed. Mute the second copy. Start the incoming clip underneath before the split.

For photos or an intentional freeze, use `zigzag_cut` with `motion: "vertical"`, `teeth: 2`, `teethSize: 0.105`, `lineWidth: 0.042` and a 1.11 s window. If the preset only offers angle and slip, set both to zero and allow about 1.44 s. Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

For hand-keyed halves, use a cubic Bézier of (1, 0, 0.667, 1) and move the masks with their pictures.

## Type

Leave the seam free of type. Bring any requested label in after the upper piece clears. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

Cut two complementary masks from one polyline. Give both copies identical transforms and source time before the split. Put a complete incoming picture underneath for the full move.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. No gap appears before separation. Both halves keep their horizontal position from first frame to last.
2. QC pass 4 — the two outgoing halves clear the canvas on the same beat.

## Do / don't

Use a crisp angular contour. Avoid a dissolve or extra shake over the split.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the motion as editable scene layers with the user's media. Keep sample artwork, copy and sound out of the result.

## Proven on

Picsart Story Maker `Transition3` uses 3 photos. Its 6.01 s scene has a 6.01 s preview at 1080 × 1920.
