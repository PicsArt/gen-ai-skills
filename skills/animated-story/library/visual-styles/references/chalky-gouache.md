# Chalky Gouache

A wide, calm landscape in dry gouache and crayon: flat shapes with ragged chalky edges, no outlines, cool violets
and blues with a few coral things to find. People are tiny, and a few hand-lettered words sit in the corner.

## Look at the demo first

Before drawing, take stills of this style's `previewUrl` ([style index](style-index.md)) with
`picsart_media_video_stills`. Note the figure height, view, edges, face detail, empty space and texture. Draw to them.

## Finish

`analog_film_finish` over the whole picture: grain 0.07, grainSize 1.2, paper 0.3, dust 0, vignette 0, tintAmount 0.

## Palette

- sky `#8f90cf`, cloud `#c9bfe2`, far hills `#6c6eb4`
- water `#6b92e0`, its dark strokes `#4468bd`
- ground (snow) `#cfcbec`, its light `#fbeee0`, shadows `#7276c4`
- dark masses: pines `#2f3568`, trunks and banks `#2b2a3d`

**The accent is coral**, `#ee7259`, on roofs, a boat, a coat, with peach `#ffb48f` for one round sun or moon. For
another season change the ground and keep the rest: one cool family, one dark, one warm accent.

## Framing

One wide view from slightly above: scenery fills the frame, people are 7 to 9% of its height, and the lower left stays empty for the words.

## The medium

- **Three coats per shape:** a plain fill about a fifth darker, the colour over it with a dry brush
  (`{"tip":"chalk","size":7,"coverage":0.86,"angle":-20}`), then short dry strokes of a lighter and a darker tone
  lying along the form. The first coat shows through the gaps.
- **Ragged edges:** `roughen_edges`, border 3 to 8, scale 12 to 26, complexity 3; the smaller the shape, the smaller
  both. Never an outline.
- **Grain:** `fractal_noise` with `replace: false`, scale 4, complexity 6, contrast 0.86, brightness 0.53.
- **Light on the ground:** wide tapered dabs of cream, drawn as closed shapes, with long blue shadows between them.
- **Bare trees:** draw the trunk as a filled shape tapering to a point, and only the branches as dry strokes. A
  brushed stroke on an upright line can lose its paint.

## The character

Seen from behind or far off, with no face: a coat as one simple mass, a hat, small dark legs. Build it from a few
layers, with an arm that turns at the shoulder. One gesture is enough. Animals are one dark shape with a tail.

## Motion habits

- **One slow push-in** per shot, scale 1 to 1.045, on an empty parent of every layer.
- **The place is alive:** clouds drift, water strokes slide and shimmer, trees sway under 1 degree, a boat rocks.
- **Snow, leaves or birds** fall or cross at three sizes and speeds, the largest fastest.
- **One warm change carries the story:** a lamp comes on, windows light one by one, someone waves.

## Type

Patrick Hand SC, about 64 px on a 1080 px wide frame, `#2b2a3d`, left-aligned at the lower left. Two short lines at a
time, fading in 0.5 s apart. Name another hand-lettered font when the script needs one.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Next to a still of the demo, the frame matches in figure size, view, edges, texture and empty space.
2. No outline anywhere, and every edge is dry and uneven at full size.
3. Coral covers little of the frame and lands on what matters.
4. The words sit on calm ground, and no trunk or dark stroke crosses them.

## Build with the tools

Build one scene with `picsart_scene_patch`: sky, clouds, far hills, water, trees and houses, boat, near ground,
figures, front trunks, snow, words. Make it 60 px larger than the frame and place it as a `scene_ref` with
`fit: "none"` that carries only the finish. Check full-size stills for texture, then a contact sheet.

## Do / don't

- **Do** leave big calm areas, and let the first coat show.
- **Don't** use gradients, glows, black, glossy paint, close-ups of faces or the `watercolor` effect.
- Not [painted](painted.md): that one is thick, warm oil strokes everywhere; this is flat, dry and cool.

## Originality guard

Invent the place, the people and the words. Do not copy a named illustrator's picture or composition.

## Proven on

The last boat: a lighthouse comes on in a snowy bay as a boat comes home (11 s, 1080×1920, reviewed on contact
sheets). Not proven: close-ups, talking, green seasons.
