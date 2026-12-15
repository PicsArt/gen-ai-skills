# 3D claymation

A cinematic claymation cartoon built in the native 3D scene: hand-sculpted plasticine characters with imperfect
geometry, subtle fingerprints, pressed seams and soft dents, expressive faces, sculpted hair and handcrafted
clothing, in a miniature physical world where everything is made of the same clay. Animated on ones at 12 fps,
with no motion blur, and filmed like a small film set: close-ups and moving camera angles.

This is a 3D scene (`composition.space: "3d"`): read the 3D authoring recipe (`picsart_scene_recipe scene-3d-authoring`)
first; this page adds only what makes the look. It is not `clay-on-twos` (flat 2D plasticine on twos): never apply
that preset or its looks here, and never generate the video with a model.

## Finish

12 fps, every pose a held frame, zero motion blur; matte clay under soft studio light, ambient occlusion in every
crease. Default 10 seconds, 9:16 (1080×1920), unless the story asks otherwise.

## Palette

Each character keeps a few flat clay colours (a suit, skin, hair, one accent) and keeps them in every shot. The world
is in quieter clays: off-white, soft greys, muted greens and browns. Every surface is clay: one
matte material family, differing only in `baseColor`. No glossy plastic, no metal shine, no flat vector fills.

## The medium

- **Custom irregular meshes.** Every part is your own mesh built with `picsart_scene_build_model` (`script`, `mesh`
  calls), never a primitive left smooth: lumps a few millimetres high, thumb dents with fingerprint ridges, pressed
  seams where two pieces of clay meet, slightly uneven symmetry. A smooth sphere or a perfect bevel reads as a toy.
- **Clay** is one material on every part: `roughness` 0.72, `metallic` 0, no clearcoat.
- **Light**: the `studio` lighting preset, a warm soft key from above to one side with soft shadows
  (`shadow.softness` about 0.5, ours, tune by render), a cool fill and a gentle rim. `ambient_occlusion` (about
  `intensity` 1.4, `radius` 0.18, ours) darkens the seams and the contact under feet.
- **Grade**: `color_grade` with `toneMapping` `agx`, small contrast and saturation lifts (ours, tune by render).
  A lamp or a window may glow (`emissive` with a `glow` effect); a lit surface never does.
- **Scale**: a character about 0.8 m tall in scene units, so the AO radius reads as a crease, not a stain.

## The character

- **Sculpted, not drawn:** a head with a sculpted nose, cheeks and a pressed smile, eyes or goggles set in, hair as
  sculpted coils, locks or a ponytail; clothes as puffy clay panels with stitched or pressed seams, belts and cuffs.
- **Parts at joints:** torso, head, upper arm, forearm with mitten, thigh, shin with boot, each a model with its
  origin at its joint, placed with `parentId` so a turn of the shoulder carries the arm (a parent passes its scale
  on to its children).
- **Consistency:** build each part once and reuse the same GLB in every shot; a second character reuses the same
  part GLBs, recoloured with `materials` and with its own hair.

## Motion habits

- **On ones at 12 fps.** Root `fps` 12; key every frame you pose with `easing: "step"`, so each frame is a held
  sculpted pose. No `shutterAngle`, no `motionBlurSampleCount`.
- **Anticipation, weight shift, follow-through.** Before a move, the body dips the other way; during it, the weight
  shifts from foot to foot and the hips lead; after it, hair, a ponytail, a tail or a scarf keeps swinging and
  settles (a damped spring sampled per frame works well).
- **Feet stay planted.** Solve the legs (and the hands on a held prop) by two-bone IK from where the foot or hand must
  be, so nothing slides or passes through the ground.
- **Cinematic camera.** Mix wide establishing shots with close-ups, a low hero angle, an over-the-shoulder, a
  first-person view (hide the head and torso parts with `opacity` 0), a top-down shot. Cut with step keys on the
  camera; inside a shot the camera may move every frame.

## Type

Text is sculpted clay too: a rope of clay that follows the letter's skeleton, with the same dents and prints,
built as a model and written on letter by letter (each letter scales in with a small overshoot). A word pressed
into the ground is a relief in the ground model.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. Every surface looks hand-pressed: lumps, dents and fingerprints are visible in a close-up.
2. Nothing is glossy; the clay is matte with soft highlights only.
3. Seams and contacts are darkened by AO; feet sit on the ground with a soft contact shadow.
4. No motion blur; each frame is a crisp held pose.
5. The same character has the same colours, hair and proportions in every shot.
6. A move shows its anticipation before and its follow-through after.

## Build with the tools

Write one build script per part kind and build it with `picsart_scene_build_model`. Place the parts as `model`
layers joined by `parentId`, and the sets as models of their own. Validate, look at one contact sheet across the
shots, then export.

- **At most 16 distinct assets render in one export.** A film with two characters, an animal and several sets
  passes that fast: share part GLBs between characters, recolour them with `materials`, and reuse set pieces
  (one fir, many placements) instead of building variants.
- **Keep each build script well under 1 MB** and each mesh under about 20,000 vertices; split a dense set into two
  models.
- **A part that leaves the shot** gets an `opacity` 0 step, or a layer window (`start`, `duration`) per shot.

## Do / don't

- **Do** make every mesh irregular; **don't** leave any shape smooth or perfectly symmetric.
- **Do** keep roughness near 0.72 on everything; **don't** add clearcoat, metal or gloss.
- **Don't** apply `clay-on-twos`, its looks or any clay look preset, and don't use generative AI video.
- **Don't** smooth the motion with motion blur or eased in-betweens across a cut.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - A finish belongs to the page: the fingerprints and dents are in the meshes, so they travel with the parts.

## Originality guard

Design your own characters and sets. The method (hand-sculpted plasticine, prints and dents, matte clay, 12 fps
on ones) is the style; never copy a named studio's characters, faces or sets.

## Proven on

A multi-shot film of two sculpted characters and an animal (18.6 s, 1080×1920, 12 fps), and a clay chef who flips a
pancake and catches it (the preview tile: 3 s at 12 fps, 16:9, a loop, from its own 16:9 scene), both built with
these tools.
