# Wistful portrait

A painted storybook portrait that breathes: one big-headed child or animal with heavy-lidded dark eyes, sitting still
with a small companion, on a soft cream and pale-blue wash that fades into white paper. Muted browns, one orange accent,
a few small handwritten words. Not [watercolour-storybook](watercolour-storybook.md): there thin washes bleed into a
whole place; here the paint is opaque and matte. Not [quiet-ink](quiet-ink.md): there an ink line carries the picture;
here there is no outline at all.

## Look at the demo first

Before drawing, take stills of this style's `previewUrl` (its row in [style-index](style-index.md)) with
`picsart_media_video_stills` at 2, 4.5 and 8 s. Note the figure's height, the view, the line weight, the detail in the
face, the empty space and the paint texture, and draw to them.

**Framing:** 9:16, one held shot, front view, the seated figure about 70 % of the frame height and right of centre, boots in frame, the companion low on the left, the upper left empty for the words.

## Palette

Paper `#fbfaf6`; wash `#eedcb8`, `#e3cda2`, `#f4e8cc`, pale blue `#b4c8cb`; skin `#efbf8e`, light `#fbdcb0`, dark
`#b9774c`; hair `#25262b`, `#2f3138`, lights `#59606b`; trousers `#6d5540`, cap `#80654a`, boots `#4b382b`; timber
`#b7a08a`, ground `#dcc4a2`; companion slate `#2c3a4c`, `#51606d`; words `#1f1d1b`. **Orange `#dd7527`** (light
`#f6a655`, dark `#8f3d15`) **is the one accent**: one large worn thing, echoed once or twice very small.

## The medium

- **A form is built in coats, never outlined:** solid fill; a light gradient from the lit side and a dark one from the
  other, about 0.6; one or two soft radial glows; a thin dry dark pass along the edge, about 0.35; a faint `chalk`
  scumble, 0.2 to 0.4; then folds.
- **Folds are single brush marks**, thin at both ends, in a lighter or darker shade of the same hue.
- **Edges and pigment:** a slight `roughen_edges` and a low-contrast `fractal_noise` on every painted layer.
- **Backdrop:** overlapping cream and pale-blue blobs under `gaussian_blur` (`blur` 30), broad faint chalk scrub over
  them, then plain ground and one seat across the frame.
- **The fade to paper:** a wide white rim (`blur` 46), soft white dabs (`blur` 12), then faint bundles of hair-fine
  parallel bristle lines. Solid white strokes read as straw.
- **Contact shadows** (`blur` 7) under the figure, the feet and the companion, or they float.
- **Finish:** `analog_film_finish` at `grain` 0.05, `paper` 0.25, `dust` 0, `vignette` 0.

## The character

Build with [shapes-character](shapes-character.md), seated.

- **Proportions:** a huge wide head tipped about 10 degrees on a slender neck and small body; loose top, wide trousers,
  chunky boots, thin bare forearms hanging together between the knees.
- **Eyes:** a heavy, nearly straight upper lid sloping down and out (about 14 degrees), one thick lid stroke with an
  outer lash, a shallow white bowl, and a plain near-black iris cut by the lid, with one small highlight. The iris looks
  at the companion. White all round it reads as startled.
- **Face:** thin brows raised at the inner ends, a tiny nose and mouth, warm cheek glows, soft shade under the hat.
- **Hair:** 80 or more tapered locks and some fine flyaways, all blowing one way, roots still and tips moving. Keep it
  off the jaw, where it reads as a beard.
- **Companion:** one small animal or toy, darker than the wash, that does the scene's one surprising thing.

## Motion habits

- The camera is still. Breathing is under 1 % at the chest; hair, hat and cloth sway all through.
- Blinks last 0.3 s, unevenly spaced. The companion acts first; the head tips about 4 degrees and the eyes slide to it
  over 1.1 s; a faint smile comes last, over 1.1 s.
- To close an eye, squash the open eye to the lower lid while a curved lash line comes in.
- One light thing drifts past (seeds, a petal), never over the face or the words.

## Type

Two short lower-case lines at most, in a brushy handwritten face (Caveat Brush, about 104 px at 1080 wide), near-black,
upper left, from y 290. Lines come in 0.5 s apart. Up to three phrases in 10 s, each cleared before the next.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Beside a still of the demo, the frame matches in figure height, view, line weight, face detail, empty space and texture.
2. The eyes read sad and soft, not angry or startled, and are the first thing seen.
3. No form has an outline; folds and brush texture show on the clothes.
4. The wash melts into white on all four sides, with no hard strokes or spikes.
5. The accent is on one large worn thing, and nothing touches the words.

QC line: at phone size you see the eyes first, the accent second, the words third.

## Build with the tools

Draw at 24 fps in a nested scene and put the finish on the outer `scene_ref`. Give each hair its own small expression,
with the travel growing from root to tip.

## Do / don't

- **Do** let the feeling come from the eyes, the pause and the companion.
- **Don't** add tears, a full background, a second accent, an outline or a camera move.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - Rate split: everything runs at 24; no stepped drawing and no line boil.
  - Nothing fades, except the words, the lash line and the wash's own edges: words come in and go over 0.3 s.
  - Finish: added once, on the outer layer.
  - White paper is the stage on purpose, so a soft patch, not a full place, stands behind the figure.

## Originality guard

Invent the child or animal, the clothes, the companion and the words. Never copy a known illustrator's character, a book
cover or a quoted line.

## Proven on

A 10 s held shot at 1080x1920: a child in a too-big knitted cap and orange shirt waits on a timber landing until a late
snail looks out of its shell and says sorry. Drawn shapes only.

**Not proven:** standing, walking, a side view, two people, other frame shapes.
