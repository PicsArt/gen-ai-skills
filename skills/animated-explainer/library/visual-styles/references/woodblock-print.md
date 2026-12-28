# Woodblock print

A Japanese colour woodblock brought to life: a graded sky that fades to paper, a red sun, mist bands, a few flat
blues and one red, every shape lined. Its home picture is a coast (hills, a wind-bent pine on a cliff, a sail, a
sea of scale waves); the story picks the place.

## Finish

The bokashi sky gradient on paper; the cranes' wings and the boat's bob on twos (`fps` 12 under a 24 fps root); no film look.

## Palette

Paper `#efe3c8`, deep blue `#1f3c6b`, light blue `#4f74a3`, pale blue `#8fa9c8`, indigo `#2b2b3a`, snow
`#fbf7ec`, line `#2a2420`, needles `#2f4a2a`, trunk `#5a3b28`, cliff `#7c6a52`, field green `#7f8c64`,
straw `#d9c48f`. **The hero colour is the red `#c8402e`, reserved for the sun and the seals** and used nowhere else.

## The medium

- The whole picture sits on the paper colour; the sky is a **vertical gradient fill** (the bokashi) from deep
  blue through light blue to the paper, so the sky fades into the page.
- Shapes are flat fills with a thin line (2-3 px, `#2a2420`): hills as two overlapping closed paths in two
  blues, mist as paper-coloured rounded bars with a line, a cliff as a closed path with a few short hatch strokes.
- **The sea is a repeated scale pattern**: one row is a group of nested circles (diameters 80, 60, 40, 20; strokes
  alternate snow and light blue) with a `repeater` of 19 copies, 72 px apart; stack nine rows 30 px apart, odd
  rows shifted 36 px, back row first, over a deep-blue block.
- The pine is flat clumps of needles (two ellipses each, a lighter one above a darker outlined one) on a thick
  trunk stroke that leans with the wind.
- **Other places** keep the sky, sun and line. Fields: stepped terraces in the blues and muted green, each edge a
  curve with short stalk strokes. Waterfall: a snow column of long vertical blue strokes between two cliffs, mist
  at its foot. Room: a flat paper wall, dark posts, floor mats in perspective, a wide opening onto the graded sky.
- A **cartouche** (a tall pale strip with a few black bars for writing) and a red seal square sit at the edge.

## The character

Drawn from the style's own shapes, not a generated sheet (the mechanism, saving and talking are in [shapes-character](shapes-character.md)); build once, save once to the library, place it by its `uri` in every shot.

- **Proportions:** about 6 heads tall: robed figure.
- **Shapes:** a robe as one tall trapezoid of flat colour, a round head with one black hair mass, sleeves as wedges; the same thin dark line as the scenery round every shape, folds as two or three strokes.
- **Face:** two short ink strokes for eyes, one for the mouth; `mouth` rest and `oh` as two strokes.
- **Controls:** the base set slowed, with `stride` small: a print figure glides.

## Motion habits

- **Opening:** the first picture draws itself, then takes colour. Line layers run a `trim` from 0 to 1 over about
  2 s, far to near; a paper plate under each shape hides the lines behind it, then the inks fade in, pale blue first, red last.
- Everything drifts slowly and independently: the sun a few pixels, mist bands sideways at different speeds and
  directions, the boat right to left with a gentle bob and rock, the pine swaying a couple of degrees about the
  base of its trunk, a few cranes flapping across.
- **Sea drift** is a slow horizontal loop of the sea group by one pattern width (72 px), keyed linearly and
  looping so the pattern lines up at the seam.
- Put the cranes' wing flaps and the boat's bob in a nested `composition` with `fps` 15 (12 under a 24 fps root) for the stepped hand of
  a print brought to life, and apply a small `wiggle` to the cranes' rotation.
- Cued layers use `timeMode: "layer"`.

## Type

**Words and sound are optional**: captions, a voice or music only when the user asks, the first render included.
Captions are a book serif in line colour on a **caption plate**: a snow rectangle, thin double rule, small red seal (an
invented mark) at its right end, low in the safe area, fading in with its words. Otherwise the only writing is the cartouche's bars.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Paper, blue and one red; no other hue except the muted green and brown of land, trees and wood.
2. The sky is graded to the paper at the horizon.
3. Mist bands, or an opening onto the sky indoors. On a coast, also the drifting scale sea, a wind-bent tree and one boat.
4. The figure is lined like the scenery.
5. The sun and the seals are the same red.

## Build with the tools

Build each element as a shape layer, with the sea row as one group plus a `repeater`. Use
`picsart_scene_capabilities` for the repeater and gradient fields. Keep one repeater per group. Check the sea's loop
seam at the drift's end with `picsart_scene_contact_sheet` on two frames a pattern width apart.

## Do / don't

- **Do** line every shape, including the mist; the line is what separates it from a poster.
- **Don't** use more than the one red, soft shadows, or a photographic glow; don't make the sun an ellipse with a
  gradient.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - Rate split: as above; sea drift, mist, the boat's travel and the pine's sway stay at the root rate.
  - Boil: none, a print holds a clean contour; the cranes' `wiggle` is keyed to amount 0 whenever they are not
    flying, and the figure, boat and pine never boil.
  - Print family: flat opaque inks, a later block covers an earlier one, hard edges (the sky gradient is the only
    soft thing); each colour block is a plate with a fixed offset of 1-2 px per shot plus a 3 px kick that decays over
    six frames at each cut (ours, tune by render); never per-frame jitter; no dots; any captions only
    on the caption plate.
  - Finish: no film look (see Finish); if a paper tooth is added it is one fixed `noise` inside the page group, so it
    travels with the page.

## Originality guard

Compose your own place: an invented shoreline or valley, a generic peak, your own sun placement. Never the famous
great-wave composition (a curling wave claw over small boats with a peak framed beneath it), and never a named
print series' views, a named master's signature subject, or a real seal. The graded sky, flat blues, the scale
sea and the single red are the style.

## Proven on

The pine-coast film (sky, sun, two-tone hills, mist, a swaying pine, a boat, a scale sea, cranes, a cartouche).
