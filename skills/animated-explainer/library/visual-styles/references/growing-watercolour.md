# Growing watercolour

A quiet everyday tale in fine transparent watercolour with no ink lines, not anime. Each painting grows across bare
cream paper in wet, ragged washes. The paintings are generated pictures, so this style costs picture credits. The
growing, the movement and the words are an editable scene and cost none.

## Look at the demo first

Open the `growing-watercolour` row's `previewUrl` in [the style index](style-index.md) with
`picsart_media_video_stills`, `times` 1, 2.5, 5, 9, 11, 20. Note how much paper stays bare, how small the people are,
and how ragged the paint's edge is as it spreads. Take the look, never its people, place or story.

## Finish

`analog_film_finish` once, over the whole picture: grain 0.05, paper 0.35, dust 0, vignette 0, tintAmount 0.

## Palette

Paper `#fdf3e6`, words `#34424f`, words at night `#fbeecb`. Muted sage greens, slate blues and warm stone, with one or
two bright accents the story follows (a red kite, a mustard raincoat). Dusk is a `#7d86a8` layer in `multiply`, up to
0.55. Lamplight is `#ffd98a`.

## Pictures

The cast is `poses`, but every shot is one whole painting, people included. Draw no base for a new character, and never
place one as its own layer. In the opening painting, and whenever the painting before does not show a character, pass
their saved or ready-made picture, or else the last painting they are in, just before the style picture.

Take [the style picture](animated-story-flow.md#the-style-picture) at 5 s, not at the times given there: the paper is
still bare then. Every new painting passes it last. An edit passes only the picture it changes. Fill in the brackets:

- **First painting:** "Painted by hand in fine transparent watercolour on plain cream cold-pressed paper. [Place, who,
  where in the frame], natural everyday proportions, small in the picture, not anime. No pencil or ink outlines: form
  made only by washes, soft wet edges and fine brush detail. The edges break into loose dry-brush strokes that fade to
  bare paper. The top quarter stays empty bare paper. No text, no signature, no frame." For an opening that starts
  small, ask for a vignette in the middle of the sheet.
- **Its scenery:** an edit of that vignette: "Continue this same watercolour outward on the same sheet: [what lies
  around]. Keep the painted middle unchanged."
- **Next painting:** the painting before it is the first reference: "A new painting by the same hand as the first
  reference, the same paper and paint handling, the people and clothes as in the references. [Place, action, framing.]"
  End it like the first.
- **Same view, new light:** an edit: "The same painting at [night]. Keep every shape in place."
- **Anything that moves on its own** (a kite, a cloud, a front tree): alone on bare paper, then cut out.

Before building, compare hats, hair, clothes and sizes between paintings, and look for ink outlines.

## Motion habits

Sizes are for a 1080×1920 frame.

- **The painting grows:** mask it with 5 to 11 white irregular blobs, radius 300 to 600. Each scales 0 to 0.55 in the
  first third of its time, then to 1, over 0.9 to 1.3 s. Start at the people and work outward, 0.1 to 0.3 s apart.
- **Wet edge:** each blob has `turbulent_displace` (amount 70, size 130, complexity 3, its own evolution), then
  `gaussian_blur` 12. Never fade a blob in. Make the mask 200 px larger than the picture on every side.
- **No gaps:** the whole painting fades in over the last 0.7 s of its growth.
- **Next shot:** five big blobs of bare paper flood the old painting in 0.8 s, then the new one grows. For a change of
  light, grow the new painting over the old one from the top down. Hide every later layer until its turn.
- **Living picture:** one slow push, scale 1 to 1.05, per shot. Only front plants and water sway: a second copy with
  `turbulent_displace` (amount 8, size 260, complexity 1, evolution `time * 60`) behind a soft mask. Paint 40 px
  past the frame on every side so no edge shows.
- **Small life:** clouds drift 3 to 5 px a second, smoke puffs, a lamp breathes, a cut-out swings about 5 degrees.

## Shots

Three to five shots of 4 to 8 s. Let each painting finish growing and rest for at least 2 s. The accent leads the eye
from shot to shot and closes the story.

## Sound

Solo piano or soft strings, with wind, water and birds from the place.

## Type

Cormorant Garamond SemiBold Italic, about 70 px, one short line per shot on the bare paper or sky. It fades in over
0.6 s once the painting has grown, and out over 0.4 s. Name another soft serif italic when the script needs one.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Halfway through its growth, the painting has a ragged wet edge on bare paper: no circles, straight edges or holes.
2. The people are the same in every painting, small, with natural proportions.
3. No ink outline anywhere, and nothing covers the words.
4. Nothing from a later shot shows early.

## Do / don't

- **Do** leave paper bare. **Don't** wipe or crossfade between paintings, or bend people with the sway.
- Not [painted in](painted-in.md): that one is drawn shapes with ink and hatching, and needs no generated pictures.
- Not [misty watercolour](misty-watercolour.md) or [watercolour anime](watercolour-anime.md): those have ink lines.

## Originality guard

Invent the people and the place. Do not name or copy an illustrator, a picture book or a film.

## Proven on

The lost kite: a grandfather and a child lose a kite, search a wood and a shore, and a lighthouse beam finds it
(26.5 s, 1080×1920, reviewed on stills).
