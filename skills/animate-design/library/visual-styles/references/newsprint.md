# Newsprint

A collage torn from a newspaper: halftone grey scraps with white torn edges over columns of old print, and one
red. Pieces pop up from the bottom of the page and drift by hand. Drawn from shapes and type, no photos needed.

## Palette and colour roles

| Role | Colour | Its one job |
|---|---|---|
| Page | `#d9d4c6` | the full-bleed newspaper behind everything |
| Scrap | `#e2ddd0` | the paper inside a halftone piece |
| Ink | `#1f1d1c` | dots, headline letters, small features |
| Torn rim | `#f8f5ec` | the bare edge round every scrap |
| Red | `#d42a1f`, shade `#7d130d` | the hero's one garment and mouth, the sun and one headline, nothing else |

Everything that is not red is grey.

## The medium

- **Torn scrap:** two layers. Behind, the outline grown unevenly by 5-15 px, in rim white, with a
  `drop_shadow` (`offset [6, 12]`, `blur` 12, `#00000070`). In front, the print: the shape in a grey fill or a
  two-grey gradient.
- **Halftone:** the `screentone` effect on the print layer: `cell` `dot`, `angle` 45, `size` 11-15 at 1080 wide,
  `ink` and `paper` from the table. The grey sets the dot weight, so shade with greys.
- **Page:** four columns of set copy at 27 px in `#8d887d`, thin rules and a masthead. It is texture: write new
  copy, never a real paper's text or name.
- **Places:** towers, hills and clouds are scraps with a few flat windows or lines, light far away, dark near.

## The character

Build it as in [shapes-character](shapes-character.md): each part one torn scrap, joints as pivots, a large
head, eyes and mouth as small flat pieces with no dots so the face reads. One red garment marks the hero.

## Rates

| Held rate | Root rate |
|---|---|
| every scrap, 12 fps in a nested composition | the slow zoom and the finish, 24 fps |

## Boil

None. Torn edges and dots stay fixed on their piece; only the piece moves.

## Line width under a zoom

Rims and dots belong to their piece and scale with it. Keep the zoom under 1.1 so the dots stay fine.

## Motion habits, and the transitions

- **Pop up:** a piece rises from below the frame in 0.42 s, passes its place by 34 px, dips 8 px and settles by
  0.8 s. Stagger neighbours by 2-3 held frames, far pieces first.
- **Life:** clouds slide 40 px over 6 s, birds flap paper wings, a scarf waves, sun rays turn slowly.
- **Transition:** a torn sheet slides over the frame and the next scene pops up from it.

## Type

Headlines in Playfair Display SC Black, copy in Old Standard TT; find both with `picsart_scene_fonts`. Set a
headline on its own torn strip, slightly tilted; ink on white, or white on red for the one that matters.

## Scene features used

Shape layers, `screentone`, `drop_shadow`, a nested composition with its own `fps`, `analog_film_finish`.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The newspaper fills the frame and shows between the scraps.
2. Red appears on the hero, the sun or one headline only.
3. Every scrap has a white rim, a shadow and visible dots; faces have none.
4. At least three depths of scraps, and two small things moving.

**QC:** at phone size the dots read as print, not as noise, and the hero's face is clear.

## Build with the tools

Put the pieces in a `scene` asset with `fps` 12 and place it with one `scene_ref`. On that layer key `scale` from
1.02 to 1.07 and add the `analog_film_finish` look (`grain` 0.14, `dust` 0, `vignette` 0.05).

## Do / don't

- **Do** keep each scrap's dots on its own layer. **Don't** put `screentone` over the whole frame: it eats the
  face, the type and the red.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - Rate split: scraps on twos in the nested composition; zoom and finish at the root rate.
  - Hatch rides the object: the dots are an effect of the piece's own layer, so they travel with it.

## Originality guard

New characters, headlines and copy. No real newspaper's name, masthead or article, and no real person's photo.

**Proven on** a 6 s vertical scene: a cat in a red scarf, a pop-up city, birds and a red sun. **Not proven:**
lip-sync, a walk, wide frames, the torn-sheet transition.
