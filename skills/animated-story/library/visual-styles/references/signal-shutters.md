# Signal shutters

Fixed white bars flash in sequence around a red exposure at the cut.

## Palette and colour roles

| Graphic | Colour |
|---|---|
| Ground | `#0C0B11` |
| Shutters | `#EEEDE9` |
| Registration marks | `#42EB51` |
| Cut exposure | `#EF294C` |

## The medium

Choose photos or clips with strong silhouettes. Keep the whole subject readable between interruptions.

## Fit the inputs

For one clip, time the flashes to a gesture and keep the take running. For a sequence, change shots under the red flash. Use one complete column and row sequence per cut.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Run crop and position changes at the scene rate. |
| Held | Shutters change in short groups, with clean holds between them. |

**Boil.** Keep contours steady.

**Line width under a zoom.** Hold graphic edges at a constant screen width.

## Motion habits and transitions

Keep the bars fixed. For the opening, flash five short white bars from top to bottom, then pause on the unobstructed picture. Use a faint green exposure and fine registration marks. Leave room between flashes for the silhouette to read.

For the cut, allow about 2.33 seconds. Flash four tall narrow columns from left to right, two frames apart at 30 fps. Let the picture clear. Cut under a red exposure halfway through, then flash five centred horizontal bars from top to bottom, two to three frames apart. Each bar peaks after two frames and fades by the eighth. End clean. The source switches at 5.83 s. For photos or an intentional freeze, use `signal_shutters` when available. For continuous video, animate the flashes above the playing clips. Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

## Type

Add requested text only during a still, clean interval. Keep it above the distortion group. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

Key the opacity of separate rectangles. Each column covers about 19% of the width and 91% of the height. Each row spans about two thirds of the width and 13% of the height. Clear every overlay at rest.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The undistorted image remains visible between passes.
2. QC pass 4 — no bright full-frame flashes or residual bars remain on the hold.

## Do / don't

Use short local interruptions with a quiet interval. Avoid continuous flicker.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the motion as editable scene layers with the user's media. Keep sample artwork, copy and sound out of the result.

## Proven on

Picsart Story Maker `Vertical11Audio` uses 2 photos. Its 10.73 s scene has a 7 s preview at 1080 × 1920. The preview is an excerpt.
