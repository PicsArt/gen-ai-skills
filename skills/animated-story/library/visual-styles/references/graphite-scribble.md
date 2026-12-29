# Graphite Scribble

A small tender moment scribbled in soft graphite with a few dark pen lines on clean white paper: no colour, no words,
most of the page left empty.

## Look at the demo first

Before drawing, take `picsart_media_video_stills` of this row's `previewUrl` in [the style index](style-index.md), with
`times: [1.5, 4.6, 6.8, 9]`, then the close-up and the night alone at `columns: 1`, `tileWidth: 1280`. Match their line,
scribble, faces and empty paper; never copy the old man, hedgehog or shots.

## Finish

`analog_film_finish` over the whole picture: grain 0.1, paper 0.5, dust 0, vignette 0, tintAmount 0.

## Palette

Paper `#f7f7f5`, pencil `#8b8c90` (soft) `#55565a` `#2f3033` (dark), pen `#1b1b1d`. Nothing else.

## The medium

Build every shape in this order, bottom to top:

1. **Paper backing:** the closed shape filled with the paper colour, so nothing behind shows through.
2. **Tone:** the same shape in soft pencil at opacity 0.1 to 0.26. Leave faces, hands and beards bare.
3. **Scribble:** one back-and-forth line at about -55 degrees, 3.6 px wide, rows 7 to 9 px apart, lifted every few rows.
   It runs past the edge in places and stops short in others. Press harder on the shadow side.
4. **Darkest things only** (a hat, boots, one patch): two more scribbles, turned 24 and -38 degrees, dark then pen.
5. **Contour:** three loose passes a little apart, twice in pencil, then in pen along about half of it.

- **Pencil weight never scales:** a small figure gets the same line width and spacing as a close-up, so fewer strokes.
- **Hair, beard, fur and spikes** are single flicked strokes over the shape.
- **Ground** is a flat bundle of level strokes 7 px apart, only under the figures. Rain is short separate strokes.
- **Night** is the whole page scribbled in several passes at different angles. A lamp or moon is paper left bare.

## The character

Drawn from shapes in side view: a plain bulky body, tiny feet, dot eyes, a big nose, one very dark thing. Each moving
part is its own layer with its pivot at the joint. Draw the close-up separately; do not enlarge the small one.

## Motion habits

- **Drawn on twos:** put the picture in a 12 fps scene. The outer scene stays at 24.
- **The line boils** six times a second: `turbulent_displace` (amount 2.2, size 40, complexity 1) with evolution
  `return math.floor(time*6)*47`; amount 3 on the night, none on rain.
- **Small acting:** a short-stepped walk, a tilt, closed eyes. One kind gesture carries the film.
- **Cut** between a tiny pair on an empty page and a close-up. Inside a shot the camera only drifts, scale 1 to 1.05.

## Type

None. The story reads without words.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. By day, at least half the frame is bare paper.
2. Single strokes show in every tone at full size, and no tone is a flat fill.
3. The darkest scribble is on one or two things, and the eye goes there first.
4. No hue anywhere.

## Build with the tools

Build one 12 fps scene with `picsart_scene_patch`, then place it as a `scene_ref` in a 24 fps scene that carries the
finish. Generate the strokes with a short script; do not write them by hand. Check one full-size still per shot, then a
contact sheet.

## Do / don't

- **Do** keep anything that rides on another thing on the same parent, so they move together.
- **Don't** use gradients, blur, glows, solid black areas or an even, closed outline.
- Not [pen and pencil](pen-and-pencil.md): that one is coloured pencil on cream; this has no colour.
- Not [line-boil sketch](line-boil-sketch.md): that one is bare line; here scribbled tone fills the shapes.

## Originality guard

Keep the characters, place and event the user gave or approved; invent only what they left open. Do not copy a named
illustrator's figures or compositions.

## Proven on

The umbrella: an old man shelters a wet hedgehog, which then rides home on his hat (10 s, 1080×1920, reviewed on
stills). Not proven: talking, a front view.
