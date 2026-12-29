# 3D animated movie

The look of a 3D animated feature film: a rounded, big-eyed character with soft skin, sculpted locks of hair and
knitted clothes, acting in close-up in warm light against a cool, blurred world. The face carries the story.

This is a 3D scene (`composition.space: "3d"`): read the 3D authoring recipe (`picsart_scene_recipe scene-3d-authoring`)
first; this page adds only what makes the look. For plasticine see [3D claymation](clay-3d.md).

## Finish

24 fps with smooth, eased acting. Default 10 seconds, 16:9 (1920×1080), one character and one small event, unless the
story asks otherwise. The numbers below are ours: start there and tune by render.

## Palette

A warm character on a cool ground: skin, hair and one knit in warm colours, the background a gradient from deep blue to
pale grey-blue. Hair takes three close tones over a darker cap. Keep the same colours in every shot.

## The medium

- **Smooth meshes, one per part**, built with `picsart_scene_build_model`. The head is a single mesh with cheeks, chin,
  eye sockets, muzzle, nose and the groove under it raised as soft bumps, never balls stuck on a sphere.
- **Materials** differ by `roughness`: skin 0.5, hair 0.35, lips 0.36, eye white 0.08, iris 0.12, knit 0.9; `metallic` 0.
- **Painted skin**: a face texture on the head (`content.materials`, `baseColorTexture`) with blush on the cheeks and
  nose, a soft shade in the sockets and a few freckles. Plain one-colour skin reads as plastic.
- **Light**: the `studio` preset with a warm key from above to one side (soft shadows), a weak blue fill and a strong
  warm rim that outlines the hair. A lens near `fov` 28 for close-ups.

## The character

- **Eyes**: large white balls; the iris is its own cap with a painted texture (fibres, a dark outer ring, the pupil, a
  highlight) and turns on its own to look. An upper lid that rotates to blink, with a lash line, and a lower lid.
- **Brows** are their own meshes of fine strands, keyed to rise and tilt. They do half of the acting.
- **Mouth**: a few separate shapes (smile, open, a round "oh") switched with `opacity` step keys.
- **Hair**: 20 to 40 thick ribbon locks that overlap, not single strands.
- **Rig**: every head part is a child of one empty carrier at the neck, so one rotation turns the whole head. Eyes,
  lids and brows keep their own keys on top. The body has its own carrier.

## Motion habits

- **Acting is keyed by hand**: the plan takes any small beat of the face, head or body, such as a sneeze.
- **Eyes lead, the head follows** a few frames later, then the body.
- **Never frozen**: a slow bob of a few millimetres and a blink every 2 to 4 seconds (about 0.08 s down, 0.16 s up).
- **Wind up, snap, settle** for a big action: a sneeze leans back slowly, throws forward in under 0.2 s, then eases out.
- Switch a mouth shape on a fast move or a blink, so the change does not pop.
- The camera stays calm: a slow push in, or a cut to a closer view.

## Type

The acting tells it; words, when the story has them, are a narrator and captions. The mouth shapes are for expression, not
lip-sync. A title is rounded, warm and off the face.

## Keep it light

A heavy scene can stall the editor while it plays.

- Under about 180,000 triangles in the whole scene, with hair under half of that; each mesh under about 20,000 vertices.
- At most 16 distinct assets render in one export: share part models and recolour them with `materials`.
- Build with a vignette only. Depth of field, `ambient_occlusion` and motion blur are heavy: add them last, one at a
  time, and only when the user wants the richer render.

## Frame checklist (on top of [FRAME.md](FRAME.md))

1. The eyes look at something: both irises agree, and each has a highlight.
2. The upper lid touches the iris; a full white ring around it reads as a stare.
3. The rim light separates the hair from the background.
4. No gap shows between the hair and the head, or the head and the collar, at the widest turn.
5. The mouth sits on the face in profile as well as from the front.

## Build with the tools

Build and preview the head with its eyes first (`picsart_scene_preview_model`), and go on only when that still is
appealing. Then add hair, clothes and the prop, place them as `model` layers joined with `parentId`, and key the
acting. Validate, look at one contact sheet at the story's beats, then export when asked.

## Do / don't

- **Do** spend the work on the eyes, brows and lids; **don't** add detail to what the lens blurs.
- **Do** break the symmetry: a lock out of place, a tilted head; **don't** mirror the hair.
- **Don't** promise film-studio rendering: single hairs, real cloth and skin that glows from within are not built here.
- **Don't** generate the video with a model; the result is an editable scene.
- **Template rules, this style's choices** ([recipe-template](recipe-template.md#rules-that-hold-for-every-recipe)):
  - A finish belongs to the page: the blush, freckles and iris are painted textures, so they travel with the parts.

## Originality guard

Design your own character. The method is the style; never copy a named studio's or creator's characters, faces or sets.

## Proven on

A girl in a knitted scarf who follows a snowflake with her eyes until it lands on her nose and she sneezes (10 s,
1920×1080, 24 fps), built with these tools.
