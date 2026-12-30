# Pen and Pencil

A storybook drawing: a loose brown pen line, coloured-pencil fills with the strokes showing, and warm paper left mostly
empty. Close-ups of a big quiet face alternate with a tiny figure in a wide space. Only the talk version has words.

## Look at the demo first

Before drawing, take `picsart_media_video_stills` of this row's `previewUrl` in [the style index](style-index.md), with
`times: [0.5, 2.5, 4.5, 6.5, 8.5]`, then the clearest close-up and wide shot alone at `columns: 1`, `tileWidth: 1280`.
Match their line, pencil strokes, faces and empty paper; never copy the child, boat, whale or shots. Compare your first
still of each shot with them.

## Finish

`analog_film_finish` over the whole picture: grain 0.08, paper 0.42, vignette 0.05, dust 0, tintAmount 0.

## Palette

Paper `#f4ead8`, ink `#3b2a22`. Each colour has a darker pencil for its second pass:

- coat `#d9a032` / `#a86f1e`, scarf `#b8503a` / `#84331f`, hair `#6b4430` / `#3f281d`
- wood `#a9714a` / `#6f4329`, sea `#5f8f96` / `#386670`, whale `#6d8ca0` / `#3f5a70`
- skin `#f0c8a4`, blush `#dd7a5c`

**One warm accent** (the coat) stays on the hero in every shot. Everything else is quieter.

**Talk version**, when two people talk or the user asks for white paper and bright colour. It changes only this:

- **Demo:** take the stills of https://pcdn.picsart.com/templates-cdn/5f2029ad-7e4a-4464-b5a8-23938ad2cc56.mp4 instead.
- **Colours:** paper `#fbfaf6`, ink `#1b1a1c`; bright, one per thing: `#e8482c`, `#e8a81c`, `#3f9b52`, `#6cb84a`,
  `#2f62b5`, wood `#c98a4a`, cloud `#a9c4dc`. Finish: grain 0.05, paper 0.25, vignette 0.
- **Fill:** no tint or second pass. One joined back-and-forth scribble over the paper backing, 7 px wide, 9 px apart,
  opacity 0.92, running about 8 px past the edge, with white showing through.
- **Pen:** one uneven line that runs past its own start, with a broken second pass. No hatching or shadow.
- **People:** two, seen from behind, looking at one view. Posture tells the feeling: a point, a lean, an arm round.

## The medium

Build every shape in this order, bottom to top:

1. **Paper backing:** the closed shape filled with the paper colour, so nothing behind shows through.
2. **Tint:** the same shape in its colour at opacity 0.5.
3. **Pencil:** strokes 5 to 6 px wide, 6 to 9 px apart, all in one hand direction (about -50 degrees), in two
   pressures (opacity 0.6 and 0.45). Each bends slightly and runs a few px over the edge or stops short.
4. **Second pass:** the darker pencil, 3 px, twice as sparse, turned 9 degrees.
5. **Pen:** the outline drawn twice, 3 px then 1.5 px, a little apart and not quite closing. Hatch the shadow side.

- **Hair** is a pencil mass under 80 or more thin pen strands. 20 to 30 more fly off the head on their own layer.
- **Water, rain and spray** are loose bundles of strokes on bare paper, never a filled area.

## The character

Drawn from shapes with no rig: a big head, tiny dot eyes set low, a very small nose and mouth, hatched blush cheeks, a
simple coat. Each moving part is its own layer with its pivot at the joint. Draw the close-up head separately; do not
enlarge the small one.

## Motion habits

- **Drawn on twos:** put the picture in a 12 fps scene. The outer scene stays at 24.
- **The line boils** six times a second: `turbulent_displace` (amount 1.6, size 46, complexity 1) with evolution
  `return math.floor(time*6)*47`; amount 3 to 4 on water and loose hair.
- **Small acting:** a head tilt, a breath, a blink. Hair and scarf never stop moving.
- **One big quiet event** per film, slow in and slow out.
- **Cut** between close and wide. Inside a shot the camera only drifts, scale 1 to 1.05.

## Type

Plan `words` as `none`: the story reads without them, with no voice. The talk version plans `captions`: one short
lower-case line at a time in Gochi Hand, in ink, 70 to 92 px at 1080 wide, above the speaker with one small curved tail
and no bubble. It writes on in under 1 s and goes before the reply.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. In wide shots at least half the frame is bare paper.
2. Pencil strokes are visible in every fill at full size.
3. The hero's coat is the first colour the eye finds (not in the talk version).
4. The feeling reads from the face alone in each close-up; in the talk version, from posture alone.

## Build with the tools

Build one 12 fps scene with `picsart_scene_patch`, then place it as a `scene_ref` in a 24 fps scene that carries the
finish and the camera. Generate the strokes with a short script; do not write them by hand. Check one full-size still
per shot, then a contact sheet.

## Do / don't

- **Do** keep anything that rides on another thing on the same parent, so they move together.
- **Don't** use flat fills, gradients, blur, glows, pure black or an even, closed outline.
- Not [line-boil sketch](line-boil-sketch.md), which is pencil line drawn on stroke by stroke, or
  [watercolour storybook](watercolour-storybook.md), which is wet washes.

## Originality guard

Invent the child, the place and the event. Do not copy a named illustrator's figures or compositions.

## Proven on

The rower: a child in a yellow coat rows an empty sea, is lifted by a whale and falls asleep on its back (9.5 s,
1080×1920, reviewed on stills). The talk version: a grandfather and a girl on a bench talk about a tired cloud (9 s, two
shots, 1080×1350).
