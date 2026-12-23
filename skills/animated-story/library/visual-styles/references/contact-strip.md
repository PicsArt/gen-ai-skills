# Contact strip

A strip of photos or short clips advances in measured steps under a fixed pointer. Each stop gives a single frame the floor.

## Palette and colour roles

Keep the source colours. These swatches belong to the surrounding graphics.

| Role | Colour | Its one job |
|---|---|---|
| Ground | `#19171A` | Page |
| Film | `#080807` | Strip |
| Ink | `#FFF8E7` | Type and perforations |
| Accent | `#FB4932` | Selection cue and its caption |

## The medium

Set an odd number of windows across the width, with the centre one fully visible and neighbours peeking in.
Leave the same gap after every frame. Carry the perforations with the strip.

## Rates

| Rate | What moves |
|---|---|
| Full frame rate | Film, holes and media |
| Held | Pointer and heading |

**Boil.** Keep every edge steady. Let footage play at its own cadence.

**Line width under a zoom.** Move the perforations at fixed size.

## Motion habits and transitions

Hold one view, then pull the strip by exactly one frame plus its gap. Ease into the next stop.
Keep the pointer fixed and let each video reach its key action during the hold. For a loop, repeat enough
edge cells to match both sides of the opening frame. Avoid crossfades and direction changes.

## Type

Set a compact uppercase title above the film. Place any changing caption below the pointer, updating it at rest. Allow the reading time in [FRAME.md](FRAME.md).

## Scene features used

Give the pictures and perforations identical position offsets. Keep one independent media reference per source.

For a separate cut between full-frame shots, use `design_film_advance` or the Film advance fallback in custom-transitions.

## Frame checklist

Add these checks to [FRAME.md](FRAME.md).

1. The pointer meets the middle of the chosen image at every hold.
2. Both partial neighbours are present at the loop seam.
3. QC pass 3 — watch all stops for clipped faces or gaps.

## Do / don't

Use adjacent frames to preview the sequence. Keep each caption tied to its centre frame.

Follow the [shared timing and finish rules](recipe-template.md#rules-that-hold-for-every-recipe).

## Originality guard

Use the customer’s sequence. Keep film markings generic and omit fictitious dates.

## Proven on

Colour Studies advances between headphones, a flower and a portrait. The five-second preview was rendered at 720 × 900, 24 fps.

**Not proven** — Clips with synchronised dialogue.
