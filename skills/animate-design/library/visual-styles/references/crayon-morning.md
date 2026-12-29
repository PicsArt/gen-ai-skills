# Crayon Morning

A cosy, funny little cartoon in crayon and brown ink: a round-headed character with huge shiny eyes in a fully drawn,
sunlit room. Quick cuts, big faces, one small mishap and a laugh at the end.

## Look at the demo first

Before drawing, take `picsart_media_video_stills` of this row's `previewUrl` in [the style index](style-index.md), with
`times: [0.7, 2.9, 4.0, 5.2, 7.5]`, then the wide room and the last close-up alone at `columns: 1`, `tileWidth: 1280`.
Match their line, crayon grain, faces and light; never copy the child, cat, kitchen, pancake or shots.

## Finish

`analog_film_finish` over the whole picture: grain 0.06, paper 0.4, vignette 0.45, dust 0, tintAmount 0.

## Palette

- ink `#4a2a1b`, cream `#f6e6c4`, honey wall `#e8b160`, wood `#a8683a`
- rust `#c4622f`, olive `#7d7f3c`, denim `#4f6f8f`, charcoal `#5d5a5c`
- skin `#f3c79d`, cheeks and nose `#e2654a`, hair `#4a2c20`

**One small red accent** (`#b93a2b`: a hair clip, a button) stays on the hero. Warm colours fill most of the frame.

## The medium

Build every shape in this order, bottom to top:

1. **Solid fill** in its colour, so nothing behind shows through.
2. **Light crayon:** rows about 6 px wide and 9 px apart in a third lighter tone, opacity 0.4. Rows bend a little, vary in
   length and break up.
3. **Shade:** a third darker rows on the side away from the window only, turned 12 degrees.
4. **Flecks:** a few thin cream rows, 2 px, broken often.
5. **Ink contour:** a thin whole line with a heavier, broken one over it, about 3 px.

- Turn the rows with the form: down a curtain, along a table, across a wall.
- **Hair** is one dark mass under 100 or more thin strands, dark and light, with a ragged fringe and loose flyaways.
- **Window light:** pale yellow panes with the bars left out, `soft_light` or `overlay` at about 0.6, slanting over wall,
  table and face.

## The character

Drawn from shapes with no rig, about 3 heads tall. A big round head, tall near-black eyes with one large and one small
white glint, a brown glow low in the eye, scribbled coral cheeks and nose, thick short brows, simple striped or denim
clothes. A pet or toy is the straight man. Draw a new head for each expression: calm, surprised, laughing with shut eyes.

Parent the glints and pupils to the eye layer, so a blink (`scale` y to 0.08, pivot at the eye) closes everything.

## Framing

A shot lasts 1 to 3 s and changes size every time: the wide room, an extreme close-up of the eyes, the object alone over
a turning burst of crayon rays, the reaction, then a held close-up of two faces. Fill the room: curtains, shelf, jars,
plant, mug with steam.

## Motion habits

- **Crayon boils** eight times a second: `turbulent_displace` (amount 1.5, size 40, complexity 2) with evolution
  `return math.floor(time*8)*47`. Double the amount on rays and light.
- **Snappy acting:** a dip before each action, a stretch on it, brows and eyes first. Squash whatever is hit.
- **Laughing** is a quick bounce of the head and shoulders with a slow tilt, never a still face.
- **The camera** only pushes in, scale 1.02 to 1.08. The energy comes from the cuts.

## Type

None. The joke reads without words.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Crayon rows show in every fill at full size, and no area is flat or blotchy.
2. Window light falls across the room and the hero in every indoor shot.
3. The feeling reads from the eyes and brows alone.
4. No two shots in a row have the same size.

## Build with the tools

Build the film as one scene with `picsart_scene_patch`, then place it as a `scene_ref` in a scene that carries the finish
and the push-ins. Generate the crayon rows with a short script; do not write them by hand. Check one full-size still per
shot and every blink half shut, then a contact sheet.

## Do / don't

- **Do** end on a held, happy close-up.
- **Don't** use a noise layer for texture (it turns into camouflage blotches), blur, neon, pure black or night light.
- Not [pen and pencil](pen-and-pencil.md): that one is quiet, dot-eyed and mostly bare paper; this fills the frame.
- Not [storybook dusk](storybook-dusk.md): that one is soft paint with no outline and one still view.
- Not [crayon night](crayon-night.md): that one is a calm, rainy night in thick wax crayon.
- Not [hand-drawn film](hand-drawn-film.md): that one is clean flat figures on painted sets.

## Originality guard

Invent the character, the room and the mishap. Do not copy a named illustrator's figures or compositions.

## Proven on

First pancake: a child tosses a pancake and it lands on the cat (9 s, 1080×1920, reviewed on stills of the export).
Not proven: walking, turning the head, fluid full-body acting. Cut around them.
