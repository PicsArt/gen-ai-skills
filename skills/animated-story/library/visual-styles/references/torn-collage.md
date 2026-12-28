# Torn collage

A place, a journey or a natural wonder told in torn coloured paper: hatched cut-outs travel across layered hills and
relief maps, and every edge shows the white core of the sheet. One idea to a shot, hard cuts, paper that never fades.

## Palette

| Role | Colour |
|---|---|
| Sky and far paper | teal `#2b6670`, pale teal `#a9c4bd`, sage `#8ba58c` |
| Night and deep ground | navy `#17324a`, deep teal `#234f5a` with contour lines `#8fb5b0` |
| Map and cards | cream `#efe2c6` with contour lines `#b99f74` |
| Accents | mustard `#dc9f2e` for the sun, terracotta `#b4462a` for the route and title |
| Torn core and rim | `#fbf5e8`, `#f7edd8` |
| Ink | `#1f1a17` |

## The medium

- **Torn sheet:** one jittered path in the paper colour over a second, larger jittered path in the core colour, with
  short fibre strokes across the seam. The white band varies in width; an even one reads as a sticker.
- **Crumple:** on each sheet, `fractal_noise` (`replace: false`, `scale` 16–30, `complexity` 5, `subInfluence` 62,
  `contrast` 0.3–0.9, `brightness` 0.36, a fixed `evolution`), then `noise` 9 with `seedMode: "fixed"`.
- **Height is shadow:** `drop_shadow` with a larger offset and blur the higher a piece sits.
- **Cut-out:** a drawn subject in two or three flat fills, ink hatching clipped to each shape, a pale rim 14–18 px
  wide. The hatching belongs to the piece and moves with it.
- **Map ground:** cream or deep teal paper with nested contour lines, and a dashed route that draws on.

## Motion habits

- **Two rates.** Drawn pieces step at 12 fps in nested compositions; the camera and text slides run at 24 fps.
- **Paper slides, drops or cuts in** and settles at a tilt of 2 to 6 degrees. Nothing fades or dissolves.
- **Layers drift at different speeds** under one slow camera move, near sheets fastest.
- **A flying or walking subject** is a cycle of separate drawn poses, one visible at a time through stepped opacity.
- **Hard cut every 1.5 to 2.5 s,** each to a new ground colour.
- Paper texture and hatching hold still inside their piece; a changing seed makes the sheet boil.

## Type

- **Title:** Abril Fatface in terracotta on a torn cream panel, worn with `roughen_edges` (`border` 5, `scale` 9,
  constant `evolution`).
- **Caption:** Playfair Display Italic in ink on a torn strip.
- **Tag:** Courier Prime Bold in cream on a small ink label, beside a thin selection box or a route point.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Every sheet edge shows an uneven white core and casts a shadow.
2. At least three depths of paper are visible, and the subject overlaps two of them.
3. Mustard and terracotta stay on the sun, route and title.
4. Text sits wholly inside its panel, strip or label at the widest point of its move.
5. The torn bottom of a sheet never lifts into the frame while the camera moves.

## Build with the tools

Build editable shape and text layers with `picsart_scene_patch`, one nested composition per shot. Validate, then use
`picsart_scene_contact_sheet` across every cut and at the end of each slide.

## Do / don't

- **Do** draw the subject in the same paper and ink as its world.
- **Do** let one map, route or tilted card carry each fact.
- **Don't** promise photographic paper creases or engraved portraits; this is drawn paper. A supplied photograph can sit on a
  torn card.
- **Don't** use gradients, glows, soft wipes or a clean vector edge.

## Originality guard

Take the subject, landscape and map from the user's topic, and draw your own cut-outs, routes and layouts. Do not copy
a named artist's collage, a published map or a film's title card.

## Proven on

A 7.5 s bird migration at 1080×1920: a goose over torn hills, a relief map with the sun's path, three tilted cards on
deep teal and a torn title panel. Checked from the exported frames. Not proven: narration, landscape or supplied photographs.
