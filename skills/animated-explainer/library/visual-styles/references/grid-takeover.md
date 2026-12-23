# Grid takeover

A panorama breaks into tiles one cell at a time, then rejoins as a wide view.

## Palette and colour roles

| Graphic | Colour |
|---|---|
| Grid lines | `#131F24` |
| Optional mat | `#FEF9EE` |

## The medium

Start with a wide view that reads across the canvas. Choose details that still read at tile size.

## Fit the inputs

One clip can play through the entire grid. With three photos and one clip, fill three cells of a 2 × 2 grid and leave the fourth live. For twelve photos, try two pages of six. With photos alone, reveal a full still, then rebuild it from details.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Preserve the clip cadence and keep just one copy of its audio. |
| Held | Each new picture holds in its own cell. |

**Boil.** Keep contours steady.

**Line width under a zoom.** Hold graphic edges at a constant screen width.

## Motion habits and transitions

Open a single moving panorama through staggered cells. Keep the thin rules registered to the grid as the shutters clear. On the next wave, fill individual cells on successive beats, leaving part of the uninterrupted panorama visible. Release the tiles back to the panorama between pages.

## Type

Reserve a full-width opening or closing frame for any longer title. Skip individual tile captions. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

For `scene://grid-takeover`, give `media` one `{ assetId }` per photo or clip in order. Use `backdrops` for the wide views. Allow a beat for each group of up to nine tiles.

Use one continuous background per page. Give neighbouring masks shared boundary coordinates. Stagger the stills above it and hold a thin grid line steady.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. A straight edge in the background stays continuous across empty cells.
2. QC pass 4 — every cell shows either a chosen detail or part of the continuous view.

## Do / don't

Let the video remain continuous behind the pictures. Avoid decoding a separate copy for each cell.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Build the motion as editable scene layers with the user's media. Keep sample artwork, copy and sound out of the result.

## Proven on

Picsart Story Maker `Grid07Audio` uses 9 photos, 3 clips. Its 12.27 s scene has a 7 s preview at 1080 × 1920. The preview is an excerpt.
