# Crayon Fable

A funny grown-up fable in scratchy crayon: caricature people with long red noses and big coats, outdoors under a pale
sky, and one heavy charcoal word that behaves like a real object. Fast cuts, few words, a dry joke at the end.

## Look at the demo first

Before drawing, take `picsart_media_video_stills` of this row's `previewUrl` in [the style index](style-index.md), with
`times: [1.2, 2.0, 2.6, 3.9, 5.8, 8.5]`, then the group and the close-up alone at `columns: 1`, `tileWidth: 1280`.
Match their scratches, line, faces and lettering; never copy the people, goose, coast, word or shots.

## Finish

`analog_film_finish` over the whole picture: grain 0.07, paper 0.5, vignette 0.12, dust 0, tintAmount 0.

## Palette

- sky `#ebe6d6`, hills `#aebfae` and `#8fa99a`, sea `#6b8c90`, grass `#8a8340`
- coats rust `#a9492c`, plum `#5b3f4c`, olive `#5d6148`, one yellow `#e6b325`; scarf teal `#2f6f73`
- skin `#efb99a`, nose `#df4a2c`, hair `#c9c6bd`, line `#2c2220`, charcoal `#262122`

Muted land, flat daylight, one bright coat; near-black only for the word.

## The medium

Build every shape in this order, bottom to top:

1. **Solid fill** in its colour.
2. **Dark scratches:** the fill at 0.72 brightness, opacity 0.5. Straight or barely bent, 16 to 64 px long, about 3 px
   wide, all roughly along the form with 14 degrees of scatter. About one per 520 square px.
3. **Light scratches:** the fill at 1.22 brightness, opacity 0.55, as many again.
4. **Shade:** more dark scratches over the right third only.
5. **Flecks:** a few pale dashes, 4 to 14 px, at any angle.
6. **Line:** thin `#2c2220`, about 2.4 px, broken in places, with a fainter second pass 1 to 2 px off.

Close-ups take fewer, wider, longer scratches. Hills and sea have no line. Grass is loose blades and pale dashes.

## The character

Drawn from shapes with no rig, about 4 heads tall. Give every person a different outline: tall and narrow, small and
bearded, round.

- **Nose:** a long red wedge, half a head or more, pointing where the person looks.
- **Eyes:** two white circles touching the nose, ringed in grey-violet, small coloured iris, thick angry or worried brows.
- **Cheeks:** a soft red patch under many red dots. **Mouth:** tiny, or a small dark hole.
- **Hair:** a flat mass under 100 or more thin strands, with long flyaways.
- **Body:** a boxy coat to the shins, seam and buttons, ribbed scarf, thin dark legs, laced boots.

Parent the pupils to the eyes. For a blink, hide the whole eye and show the skin-coloured lid under it.

## Framing

A shot lasts 1.5 to 2.5 s. Jump between sizes: the group low under a huge empty sky, one face filling the frame, a low
wide with work going on, a tiny figure far off.

## Motion habits

- Play the drawn scene at 12 fps. It boils six times a second: `turbulent_displace` with evolution
  `return math.floor(time*6)*47`.
- **The word flies:** far and small, then across the whole frame in under 0.75 s. Cut on it.
- **Impact:** blink, a jolt of the whole picture, black crumbs flying off.
- **Acting is keyed by hand**: a push, a sit, a blink. Poses change within 0.25 s, then hold; the crowd moves only eyes and heads.
- Scarf and flyaways always blow in the wind. The camera slowly pushes in, tracks or pulls out.

## Type

The word is the prop. Draw it from thick strokes with ragged ends: near-black, covered in grey scratches, uneven capitals,
one short word of 3 to 7 letters. It keeps its shape and weight while people push, sit on or run from it. A second line,
if any, is small, in the same hand.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Scratches show in every fill at full size and follow the form.
2. Each person is known by outline alone.
3. The word is the darkest thing in the frame and reads at once, except while it rushes the camera.
4. Hands, feet and the word really touch.

## Build with the tools

Build the film as one 12 fps scene with `picsart_scene_patch`, then place it as a `scene_ref` in a 24 fps scene that
carries the finish. Generate scratches and strands with a short script; do not write them by hand. Keep the whole scene
under 6 MB: fewer scratches far away and in the background. Draw the close-up head separately. Check a full-size still
per shot and each blink, then a contact sheet.

## Do / don't

- **Do** let the word do one physical thing, and end on a quiet, absurd picture.
- **Don't** use glows, gradients, a font for the big word, pretty faces or a noise layer for texture.
- Not [crayon morning](crayon-morning.md): that one is a cute, big-eyed child in a warm sunlit room, with no words.
- Not [pen and pencil](pen-and-pencil.md): that one is tender and mostly bare paper.
- Not [quiet ink](quiet-ink.md): calm dark hatching, neat cream capitals. Not [crayon night](crayon-night.md): still, rainy.

## Originality guard

Invent the people, the place, the word and the joke. Do not copy a named illustrator's figures or compositions.

## Proven on

A word lands on a coast, and a woman and her goose push it into the sea and fish from it (9 s, 1080×1920, silent,
reviewed on stills of the export). Not proven: talking, walking, turning the body, rubble, crowds of more than four.
