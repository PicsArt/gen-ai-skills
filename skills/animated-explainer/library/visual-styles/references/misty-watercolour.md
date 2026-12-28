# Misty watercolour

A quiet coastal tale in thin watercolour washes with a fine brown ink line. Mist drifts between pale layers, the
camera pushes in slowly, and the light travels from dawn to lamp-lit night inside one shot.

## Look at the demo first

Before drawing anything, open the demo with `picsart_media_video_stills`, `times` 0.5, 2.5, 4.5, 6.5, 8.5, 10.5:
`https://pcdn.picsart.com/templates-cdn/83d038fe-d8ba-47e5-ad77-bb03e718ef37.mp4`. Write down six facts:
figure height as a share of the frame, view (front, three-quarter or profile), line weight, face detail, how much of
the frame is empty, and the paper texture. Draw to them. Take the look, never its house, cast or story.

## The picture

These hold wherever the story is set, and override the general rules on figure size and view:

- **Framing:** figures about 20% of the frame height, in profile, on a small island of ground. The rest is mist, with
  no ink line on hills or ground.
- **One small group:** place and figures together, off centre, about a third of the frame wide, the ground dissolving
  into the mist.
- **Behind them:** big flat clouds with soft edges, a pale sun disc, two or three faint silhouettes.
- **Paper shows everywhere:** the mottled blotches are visible on sky, mist and figures.

## Finish

`analog_film_finish` over the whole picture: grain 0.18, grainSize 1.4, paper 0.28, vignette 0.12, dust 0.

## Palette

Ink `#43302a`. Skies, top to bottom:

- dawn `#9a90a0` `#b9a7ab` `#d8bcae` `#a79ba6`
- noon `#c5d0c8` `#e6e2cd` `#f2e8d2` `#d9d6c6`
- gold `#b98f86` `#e3a878` `#f4c98c` `#c79a86`
- night `#201e33` `#35324e` `#4b4764` `#2c2a43`

Mist takes the light: `#c3b1b4`, `#f3ebd8`, `#f3c797`, `#514a66`. Local colours stay muted: wood `#a07c5c`, roof
`#8f6f78`, cloth `#6f6a80`. One warm accent per figure (`#c9973f`, `#cf7a43`). **The hero is the lamp**, `#ffb050`.

## The medium

- **Wash:** a plain fill set about 1.6 px right and 1.2 px down from its ink line, so paint and line never quite
  meet. Over it, a pooling gradient from `#e9cfae` in one corner to `#4d3a55` in the other, alpha at most 0.38.
- **Ink:** strokes of 1.7 to 2 px with round caps, in a group with `roughen_edges` (border 1.2 to 1.6, scale 7 to 9).
- **Blotches:** `fractal_noise` (scale 260, complexity 3, contrast 1.2) in `soft_light` at opacity 0.24, down to
  0.09 at night.
- **Mist:** groups of ellipses with `roughen_edges` (border 8, scale 40), then `gaussian_blur` 14 to 18. A near bank
  hides the feet of things.
- **Distance:** far shapes are paler, at opacity 0.5 with blur 3.
- **Light:** radial glows in `add` on the lamp and windows, never painted into the wash.
- **Do not use the `watercolor` effect.** It bleaches the picture.

## The character

Drawn from shapes with no rig: small, simple bodies about three heads tall, dot eyes, a pink nose and cheeks
(`#d8705f`), one coat or shawl as the accent. Each part is its own layer with its pivot at the joint. Acting is small:
a turn, a raised lamp, a tail.

## Motion habits

- **One slow push-in** per shot, scale 1.12 to 1.5, no cuts inside it.
- **The light changes:** key every fill and stroke colour through the stages. Gradient stops do not animate, so
  stack one sky per stage and cross-fade opacity.
- **The ink boils** six times a second: `roughen_edges` evolution `floor(time * 6) * 0.9`. Washes stay still.
- **Mist banks drift** slowly, each at its own speed and direction.
- **The lamp lights last,** as the sky goes dark, and is the event of the shot.

## Type

Amatic SC Bold for a title, `#6b4a4a`, lower left, tilted 2 degrees, gone before night. Name another hand-lettered
font when the script needs one.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. **Style match:** one frame of yours beside one still of the demo. Compare the six facts and redraw what differs
   before showing the user.
2. The wash sits slightly off its line, and pigment pools in one corner.
3. At least three depths, each paler than the one in front, with mist between them.
4. Each light stage is clearly different, and faces read in all of them.
5. At night the lamp and windows are the only warm light, and their glow tints what stands near them.

## Build with the tools

Build one scene with `picsart_scene_patch`: skies, far shapes, mist, place, figures, near mist, blotches. Place it as a
`scene_ref` that carries the finish and the push-in. Check one still per light stage against the demo's, then
a contact sheet.

## Do / don't

- **Do** let mist cover empty areas instead of adding detail.
- **Don't** use pure black, pure white, saturated colour, thick outlines or quick camera moves.
- Not [watercolour storybook](watercolour-storybook.md): that one is bristle washes at dusk with sung words.

## Originality guard

Invent the place and the cast. Do not copy a named illustrator's figures or compositions, or a film's backgrounds.

## Proven on

The lamp keeper: a stilt house in the sea mist, a woman in a shawl and a fox, dawn to lamp-lit night in one push-in
(11 s, 1280×720, reviewed on stills).
