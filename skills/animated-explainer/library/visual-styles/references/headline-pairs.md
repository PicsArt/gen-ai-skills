# Headline pairs

Top and bottom word slots roll in sync with the framed pictures.

## Palette and colour roles

| Graphic | Colour |
|---|---|
| Margin | `#D9D9D9` |
| Word bands | `#1E1B15` |
| Lettering | `#F4F3EB` |

## The medium

Pair framed pictures with short two-part phrases. Read each pair down the page. Keep the image window large enough for details.

## Fit the inputs

With one phrase and several views, hold both lines while the pictures change. With one clip and several phrases, roll the bands at action changes. Keep any supplied word pairs together.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Run crop and position changes at the scene rate. |
| Held | Words stay paired between roll changes. |

**Boil.** Keep contours steady.

**Line width under a zoom.** Hold graphic edges at a constant screen width.

## Motion habits and transitions

Slide the dark frame onto a light mat. Reveal each new picture from the left inside the fixed frame. Roll the top and bottom lines in opposite directions through two narrow masks. Settle both lines together, hold, then roll them out before the next pair.

## Type

Use at most a few words in each band. For a brief with one short title, keep the upper word fixed and change only the lower caption. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

For `scene://headline-pairs`, give `media` one `{ assetId }` per photo or clip in order. Give each item a `{ top, bottom }` entry in `headlines` and check both lines in the panel.

Use two clipped text tracks linked to the image change times. Mask the centre photo separately. Give both bands identical padding and a shared baseline offset. Keep text centred vertically in its own box and position that box on the baseline. Check line breaks after replacing the copy.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. Each top word still belongs to its lower partner after the cut.
2. QC pass 4 — letters stay wholly within their bands at rest.

## Do / don't

Keep the cadence regular. Avoid scrolling complete sentences past a moving photo.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the motion as editable scene layers with the user's media. Keep sample artwork, copy and sound out of the result.

## Proven on

Picsart Story Maker `HomeAndDecor015` uses 4 photos, 8 text fields. Its 7.03 s scene has a 7.03 s preview at 1080 × 1920.
