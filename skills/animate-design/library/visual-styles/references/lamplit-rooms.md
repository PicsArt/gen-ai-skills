# Lamplit Rooms

Night places crowded with things and empty of people. Every surface has its own hand-drawn pattern, the ink is black and
broken, the colours are dark and rich, and lamps make warm pools. The drawing holds still; only weather and light move.

## Look at the demo first

Before drawing, take `picsart_media_video_stills` of this row's `previewUrl` in [the style index](style-index.md), with
`times: [0.7, 2.2, 3.7, 6]`, then the first and the last alone at `columns: 1`, `tileWidth: 1280`. Match their line,
patterns, crowding and light; never copy the lighthouse, the rooms or the shots.

## Finish

`analog_film_finish` over the whole picture: grain 0.24, paper 0.36, dust 0, vignette 0.28.

## Palette

Ink `#17141a`. Each place gets one dark wall colour (teal, plum or olive) and one warm rival (rust, brass `#a87432` or
red `#c2452f`); cream `#e4d2a6` is for small things only. Paint in full colour; the night sheet below darkens it.

## The medium

Build every shape in this order, bottom to top:

1. **Fill:** one flat colour.
2. **Sponge:** rough blots of the same colour, some at 0.8 brightness and some at 1.13, opacity 0.42.
3. **Pattern:** its own drawn motif, a different one for each neighbour: scales, dots, dashes, sprigs, planks, checks.
4. **Hatching:** short ink strokes in one direction on the shaded side.
5. **Ink line:** a filled, tapered line with gaps. Straight sides run up to 9 px past the corner. A second pass at 0.6
   of the width wanders off the first.

- **Bushes** are sponged leaf dabs, dark to light, with a few loose ink loops and no outline.
- **Rough edge:** `turbulent_displace` on the drawing (amount 4, size 26, complexity 2, evolution fixed at 40).

## Light

- **Night sheet:** one full-frame layer in `multiply`, violet-grey (`#8276a6` to `#8a82bd`), with a soft warm hole
  (`#ffe9b8`) at each lamp. The ink stays black under it.
- **One hard edge:** a lamp also throws a flat yellow wedge (`#ffd88c`, 0.62) with a sharp side across the wall. It runs
  out of the frame or ends on an object, never in mid-air.
- **Glow:** a small `screen` pool at each lamp, about 0.38, no wider than the thing it lights.

## Framing

Whole places seen straight on: a room, a window and its sill, a desk wall, a house in its garden. Fill about nine tenths
of the frame with things. Someone has just left: a steaming cup, an open book, a coat on its hook.

## Motion habits

- **Locked camera, still drawing:** no push, no drift, no line boil.
- **Weather and steam** are four drawn sets shown in turn: rain 8 times a second, steam and smoke 6.
- **Lamps** flicker by 0.05, 6 times a second. One slow thing may turn, such as a beam.
- **Hard cuts** every 1.5 s, room by room; the last place holds for 3 s.

## Type

None. The objects tell the story.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. No large surface is plain, and no two neighbours share a pattern.
2. The ink is still black in the darkest corner.
3. Each frame has one or two lamps, and the eye goes there first.
4. Every object reads at phone size: handles join, legs reach the floor.
5. No pale nicks along the frame edge.

## Build with the tools

Build one 12 fps scene with `picsart_scene_patch`, one object per call with all five layers, back to front. With a shell,
a short script can write the shapes instead. Then place it as a `scene_ref` at scale 1.015 in a 24 fps scene that carries
the finish; the extra size hides the edge the rough effect pulls in. Check one full-size still per shot, then a contact
sheet.

## Do / don't

- **Do** draw handles, spouts and legs behind the body they join.
- **Don't** use gradients on objects, soft shadows, a clean even outline or an empty wall.
- Not [quiet ink](quiet-ink.md): that one is a calm figure, few things and words; this is a crowded place with neither.
- Not [lofi room](lofi-room.md): that one is flat shapes with no ink line, a reader and one loop.
- Not [crayon night](crayon-night.md): that one is waxy crayon with characters.

## Originality guard

Draw the user's own place and objects; invent only what they left open. Do not copy a named illustrator's rooms.

## Proven on

A lighthouse keeper's evening: sitting room, round window, desk, then the house in the rain (7.5 s, 1080×1920, reviewed
on stills). Not proven: people, talking, daylight, a moving camera.
