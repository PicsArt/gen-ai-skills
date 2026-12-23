# Tile editorial

The headline, image reveal and change of look all share the same grid.

## Palette and colour roles

Keep the original media available. These colours apply to the graphics.

| Role | Colour | Its one job |
|---|---|---|
| Paper | `#FFF6E2` | Title surface |
| Ink | `#292319` | Grid rules |
| Scarlet | `#F32D20` | Emphasis |

## The medium

Choose two images or clips with compatible framing. A single photo can go from a wide view to a detail. Keep one continuous media layer under the grid so every cell shares a clock.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Media, framing and eased motion. |
| Held | Type between moves and the base palette. |

**Boil.** Keep edges steady. Let the source play at its own cadence.

**Line width under a zoom.** Keep edge widths proportional to the short side of the canvas.

## Motion habits and transitions

Lay four columns by five rows over the full frame. After the opening read, remove the twenty paper cells in a shuffled order over 0.7 s. Use `tile_mosaic` with four columns, five rows and random order on the next cut. Replace the cells in a different order before bringing back the title.

## Type

Set one short word in condensed bold and the second in a contrasting italic. Clear both before faces appear. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

Use one shape layer with local opacity keys per cell. Let neighbouring fills overlap by a pixel. Use a track for the two main media slots and a thin rule layer over both.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The reveal starts on the type grid.
2. The subject stays continuous behind the tiles.
3. QC pass 4 — check the last paper square and the return of the title panel.

## Do / don't

Avoid a separate decoder per tile. With a single view, skip the middle change.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Use the supplied material and wording. The example is a motion reference only.

## Proven on

Two looks change behind a four-by-five grid. The preview runs for 6 seconds at 540 × 960, 30 fps.
