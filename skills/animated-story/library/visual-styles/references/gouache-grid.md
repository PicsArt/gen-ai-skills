# Gouache Grid

A numbered how-to painted in gouache: each step is one slide with a single wall colour under a wobbly hand-drawn tile
grid, blue-skinned people with big eyes, and a prop that does the step. Not [grain editorial](grain-editorial.md):
this one is loud, inked and busy.

## Palette

| Role | Colour | Its one job |
|---|---|---|
| Ink | `#1E1A4B` | outlines, headline, pupils; there is no black |
| Paper | `#F6EAD2` | cards, screens, eyes, the number pill |
| Walls | pink `#EDA9B4`, coral `#EE8468`, mustard `#E5A52C` | one per slide, never two in a frame |
| Skin | `#7C93EE`, shade `#4F63C9` | people only |
| Clothes and props | cobalt `#2F49D1`, green `#1F6B57`, mustard | large painted areas |
| **Accent** | red `#E4472B` | what the step is about: the tick, the stamp, the send button; elsewhere only small touches of clothing and props |

## The medium

- **Wall:** a flat fill, then a tile grid in a tint of it (about 62% white): 135 px step, 5 px lines, each line
  wandering about 5 px. A few random tiles sit slightly lighter or darker. Put horizontal and vertical lines in
  separate groups: crossing lines under one stroke fail to render.
- **Gouache:** a bristle `brush` on every large fill, streaks following the form, `coverage` near 1.
- **Ink:** 9 px outlines with an uneven `wave`, thinner inside a shape. No `brush` on a waved stroke.
- **Depth:** one soft `drop_shadow` under each figure and prop, like cut paper on a wall.
- **Page:** `analog_film_finish` once over the whole picture: grain 0.1, grainSize 2, paper 0.3, dust 0, vignette 0.
- **Boil:** `turbulent_displace` on each slide (amount 3, size 38, complexity 2), its evolution held to 8 fps. Text
  and the page finish stay still.

## The people

Drawn from shapes with no rig, cut at the waist and large in the frame. Big cream eyes, thick brows, blushed cheeks,
loose hair strands over a solid hair shape. Each has a different hair, outfit and prop. They blink, dart their eyes to
the prop, then react; the hands stay simple.

## Motion habits

- **One numbered step per slide,** 3 to 4 s, after an opening slide that names the subject. The pill ("01 Check") lands first, the headline next, then the prop acts.
- **The prop explains:** a pencil ticks a list, a stamp lands, a chat types itself, a can waters a plant.
- **Slides push sideways,** the new wall shoving the old one out in about 0.5 s. Nothing fades.
- **Arrivals pop and settle** with one small overshoot. The camera is locked.
- **Always something alive:** swinging badges, steam, swaying leaves, a loose note. A swing never crosses a face or
  text.

## Type

A condensed, quirky serif headline (`benguiatstd-mediumcondensed`), two or three short lines in ink on the wall. The
pill and small labels use a geometric sans (`gilroy-bold`). Name another pair when the script needs one.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. One wall colour, with the grid visible but quieter than the people.
2. The step number and headline read at phone size and touch no hair, hand or prop.
3. Brush streaks show in the large fills, and outlines are navy and uneven.
4. The brightest red in the frame is on what the step is about.
5. The prop has finished its action before the slide leaves.

## Build with the tools

Build each slide as its own group with `picsart_scene_patch`: wall, grid, background props, person, front prop, type.
Then place the slides in one scene that carries the finish. Check one still per slide, then a contact sheet.

## Do / don't

- **Do** change the wall, person and prop on every slide, and keep the pill and headline in the same place.
- **Don't** use gradients, pure black, thin geometric outlines, a second accent or a moving camera.
- [Template rules](recipe-template.md#rules-that-hold-for-every-recipe) apply.

## Originality guard

Invent the people, props and wording. Do not copy a named illustrator's figures or layouts, or a brand's campaign.

## Proven on

A plant-care explainer: an opening slide with two people, then two numbered steps (11.4 s, 1080×1920, reviewed on
stills). Not proven: landscape, a voice-over, or a person who walks.
