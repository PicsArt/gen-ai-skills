# Pen and wash

A small comic tale in loose black pen and dry watercolour on white paper. Lines overshoot their corners, colour
slips off the line, most of the wall stays empty, and one absurd thing happens.

## Finish

`analog_film_finish` over the whole picture: grain 0.07, paper 0.35, dust 0, vignette 0.05, tintAmount 0.

## Palette

Ink `#2b2624`. Paper wall `#f6f1e8`, floor shadow `#cfc6ba`. Muted locals: skin `#e9bd9c`, mustard `#d9a441`, slate
`#5f7f80`, sage `#8fa579`, clay `#b9734f`, warm grey `#77706b`, hair `#d8d2c8`, water `#8fb3b8`. **The hero is one
brick red**, `#c4674a` over `#dc8a5e`, kept for the thing the story is about.

## The medium

- **Pen:** cut each outline into 2 to 4 strokes that overshoot or stop short, 4 to 5 px at 1080 wide, varied by a
  fifth, round caps, opacity 0.95. Go over about a third of it again with a thinner line.
- **Wash:** the same shape, no outline, set about 6 px right and 5 px down from its line. Bottom to top: a flat fill
  mixed 16% toward paper at 0.92; a dry chalk brush in the full colour (size 7, coverage 0.8, streaks 0.35, opacity
  0.55); a darker chalk brush down one side only (size 9, coverage 0.62, opacity 0.55).
- **Line boil:** `turbulent_displace` (amount 2.6, size 46, complexity 1) on set pieces and lettering, evolution
  `return math.floor(time * 6) * 47`. Leave it off the figures.
- **Place:** one loose floor line, one grey-brown shadow per object, no background scenery.

## The character

Drawn from shapes with no rig: tall, long thin legs, a big head, a few scribbled wisps of hair, round white eyes with
dot pupils, thick brows, a small mouth. Each part is its own layer with its pivot at the joint. Bend elbows and knees
from where the hand and foot must be, and keep planted feet still. Swap mouths, never morph them.

## Motion habits

- **On twos:** the drawing runs at 12 fps inside a 24 fps picture. **The camera stays still.**
- **Things pop in** part by part to 1.12 of their size, then settle. Stems and strings are drawn on with `trim`.
- **Anticipate, then react:** a lean before the event, wide eyes and lifted brows after it, a blink in every hold.
- **A small second joke** lands last: something loose falls on a pet or a hat.

## Type

Patrick Hand SC, 210 to 270 px at 1080 wide, one or two words, tilted 3 to 5 degrees: grey wash letters `#8f867c` over
a paler copy `#cbc2b6` set 9 px right and 8 px down. It sits on the empty wall, behind the figures.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The empty wall is the stage. Keep it blank, and make the figure or the event big enough to hold the frame.
2. Colour visibly slips off the line, and line ends overshoot or leave gaps.
3. One brick-red thing, and the eye goes to it.
4. The figure is in frame from the first frame, and its face reads at phone size.

## Build with the tools

Build the drawing as one 12 fps scene with `picsart_scene_patch`: wall, floor, lettering, shadows, set pieces, figure,
event. Place it as a `scene_ref` in a 24 fps scene that carries the finish. Check stills of the lean, the event and the
reaction, then a contact sheet.

## Do / don't

- **Do** leave lines unfinished, and put the time into poses and faces.
- **Don't** close every outline, fill the wall, use gradients, glows or a drifting camera.
- Not [misty watercolour](misty-watercolour.md): that one is a fine brown line, mist and changing light. Not
  [line-boil sketch](line-boil-sketch.md): that one is pencil outlines with no paint. Not
  [quiet ink](quiet-ink.md): that one is hatched, flat in colour and sober.

## Originality guard

Invent the cast and the joke. Do not copy a named illustrator's figures, handwriting or compositions.

## Proven on

The giant flower: an old man waters a pot, a flower shoots up past him, and a petal lands on the cat (8 s, 1080×1920,
reviewed on stills).
