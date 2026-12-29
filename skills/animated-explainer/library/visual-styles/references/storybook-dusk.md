# Storybook Dusk

One quiet picture-book moment at dusk, in thick, softly shaded gouache: a small character in side view on a high
place, big peach clouds behind, a hazy lit valley below, and a few white hand-lettered words in the open sky.

## Look at the demo first

Before drawing, take stills of this style's `previewUrl` ([style index](style-index.md)) with
`picsart_media_video_stills`. Note the figure height, view, line weight, face detail, empty space and texture. Draw to
them.

## Finish

`analog_film_finish` over the whole picture: grain 0.06, grainSize 1, paper 0.14, dust 0, vignette 0.08, tintAmount 0.

## Palette

- sky, top to bottom `#7184bd` `#93a0cd` `#c3a9bd` `#e0a894`
- clouds: lit `#ffd2ab`, body `#f6b592` `#e39a86`, underside `#b98799`
- far valley `#8a93c0` `#6572aa` `#4f4d80`, its lights `#fbe3a0`
- near roofs and walls `#4a2f50` `#7b5262` `#b0603f`, deepest dark `#24142c`
- character: skin `#eeb592`, cheek `#e2705e`, plum `#54324f`, cream `#e9dcc0`, and one warm coat `#c98e3b`

## Framing

One held side view: the character is 30 to 35% of the frame height, just below the middle, dark roofs crowd the bottom
edge, and the top third stays open for the words.

## The medium

- **A painted form, top first:** thin broken detail lines, a dark tint on the shadow side, a light tint on the lit side,
  a light and a dark chalk coat (opacity 0.4 and 0.32, coverage 0.4, crossed by 50 degrees), then solid paint.
- **Edges and mottling on every layer:** `roughen_edges`, border 2 to 3 on the character and up to 10 on clouds, scale
  9 to 30; `fractal_noise` with `replace: false`, scale 9 to 16, contrast 1.05, brightness 0.47.
- **Lines:** no outline round a form. Seams, ribs, planks and tiles are dry strokes in a darker tone of the same paint.
- **Sky:** a gradient under soft, short bristle dabs at opacity about 0.3.
- **Clouds:** overlapping blobs, each with a smaller, lighter blob up and to the left, painted with a `pastel` tip and
  `flow: "around"`. A large chalk fill shows as regular stripes on sky and clouds.
- **Distance:** paler and bluer, never blurred, with dots of window light.

## The character

Drawn from shapes, about 3 heads tall: a big head in profile, one dark eye with a white glint, a coral cheek and nose, a
simple coat, short legs. Each part is its own layer, parented, with its pivot at the joint.

## Motion habits

- **One slow push-in** per shot, scale 1 to 1.045, on an empty parent of every layer.
- **Wind carries the shot:** coat, hair, scarf or tail wave point by point, `sin(time * w + position * k)`, still where
  they are attached and widest at the free end.
- **The body barely moves:** a sway of about 1 degree, and a blink every 3.7 s by scaling the eye.
- **Behind:** clouds drift 2 to 3 px a second, birds flap, and one far thing turns or lights up.

## Type

Just Another Hand in capitals, about 118 px on a 1080 px wide frame, `#fffaf0`, two centred lines in the open sky, each
fading in 0.45 s after the last. Name another hand-lettered font when the script needs one.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Next to a still of the demo, the frame matches in figure size, view, line weight, face, texture and empty space.
2. Every form has a lit side and a shadow side, and none has an outline.
3. No stripes on the sky or clouds at full size.
4. The words sit on open sky, clear of clouds, and the face stands out against what is behind it.

## Build with the tools

Build one scene with `picsart_scene_patch`: sky, clouds, far valley, near roofs, the high place, character, birds,
words. Make it 60 px larger than the frame and place it as a `scene_ref` with `fit: "none"` that carries only the finish.
Check full-size stills for texture, then a contact sheet for motion.

## Do / don't

- **Do** keep to one place, one character and one small feeling per shot.
- **Don't** use black, neon, glossy light, a front view, quick camera moves or the `watercolor` effect.
- Not [watercolour storybook](watercolour-storybook.md): that one is thin wash with an ink line; this is opaque and shaded.
- Not [chalky gouache](chalky-gouache.md): that one is flat landscape with tiny people; here one shaded character leads.
- Not [painted](painted.md): that one is thick oil strokes everywhere; here the strokes stay soft inside clean shapes.

## Originality guard

Invent the character, the place and the words. Do not copy a named illustrator's characters or compositions.

## Proven on

The kite: an old man on a knoll holds a kite over a valley of windmills (10 s, 1080×1920, reviewed on contact sheets).
Not proven: talking, walking, more than one character.
