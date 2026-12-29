# Crayon Night

A rainy night in thick wax crayon: loose near-black outlines, navy and lavender all around, and one place whose
windows glow coral and amber. One held view, small calm people, falling rain, and a short lyric line at a time.

## Look at the demo first

Before drawing, take stills of this style's `previewUrl` ([style index](style-index.md)) with
`picsart_media_video_stills`. Note the figure height, view, line weight, face detail, glow and texture. Draw to them.

## Finish

`analog_film_finish` over the whole picture: grain 0.08, paper 0.4, dust 0, vignette 0, tintAmount 0.

## Palette

- night `#232b52`, its dark `#171d3a`, slate `#3a4672`, strokes on it `#4a5790` and `#7880c0`
- lavender `#b3a8e0` for roofs, awnings, frames and scribbles
- outline `#0e101d`
- light: coral `#ea6340`, amber `#ffac55`, lamp yellow `#ffdc86`

**Only lit things are warm:** windows, lamps and their reflections. One or two small accents (a red umbrella, a
yellow coat) mark who matters.

## Framing

One straight, front-on view of one lit place: a shopfront, a boat, a kiosk, a porch. It fills the middle third, open
night sits above it for the words, and wet ground or water below holds the reflections. People are 9 to 13% of the
frame height.

## The medium

- **Big areas** (sky, water, walls): a paler under-colour, the colour over it with
  `{"tip":"pastel","size":8,"coverage":0.85}`, then many short plain strokes, one tone lighter and one darker, at
  0.35 to 0.55 opacity, all leaning one way. `roughen_edges`: border 4, scale 8, complexity 3. A chalk or bristle
  brush on a large fill turns into regular stripes like woven cloth.
- **Small shapes:** a paler or darker under-colour, then the colour with
  `{"tip":"chalk","size":11,"coverage":0.86,"angle":-30}`, then a few loose scribbles that stay inside the shape.
- **Outline:** two loose chalk passes, 6 to 11 px, that miss each other a little, over a solid stroke of 0.62 of the
  width at 0.88 opacity. Without the solid stroke, upright lines lose their paint.
- **Glow:** a radial gradient on `blendMode: "screen"` over each window and lamp, 1.5 to 3 times its size, opacity
  0.4 to 0.75.
- **Rain:** plain strokes in `#d6d2f4` at three sizes, 3.5, 5 and 7 px wide, with `roughen_edges`. No brush.

## The character

Small and simple, in side or three-quarter view: a round head, dot eyes, a scribbled red cheek, a striped jumper or a
plain coat as one shape. They read, hold a cup or look out. Head and arm turn on their own joints.

## Motion habits

- **The camera holds.** The rain carries the picture, the largest drops fastest.
- **Small loops:** the head tilts 3 degrees, eyes blink, lamps flicker a little, reflections sway, rings open on the
  water, smoke climbs.
- **A gentle boil** on outlined things only: `turbulent_displace`, amount 5, size 60, stepped 4 times a second. The
  sky, water and rain do not boil.

## Type

IM FELL English, about 76 px on a 1080 px wide frame, cream `#f7ecd2`, lower case, centred in the open night. One
line of 3 to 6 words at a time, 2 to 2.5 s each, fading in and out in 0.35 s. With a song, follow its lines.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Next to a still of the demo, the frame matches in line weight, texture, glow and figure size.
2. Every outline is whole, uprights included, and looks drawn twice.
3. Large areas read as crayon strokes, not as stripes or cloth.
4. The lit windows are the first thing seen, and the words are clear through the rain.

## Build with the tools

Build one scene with `picsart_scene_patch`, back to front: sky, far houses, ground or water, reflections, the lit
place with its people, glows, rain, words. Place it as a `scene_ref` that carries only the finish.

Live brushes on every frame make the export fail. Paint each part once and export it as a still, then animate the
pictures; keep glows, rain, eyes and words live. Stills have no transparency: export the parts sheet on white and on
black and work out the alpha from the pair. A picture's origin is its top-left corner, so shift anything parented to
it, such as eyes. Put a rocking thing and all its parts on one empty parent. Check full-size stills for texture and
faces, then a contact sheet.

## Do / don't

- **Do** keep the night quiet and let one place glow.
- **Don't** use thin clean lines, flat fills, daylight, fast cuts or camera moves.
- Not [chalky-gouache](chalky-gouache.md): that one is a wide landscape with no outlines, black or glows. Not
  [storybook-dusk](storybook-dusk.md): that one is smooth shaded paint.

## Originality guard

Invent the place, the people and the words. Do not copy a named illustrator's picture or composition, and do not use
a real song's lyrics unless the user has the rights.

## Proven on

A houseboat in the rain: a reader and a cat in a lit window, a child under a red umbrella (8 s, 1080×1920, exported
as MP4 and checked on stills). Real wax pressure is only approximated. Not proven: talking, walking, daylight, several shots.
