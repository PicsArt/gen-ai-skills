# Night Forest

A small tale in a dense painted forest at night. Mossy crowns stack up in dark greens, big leaves frame the corners,
and one warm light travels with the character. Simple big-eyed animals talk in paper-coloured balloons.

## Finish

`analog_film_finish` over the whole picture: grain 0.06, grainSize 1, paper 0.12, vignette 0.1, dust 0, tintAmount 0.
The picture stays crisp: more grain or paper than this reads as blur.

## Palette

- sky, top to bottom `#1a2a22` `#3c5440` `#5a6b48` `#2e3d2a`
- far crowns `#54694a` to `#3d5440`, middle crowns `#3f5a35` `#5e6f38` `#36533a` `#4f6a3c`
- near leaves `#14241a` to `#233a24`, branches `#5b4430`, in shade `#33291f`
- ground `#5c6c37` down to `#131d14`
- small accents: mushroom `#c96a45`, flowers `#d8cf9a` `#c9764e` `#b9b7c9`

**The hero is the glow**, `#fff6c8` at its core, then `#ffd877`, then `#e8993f`.

## The medium

- **Mottled paint:** `fractal_noise` with `replace: false` on each shape layer: scale 9 to 20, complexity 6,
  subInfluence 66, contrast about 1.05, brightness about 0.47. It tints the paint and never hides a leaf.
- **Dry edges:** `roughen_edges`, border 3 to 5, scale 18 to 22, complexity 3. On characters border 2 to 2.5,
  scale 10 to 12. No outlines.
- **Trees:** three kinds of crown (tall, scalloped, round), each lit from the upper left, covered in small leaf dabs
  of three tones at opacity 0.75 to 0.9, with the trunk and side branches showing through.
- **Distance:** far crowns are paler, never blurred. Big veined leaves, almost black, frame the corners.
- **Light:** three radial glows on the character: a wide wash in `overlay` (radius about 860), a warm one in `add`
  (560) and a small core in `add` (230). A radial in `multiply` darkens the edges.

## The character

Drawn from shapes with no rig: a rounded body, big simple eyes, one or two marks such as a shell or a tuft. Each part
is its own layer, parented, with its pivot at the joint. One figure carries the light: a shell, a lantern, a tail.

## Motion habits

- **One slow push-in** per shot, scale 1.02 to 1.1, on an empty parent of every layer, so edges stay sharp.
- **The glow follows the character** and breathes: `1 + .06 * sin(time * 3.1)`.
- **Crowns sway** 0.25 to 0.6 degrees, each at its own speed.
- **About 16 fireflies** in `add` drift and blink.
- **Eyes act:** blink and wake by scaling the eyes over closed lids.
- **Balloons pop** from 0 to 1.08 to 1 in 0.36 s, and leave the same way.

## Type

Patrick Hand SC, about 54 px on a 1080 px wide frame, `#3a2b20` on a `#f3ead0` balloon with a `#4a3a2a` line. A few
words per balloon, one balloon at a time. Name another hand-lettered font when the script needs one.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The glow is the brightest thing in the frame, and it lights what is near it.
2. At least four depths: far crowns, middle crowns, the stage, near leaves.
3. No surface is a flat fill, and single leaves are sharp in every crown.
4. Faces and balloons read at phone size, and no leaf covers them.

## Build with the tools

Build one scene with `picsart_scene_patch`: sky, far crowns, middle crowns, ground, figures, glow, near leaves,
fireflies, balloons. Make it 60 px larger than the frame each way and place it as a `scene_ref` with
`fit: "none"` that carries only the finish. Check full-size stills for sharpness, then a contact sheet.

## Do / don't

- **Do** keep the dark parts green, and let the glow find the character.
- **Don't** use pure black, neon, outlines, a second strong light or quick camera moves.
- Not [misty watercolour](misty-watercolour.md): that one is pale, and mist takes the place of detail.

## Originality guard

Invent the animals and the forest. Do not copy a named illustrator's characters, compositions or dialogue.

## Proven on

Just me: a snail with a lit shell wakes a sleepy owl (11 s, 1080×1920, reviewed on contact sheets).
