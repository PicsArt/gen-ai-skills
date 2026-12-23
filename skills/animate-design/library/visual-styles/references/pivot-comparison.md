# Pivot comparison

A fine vertical seam divides two products, then turns halfway around to exchange sides.

## Palette and colour roles

| Role | Colour | Where it belongs |
|---|---|---|
| Seam | `#FFFEFA` | Cut between products |
| Ink | `#291F26` | Optional captions |
| Ground | `#F2ECE5` | Margin outside the shot |

## The medium

Line up the two subjects at the same height and scale. The seam should pass through the feature the viewer needs to compare.

## Fit the inputs

For one subject compare the wide shot with a detail. For a pair hold each alone before the split. With a range, make pairs and give a lone last product a full-frame finish.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Keep the camera, masks and changes of scale smooth. |
| Held | Give the subject a clear hold between changes. Keep video playing in the hold. |

**Boil.** Keep the photographed detail and graphic edges steady.

**Line width under a zoom.** Keep fine marks legible at the smallest crop. Scale the print and its border together.

## Motion habits and transitions

Begin split down the middle. Slide the seam to the right to show the left product. Hold, then travel left to show the right one. In the example the seam returns to centre around 5.3 s and turns clockwise by 180° from 5.51 to 6.51 s. Both pictures stay upright. Finish on the reversed pair or clear the seam for a solo.

## Type

Keep labels out of the rotating seam. Place short names in quiet corners on the solo holds. Check the reading time in [FRAME.md](FRAME.md).

## Scene features used

For continuous video, animate the masks over overlapping media layers. Keep the clips playing and mute duplicate audio.

For photos or an intentional freeze, check for `pivot_comparison` in the available transitions. If it is missing, read `custom-transitions` at `references/pivot-comparison.md` for the inline version. Use one version per cut. Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

Use one half-plane mask and a matching line about 2% of the frame width. Give both the same centre, position keys and eased rotation. For a single reusable cut use a 2.5 s window. The incoming half enters from the left, pivots to the right and fills the frame.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The products share a centre line and neither turns with the mask.
2. The divider stays on the cut even when it is horizontal.

## Do / don't

Keep the defining motion when changing the shot count. Avoid a second transition on top of it.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the design with the user's pictures, footage and approved copy. Leave the sample soundtrack and example subjects out.

## Proven on

Picsart Story Maker `TwoProducts` uses 2 photos. The 6.94 s original and a two-product variation were rendered at 1080 × 1920.
