# Price quadrants

Four dark panels clear in order and each product name and price builds letter by letter.

## Palette and colour roles

| Role | Colour | Where it belongs |
|---|---|---|
| Cover | `#09070A` | Four opening panels |
| Ink | `#FFFFFF` | Product name and price |
| Shadow | `#281C19` | Contrast on bright photos |

## The medium

Use a full-bleed product shot with clear space for two short centred lines. Keep the product silhouette readable through the opening.

## Fit the inputs

Pair each item with its own approved name and price. With one item play one complete reveal. Repeat for each extra item. For a clip place the useful action after the fourth panel clears. Skip any price the brief omits.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Keep the camera, masks and changes of scale smooth. |
| Held | Give the subject a clear hold between changes. Keep video playing in the hold. |

**Boil.** Keep the photographed detail and graphic edges steady.

**Line width under a zoom.** Keep fine marks legible at the smallest crop. Scale the print and its border together.

## Motion habits and transitions

Allow about 3.07 s per item. On each cut start with four covered quadrants. Fade them separately in reading order, seven frames apiece at 30 fps. Start the first character at 0.8 s, just before the last quarter clears. Bring the letters from zero scale and opacity to full size over the next 0.97 s, then hold through the beat.

## Type

Use a heavy, condensed white face. Keep the name above its price and protect currency signs, separators and decimal places. Check the reading time in [FRAME.md](FRAME.md).

## Scene features used

For `scene://price-quadrants`, give `media` one `{ assetId }` per photo or clip in order. Match each item to a `{ text }` entry in `labels`, with the supplied price on line two.

Bind `media` in order. Each `labels` entry holds `text` with a line break between name and price. Keep an empty string at a skipped position. A subtle dark wash and short shadow give type contrast. Key each cover locally so the reveal restarts on every shot.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The top left opens first and the bottom right opens last.
2. Each item keeps its own price through the hold. Check every digit against the supplied copy.

## Do / don't

Keep the defining motion when changing the shot count. Avoid a second transition on top of it.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the design with the user's pictures, footage and approved copy. Leave the sample soundtrack and example subjects out.

## Proven on

Picsart Story Maker `ProductsWithPrices` uses 3 photos and 3 text fields. The 9.08 s source and a four-item variation with one video were rendered at 1080 × 1920.
