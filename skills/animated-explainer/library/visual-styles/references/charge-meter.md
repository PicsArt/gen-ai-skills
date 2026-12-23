# Charge meter

A battery fills across five clips as the colour shifts from low red to green.

## Palette and colour roles

| Graphic | Colour |
|---|---|
| Meter outline | `#FFFFFF` |
| Low level | `#B43938` |
| High level | `#55BC61` |

## The medium

Choose a short progression with a visible payoff. Five clips can move from a quiet start to a busy finish. The meter represents pacing, with no claim about device status.

## Fit the inputs

Map the fill to the actual sequence. On one take, use action milestones. On multiple clips or photos, space milestones by their durations. Keep the last increment for the payoff.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Preserve the clip cadence and keep just one copy of its audio. |
| Held | The meter stays registered across every cut. |

**Boil.** Keep contours steady.

**Line width under a zoom.** Hold graphic edges at a constant screen width.

## Motion habits and transitions

Lift the cable to the socket. Flash on contact and start the fill. Advance the percentage at milestones from zero to 100 while the footage changes behind it. Keep one continuous fill across cuts and hold at full charge until the loop resets.

## Type

Replace both copies of the sample seasonal caption or omit them. Tie any displayed percentage to the fill fraction and use a short user-supplied title. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

For `scene://charge-meter`, give `media` one `{ assetId }` per photo or clip in order. Let `beat` cover the action in each clip so the meter advances on the cut.

Create the fill with a left-anchored rectangle inside a rounded mask. Derive the text and width from the same progress value. Keep the overlay independent of the shots and replace the sample meter artwork for a new timing. Keep text centred vertically in its own box and position that box on the baseline. Check line breaks after replacing the copy.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The meter never drops between cuts.
2. QC pass 4 — the final percentage matches the filled width and is legible against the brightest shot.

## Do / don't

Use the battery as a graphic motif. Avoid fake operating-system alerts or unsupported performance claims.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the motion as editable scene layers with the user's media. Keep sample artwork, copy and sound out of the result.

## Proven on

Picsart Story Maker `September3Audio` uses 5 clips. Its 9.57 s scene has a 7 s preview at 1080 × 1920. The preview is an excerpt.
