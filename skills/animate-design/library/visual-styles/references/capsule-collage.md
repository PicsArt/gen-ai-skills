# Capsule collage

Offset rounded strips grow from the lower right into a single full-frame picture.

## Palette and colour roles

| Role | Colour | Where it belongs |
|---|---|---|
| Mat | `#FFFFFF` | Optional opening frame |
| Line | `#30252B` | Optional caption |
| Accent | `#DE413B` | One hero product |

## The medium

Pick contrasting backgrounds. Every capsule shows the same incoming picture in registration, so a shoe or bottle stays whole as the fragments meet.

## Fit the inputs

For one picture reveal from a plain mat. For two or more, give the viewer a clean view between openings. Run the new clip after the openings join. Keep a hold on the final item.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Keep the camera, masks and changes of scale smooth. |
| Held | Give the subject a clear hold between changes. Keep video playing in the hold. |

**Boil.** Keep the photographed detail and graphic edges steady.

**Line width under a zoom.** Keep fine marks legible at the smallest crop. Scale the print and its border together.

## Motion habits and transitions

Start a tall narrow opening near the bottom right. Follow about five frames later with a left-hand strip, then a wide top cap, a right-hand block and the staggered centre openings. In the source the second picture starts at 2.97 s and settles by 3.97 s. Let the next entry start at 5.47 s. For the full treatment let the picture unwind from about 14° and 143% scale into the hold.

## Type

Keep copy out of the moving gaps. Use one short caption in the clear hold if requested. Check the reading time in [FRAME.md](FRAME.md).

## Scene features used

For continuous video, animate the masks over overlapping media layers. Keep the clips playing and mute duplicate audio.

For photos or an intentional freeze, check for `capsule_collage` in the available transitions. If it is missing, read `custom-transitions` at `references/capsule-collage.md` for the inline version. Use one version per cut. Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

Use a single incoming mask with seven rounded rectangles. Animate their sizes from zero over different intervals. Fill the final corners before the cut ends. `rounding` scales the corner radii. Keep the picture stable for a direct comparison, or add the source rotation on the media layer.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The lower-right strip opens first and the top band arrives later.
2. All openings line up without repeating the product. Check the four corners at rest.

## Do / don't

Keep the defining motion when changing the shot count. Avoid a second transition on top of it.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the design with the user's pictures, footage and approved copy. Leave the sample soundtrack and example subjects out.

## Proven on

Picsart Story Maker `Transition1Collage` uses 3 photos. The original scene runs 7.94 s. Its preview is a seven-second excerpt. A four-input cut with a product video was rendered at 1080 × 1920.
