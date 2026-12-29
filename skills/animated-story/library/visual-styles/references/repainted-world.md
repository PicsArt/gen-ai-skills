# Repainted world

A small hand-inked figure stays put while the world around it is painted over. Brush strokes pour out of something in
the story, cover the whole picture, and sweep away to show a new place.

## The paint transition (required)

**Every change of place is painted over, never a cut, fade or slide.** A film in this style has at least one; plan one
for each new place, about 2.5 s from first stroke to last.

1. **Source.** The strokes start from something the story shows: a lamp flame, a gust, a wave, a spilled cup, a bird's
   wing. The figure notices it just before.
2. **Cover.** They grow until they fill the whole frame, corners included, in the next place's colours.
3. **Swap.** Only then change the world behind, in one frame, over a plain colour underlay.
4. **Leave.** The strokes run off along the same path, first in, first out, and uncover the new place.

The figure and what it rides or holds stay on top, whole and in view, from start to end. Give each transition in a
film its own path:

- **Spiral** out of a small light: one log spiral, 48 strands in colour pairs, 3.6 turns, squashed to 0.86 high, its
  centre on the light. Cut each strand into about 56 lengths whose width grows with the radius. Length `u` (0 to 1
  along the strand) grows in at `u^1.5` of the cover time. Keep the whole spiral turning, about 50 degrees a second.
- **Wave** from one side: about 28 rows of 4 long swelling strokes, 0.65 s each, starts spread over 0.2 s, leaving the
  same way. Loose things in the air are blown off with it.

One strand, as a shape item: `end` brings it in and `start` takes it away. `TB` is the start, `SB` the swap.

```json
{"type": "group", "contents": [
  {"type": "path", "closed": false, "vertices": [{"point": [-200, 400]}, {"point": [900, 460]}, {"point": [2200, 410]}]},
  {"type": "trim", "offset": 0,
   "end": {"keyframes": [{"time": 5.4, "value": 0, "easing": "ease_in_out"}, {"time": 6.04, "value": 1, "easing": "ease_in_out"}]},
   "start": {"keyframes": [{"time": 6.32, "value": 0, "easing": "ease_in_out"}, {"time": 7.07, "value": 1, "easing": "ease_in_out"}]}},
  {"type": "stroke", "color": "#f4bb40", "width": 16, "lineCap": "butt", "lineJoin": "round",
   "brush": {"tip": "bristle", "coverage": 0.84, "streaks": 0.6, "seed": 11}},
  {"type": "stroke", "color": "#e1ac3d", "width": 17, "lineCap": "round", "lineJoin": "round"}]}
```

- The plain stroke under the brushed one closes the gaps and rounds the tip. Without it the old place shows through.
- Many thin strands with staggered starts: a few wide ones end in blocks. Keep one strand order along a spiral.

## Finish

`analog_film_finish` over the whole picture: grain 0.1, paper 0.4, dust 0, vignette 0.12, tintAmount 0.

## Palette

Ink `#1b1622`. Each place has one loud sky and one ground against it, and the next place changes both:

| Place | Sky | Ground |
|---|---|---|
| Night | `#101a42` `#1d3270` `#27417f` | `#17404a` `#22594f` `#3f7f62` |
| Sunset | `#c9353c` `#ee6c3f` `#f6934f`, a few `#2f8f93` | `#d98a26` `#eeb23f` `#a94f22` |
| Noon sea | `#eda335` `#f8cf5c` `#fbe08c` | `#27408f` `#3557ab` `#8fb8dc` |

The figure keeps its own colours in every place: cream `#f6e6bf`, one red `#dc4636`, sea green `#56b0a4`.

## The medium

- **World:** no drawn scenery. Sky in long, nearly level dry strokes, 380 to 1000 px, each three thin passes. Ground in
  short dabs on one far curve: leaning for grass, level for water. Put a plain fill under both.
- **Figure:** flat fill, a dry brush of the same colour over it, and a slightly broken 5 to 7 px ink line.
- **Boil:** `turbulent_displace`, evolution `Math.floor(time * 6) * 47`: amount 5 to 10 on the world, about 2 on the
  figure.

## Motion habits

- The drawing runs at 12 fps inside a 24 fps picture. The camera only pushes in slowly and eases back at a transition.
- The figure acts through it: a look at the source, a lean away, hair, scarf or flag pulled by the paint, then a
  settled pose in the new place. A few dabs of the new ground overlap its base so it sits there.
- Hold each new place 1.5 s or more before the next transition.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The figure is small, near the middle, and the one thing with an ink line.
2. At the swap no pixel of the old place shows.
3. After a transition no scrap of the old strokes stays behind.

## Build with the tools

Write the strokes with a short script. Build the drawing as one 12 fps scene: world layers with their own start and
duration, transition strokes, figure on top. Place it as a `scene_ref` in a 24 fps scene that carries the finish. Run
`picsart_scene_validate`, then look at **every 12 fps frame** of each transition with `picsart_scene_contact_sheet`: a
coarse sheet misses gaps, broken strands and leftovers.

## Do / don't

- **Do** let the story cause each transition, and change sky, ground and light together.
- **Don't** wipe with a flat shape, swap before the frame is full, or repaint the figure.
- Not [painted in](painted-in.md): there paint builds one sky on bare paper and holds. Not [painted](painted.md): that
  is one landscape with a breeze through it.

## Originality guard

Invent the figure, the places and what the paint comes from. Do not copy a named artist's paintings or characters.

## Proven on

A lamp girl in a grounded boat: a spiral out of her lamp turns night grass to sunset, and a wave turns the field to sea
(9.5 s, 1920×1080, both transitions checked frame by frame). Not proven: people talking, vertical frames.
