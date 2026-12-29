# Cardboard

A toy theatre cut from old boxes: thick painted card with its wavy core showing on the edges, strings, tape and
stamped lettering. Everything moves like a prop pushed by hand.

## Palette and colour roles

| Role | Colour | Its one job |
|---|---|---|
| Bare card | `#c79a63`, light `#cfa36c` | the rim of every piece, unpainted props |
| Core | `#7b5330`, wave `#e6c08a` | the cut edge only |
| Sky | `#a8c3c0` | the back wall |
| Sea or ground | `#7fb0ab` to `#234f60` in five steps | stacked strips, lightest far away |
| Mustard | `#e3a93c` | the main prop and the sun |
| Coral | `#d8503c` | the hero's accent, small |
| Dark card, cream | `#2c3842`, `#efe0c0` | the character's body, face and painted lines |
| Stamp ink | `#4a2f1a` | lettering and arrows |

Paint is matt and a little dusty; nothing glossy.

## The medium

- **One piece of card**, back to front: the core band, showing 6-24 px along the edges that face up, dark with a
  light wave line; the bare card face; the paint, the same path pulled in 5-8 px with `offsetPaths` so a card
  rim shows; faint ribs, `#3a2412` lines at 13-20% every 14-27 px, clipped inside the piece.
- **Shadow:** `drop_shadow` with `blur` about equal to its drop, 8-20 px, `#2a1608` at 40-50%. Nearer pieces drop
  further.
- **Places:** overlapping strips with cut scallops or hills, each with a dashed cream painted line. Clouds and
  birds hang on visible strings. Packing tape `#e8cf9c` holds a prop together.

## The character

Build it as in [shapes-character](shapes-character.md): each part one piece of card with its own rim, core and
shadow, joints as pivots. Few large parts; eyes are painted discs, the mouth two hinged pieces.

## Rates

| Held rate | Root rate |
|---|---|
| every piece, 12 fps in a nested composition | the slow zoom and the finish, 24 fps |

## Boil

None: card is stiff. Pieces rock, slide and swing; outlines never wobble.

## Line width under a zoom

Rim, core and ribs belong to their piece and scale with it. Keep the zoom under 1.1.

## Motion habits, and the transitions

- Sea or ground strips slide sideways at different speeds, near ones faster. A boat rocks 2.6 degrees over 3 s
  and bobs 15 px.
- Hung pieces swing 3 degrees over 6 s from the top of their string. A ring of sun rays turns behind a still disc.
- A small surprise on an arc: a fish leaps between two strips.
- **Transition:** strips slide in from both sides and close like stage flats, then open on the next set.

## Type

Allerta Stencil, found with `picsart_scene_fonts`, in stamp ink straight on bare card, like a shipping mark with
an arrow. Longer lines go on a card sign or a strip of tape.

## Scene features used

Shape layers, `offsetPaths`, clipping, `drop_shadow`, parented pivots, a nested composition with its own `fps`,
`analog_film_finish`.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The wavy core shows on the hero, its main prop and the nearest strip.
2. Every painted piece has a bare card rim and a shadow.
3. At least four layers of depth; coral only on small accents.
4. One sign of the box it came from: a stamp, tape or an arrow, clear of the strips in front.

**QC:** at phone size it reads as thick card, not flat paper; if not, widen the core band before adding detail.

## Build with the tools

Build one piece, view it with `picsart_scene_contact_sheet`, then repeat its recipe for the rest. Put the set in a
`scene` asset with `fps` 12 and place it with one `scene_ref`. On that layer key `scale` from 1.03 to 1.09 and add
the `analog_film_finish` look (`grain` 0.12, `dust` 0, `vignette` 0.12).

## Do / don't

- **Do** put the core only on edges that face up, the same for every piece. **Don't** outline a piece in dark or
  bend it like cloth.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - Rate split: pieces on twos in the nested composition; zoom and finish at the root rate.
  - Hatch rides the object: the ribs are clipped inside their piece, so they travel with it.

## Originality guard

New characters, sets and marks. No real shipping company's logo or box print, and no known cardboard film hero.

**Proven on** a 6 s vertical scene: a penguin in a mustard boat, five sea strips, hung clouds and a leaping fish.
**Not proven:** lip-sync, a walk, indoor sets, the stage-flat transition.
