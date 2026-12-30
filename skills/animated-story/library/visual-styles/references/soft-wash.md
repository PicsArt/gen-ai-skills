# Soft Wash

A small warm moment acted by one lively figure in front of a bare paper wall: smooth watercolour, a broken ink line,
movement that bends like a hand-drawn film.

## Look at the demo first

Before drawing, take `picsart_media_video_stills` of this row's `previewUrl` in [the style index](style-index.md), with
`times: [1.2, 2.9, 4.8, 6.3, 8.5]`. Match the line, wash, hair, faces and size on the page; never copy the woman,
puppy, numerals or story.

## Finish

`analog_film_finish` over the whole picture: grain 0.05, paper 0.4, dust 0, vignette 0.04, tintAmount 0.

## Palette

Paper `#f6f1e8`, ink `#2b2624`, skin `#efc3a4`, hair `#5a3a34`. Clothes in three or four muted colours: cream
`#efe6d6`, sage `#7d9a8c`, brick `#c8674a`. Set pieces in grey `#a3a8ab`; the one that matters in ochre `#d59a45`.

## The medium

- **Wash:** one smooth fill at 0.95, set 4 px right and down from its line, with a slightly uneven edge. Inside it, two
  smaller, paler copies at about 0.15 make the wet middle. Where cloth folds, a soft darker stroke at 0.2 to 0.3.
- **Pen:** a 3 to 4 px line at 1080 wide, round caps, broken in two or three places. Leave joints between body and
  sleeve open.
- **Hair** is the richest thing: 30 or more small overlapping washes in near browns at 0.9, about 200 curled strands over
  them in lighter and darker browns, then a few loose ink curls past the edge.
- **Shadows:** a blurred copy of each hanging or standing thing on the wall, right and down. Under the feet one wide
  grey-brown wash. No floor line, no scenery.
- `turbulent_displace` (amount 2.2, size 40, complexity 1, evolution 1) on the washes keeps edges watery. It holds still:
  the lines do not boil.

## The character

Drawn from shapes with no rig, in front three-quarter view, about 55% of the frame's height: big head and hair, large
round eyes, brows that move, blush, a thin neck, long limbs, real clothes. Head, face, scarf, body and set pieces are layers
moved by keyframes.

**Arms and legs bend as one outline, never as two pieces turning at a joint.** With a short script, for every pose:

1. Find the elbow or knee from where the hand or foot must be. The elbow of a hanging arm points outward.
2. Round that corner into a smooth centre line of 9 points, and set the cloth's half-width at each point.
3. Write the outline as keyframes of the path's `vertices`, 12 a second, `linear`, with the same number of points in
   every key. Fill, line and folds all use the same centre line.
4. Drop keys and points that change nothing. Keep the scene file under about 6 MB or its stills stop rendering.

## Motion habits

- **Smooth at 24 fps**, not on twos. **The camera stays still**, in one shot.
- **The whole body acts:** hips lead, the spine leans, the head follows, and hair and scarf swing a moment late.
- **Planted feet stay still.** In a walk the arms swing at her sides; the hands never meet in front.
- **Handing over:** the thing follows the giver's mouth or hand, then the taker's fingers from the frame they close.
- **Story in one take:** arrive, notice what is missing, someone small brings it, fix it, share the joy. Blink in holds.

## Type

Only as things in the scene, such as fat painted numerals or letters on a line. No captions over the picture.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The wash is smooth, with no hatching or chalk streaks.
2. No limb pinches, gaps or shows a joint at its deepest bend; check it at full size.
3. The hands sit on what they hold, and no arm crosses the face.
4. The face reads at phone size, and no set piece the story needs is hidden behind the hair.

## Build with the tools

Build the drawing as one scene with `picsart_scene_patch`, then place it as a `scene_ref` in a 24 fps scene that carries
the finish. Check stills of each pose and of the frames between poses, then watch the export for the walk.

## Do / don't

- **Do** put the detail into hair, hands and face, and leave the wall empty.
- **Don't** use the `watercolor` effect, gradients, glows or a drifting camera.
- Not [pen and wash](pen-and-wash.md): that one is dry and streaky, moves on twos and has one red hero. Not
  [growing watercolour](growing-watercolour.md): that one is whole paintings with no ink lines.

## Originality guard

Keep the characters, place and event the user gave or approved; invent only what they left open. Do not copy a named
illustrator's figures or compositions.

## Proven on

The missing number: a woman finds a gap on a washing line of numbers, and a puppy brings her the 3 (9 s, 1080×1920,
reviewed on the export). Not proven: talking, two people touching, a side view.
