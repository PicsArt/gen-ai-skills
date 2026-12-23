# Cross tear

Two ragged paper edges part vertically, then the next split opens across the picture.

## Palette and colour roles

| Role | Colour | Where it belongs |
|---|---|---|
| Fibre | `#FBF7F1` | Exposed torn edge |
| Shadow | `#302224` | Narrow depth below the tear |
| Ink | `#403634` | Optional handwriting |

## The medium

Work with a textured sheet and a pair of uneven edges. A thin strip of pale paper should show between the old and new subjects on both sides.

## Fit the inputs

For one shot tear open the paper to reveal it. With two shots use one complete opening. From three shots onward alternate the axes. Use a stable part of each clip for the cut and let the action run in the hold.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Keep the camera, masks and changes of scale smooth. |
| Held | Give the subject a clear hold between changes. Keep video playing in the hold. |

**Boil.** Keep the photographed detail and graphic edges steady.

**Line width under a zoom.** Keep fine marks legible at the smallest crop. Scale the print and its border together.

## Motion habits and transitions

The example opens a crumpled sheet, then gives a photo a brief scrapbook frame. For the reusable change, begin with a vertical slit. Tug the left and right edges apart in uneven steps. Finish the picture before the next tear starts. Now use a horizontal slit and pull up and down. Allow 0.9 to 1.3 s per tear. Keep the school lettering and classroom props specific to that example.

## Type

Keep a requested title on the sheet before the first tear. Clear it before revealing the subject. Check the reading time in [FRAME.md](FRAME.md).

## Scene features used

For continuous video, animate the masks over overlapping media layers. Keep the clips playing and mute duplicate audio.

For photos or an intentional freeze, check for `cross_tear` in the available transitions. If it is missing, read `custom-transitions` at `references/cross-tear.md` for the inline version. Use one version per cut. Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.

Use one rough polygon for the incoming window. Expand it across one axis with a small drift. A wider paper stroke and a darker lip follow the same vertices. Alternate `opening` between `vertical` and `horizontal` on consecutive cuts.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The vertical slit opens sideways. The horizontal slit opens up and down.
2. Two fibrous lips follow each change and clear the frame completely.

## Do / don't

Keep the defining motion when changing the shot count. Avoid a second transition on top of it.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the design with the user's pictures, footage and approved copy. Leave the sample soundtrack and example subjects out.

## Proven on

Picsart Story Maker `BackToSchool5Audio` uses 3 photos and 2 clips. The source preview shows seven seconds. A three-photo variation using both axes was rendered at 1080 × 1920.
