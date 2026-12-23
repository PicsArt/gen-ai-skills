# Scribble burst

Eight coral strokes close around a shrinking photo and spring apart around the next one.

## Palette and colour roles

| Role | Colour | Where it belongs |
|---|---|---|
| Paper | `#F8EFE5` | Warm mat |
| Rays | `#EF7076` | Radial strokes |
| Ink | `#312B28` | Loose lines behind the picture |

## The medium

Use a clear central subject. A rounded opening crops the image while eight short strokes follow it down to a dot.

## Fit the inputs

On a single input open once and hold. With two or more pictures switch at the smallest aperture. On clips keep the gesture in the large window and give it extra time.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Keep the camera, masks and changes of scale smooth. |
| Held | Give the subject a clear hold between changes. Keep video playing in the hold. |

**Boil.** Keep the photographed detail and graphic edges steady.

**Line width under a zoom.** Keep fine marks legible at the smallest crop. Scale the print and its border together.

## Motion habits and transitions

The original gives each shot about two seconds. On a warm paper field, open from a dot to about 80% of the frame, with eight coral rays at 45° intervals. Swing two thin black strokes behind the rounded corners. Pull the edges in, twist the rays slightly and hide the shot change at the pinprick. Expand into the next hold. Use about 1.5 s for a cut between full frames.

## Type

Keep any requested words on a large hold. Leave the rays free. Check the reading time in [FRAME.md](FRAME.md).

## Scene features used

For continuous video, animate the masks over overlapping media layers. Keep the clips playing and mute duplicate audio.

For photos or an intentional freeze, check for `scribble_burst` in the available transitions. If it is missing, read `custom-transitions` at `references/scribble-burst.md` for the inline version. Use one version per cut. Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

Animate the window separately from the media scale. Keep the subject centred as the crop closes. Fade the rays at minimum size and clear the black strokes before the final frame.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The change happens on paper at minimum scale.
2. All eight rays retract. Rounded corners stay visible during the pull-in.

## Do / don't

Keep the defining motion when changing the shot count. Avoid a second transition on top of it.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the design with the user's pictures, footage and approved copy. Leave the sample soundtrack and example subjects out.

## Proven on

Picsart Story Maker `LinesScribble` uses 4 photos. The 8.01 s example and a three-input variation with a clip were rendered at 1080 × 1920.
