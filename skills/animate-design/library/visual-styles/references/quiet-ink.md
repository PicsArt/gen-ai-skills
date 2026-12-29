# Quiet ink

A still, calm ink drawing that breathes: an uneven hand-inked outline with hatching, flat muted colour, one
person or place per shot and a few hand-lettered words. Not [flat-ink-cast](flat-ink-cast.md): there the line is
even and the fills are clean; here the line wanders, shade is hatched and the paper shows.

## Palette

Ink `#15191b`; cream `#f0e3c6` for the lettering and light; night teals `#1d3f46`, `#1f484e`, `#2f5f63`; olive
`#3b4932`; rust `#b5492b`; wood `#80593a`. **Ochre `#d9982f` is the one accent**, kept for one thing the eye should
find (a scarf, a lit lamp). Every fill is flat and muted; no gradient.

**Daylight version**, when the story is outdoors by day or the user asks for it lighter. Same ink, cream and ochre:

- **Colours:** sky in flat bands, `#567f8c` to `#94aea3`; cloud `#ece0c4` shaded `#9fb0ac`; far hills `#5d7f7c`; grass
  `#6f7a3a` to `#4f5e30`, blades `#36432a` to `#a39a50`; cloth `#efe5cb`, `#b5492b`; skirt or coat `#4d5b3f`.
- **Line:** thinner on a wide view, 2 to 3.6 px at 1080 wide; 4 to 4.6 px on a close subject.
- **Shade:** a darker flat shape first, then the hatching over it, and a flat shadow on the ground.
- **Texture:** grass is hundreds of tapered blades, small and pale far off, tall and dark in front. Cloth is stripes or
  checks that bend with its folds.
- **Views:** a wide shot with a small figure under a big sky, then a close view from above.

## The medium

- **The line is a filled shape, not a stroke:** a thin polygon along the contour whose width wanders and tapers to
  nothing at both ends.
- **Shade is hatching:** short tapered ink strokes in one direction, clipped to the shaded side.
- **The drawing never quite holds still:** a `turbulent_displace` on the figure layers with `amount` about 2.2, `size`
  40, `complexity` 1 and `evolution` stepped by `math.floor(time*6)*47`, so each drawing holds for two 12 fps frames.
- **Finish:** the `analog_film_finish` look at `grain` 0.16, `paper` 0.22, `dust` 0, `vignette` 0.12.

## The character

Build with [shapes-character](shapes-character.md).

- **Proportions:** about 6 heads tall, a big coat or jumper as one simple mass, small hands and shoes
  (ours, tune by render).
- **Shapes:** each part is a flat fill, then its hatching, then its ink line on top; the hair is one mass with a few
  ink strands.
- **Face:** soft eyes with a small highlight and a relaxed lid, level brows, one nose line, a faint closed smile: at
  ease, even when the words are sad. Brows raised at the inner ends or a flat mouth read as gloomy; an open grin is too
  loud. Or seen from behind, with no face.
- **Controls:** `blink`, eyes resting shut for about 1 s, a slow head tilt of a few degrees, and one loose thing that moves (scarf, steam, hair).

## Motion habits

- Shots hold for about 4 s with one small action each: a blink, a tilt, a scarf in the wind, a boat leaving.
- The camera pushes in slowly and evenly, scale 1.03 plus 0.012 a second, and starts again at each cut.
- By day, wind does the work: cloth and skirt redrawn 6 times a second, clouds drifting about 5 px a second, a shadow
  sliding over the close view.
- Weather is a few slow dots or lines, kept clear of the words and the face.

## Type

One short line a shot, up to six words, in cream hand-lettered capitals (Patrick Hand SC), tilted about -5 degrees and
stepped down an empty part of the picture. Words arrive one at a time, 0.34 to 0.4 s apart, and stay to the cut.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Line width visibly changes along every outline, and its ends taper.
2. Hatching sits on the shaded side only and never crosses the outline.
3. One accent, one subject, and calm space around the words.
4. No snow, rain or ink line crosses a letter.

QC line: at phone size, the subject and the words read in one second, and it still looks drawn by hand.

## Build with the tools

Draw each shot in a nested scene at 12 fps inside a 24 fps root. Put the camera push and the finish on the outer
`scene_ref`, the displacement on the inner figure layers.

## Do / don't

- **Do** leave gaps in the line and let a fill miss its outline slightly.
- **Don't** use an even stroke, a soft shadow, a bright colour or a busy background; don't explain the feeling in words.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - Rate split: drawing, acting and words step at 12; the camera push runs at the root rate.
  - Nothing fades: words appear whole, shots join on hard cuts.
  - Finish: added once, on the outer layer.
  - Hatch rides the object: it is parented to the part it shades.
  - Line width: draw a close-up again at its own size; never zoom a wide shot into one.

## Originality guard

Draw your own person, place and words. Never copy an illustrator's character, a known comic panel or a quoted line.

## Proven on

An 8 s, two-shot story at 1080x1350: a person from behind on a snowy night pier as a boat leaves, then the same person
close up with a steaming cup, at ease, resting the eyes and tilting the head. The daylight version on an 8 s, two-shot
story at 800x1000: a woman hanging washing on a windy hill, then a hen settled in the washing basket, seen from above.

**Not proven:** walking, talking, two people in a shot, other frame shapes.
