---
name: character-rigging
description: Build and animate a 2D cartoon character with rig-humanoid, rig-face, walk_cycle, acting, rig controls and drivers, two-bone IK, draw order, tapered ink lines, lip sync, a cut-out puppet built from named SVG parts, sockets, reach, held props and shape morphing. Covers twist-free outlines, outline keyframes vs morph targets or per-vertex tracks, blend-target hygiene, timing, volume-keeping squash, face visemes and blinks, scene-to-scene morph transitions, bending a picture over an art mesh, and explicit skin weights. Use when making a cartoon, cartoon film or character rig, especially when a mascot walks, waves, presents a product, points or talks. Also use for smiles, blinks, lip sync, mouth shapes, squash and stretch, bounces, wobble, breathing, morphing one drawing into another, hiding cuts with morphs or bending an image, text or composition.
metadata:
  category: authoring
  version: '1.10'
  ported-from: shape-morphing 1.8 at 59.45.0
---

# Cartoon characters and shape morphing

Field names are the `path` item's (`picsart_scene_capabilities` with `sections: ["schema:ShapeContent"]`); the outline mechanics are in
[references/outline-mechanics.md](references/outline-mechanics.md).

For a cartoon presenter introducing a product, comparing options or pointing down to a link,
read [Presenter gestures](references/rig-clip.md) before writing poses.

## Making a cartoon: read first

- [Character rules](references/character-rules.md): what a cut-out character must do before it acts
  (clothes follow every joint, the shoulder rises with the arm, foot and shoe are one piece, a pose plan
  and a cover map, real motion and reference videos).
- [Faces without outlines](references/outline-free-faces.md): a pupil that cannot leave its eye, the lid patch, brows above it, brows that carry the mood
- [A cartoon film](references/cartoon-film.md): plan before spending credits, one world for the film,
  sets and props, staging, late layers on their own clock, one document per scene and the review loop.

## Named motions on a rig

A rig document can declare root `actions`, named motions an instance plays: bone tracks go in
`actions.<name>.layers`, drawing and order selectors in `actions.<name>.parameters`. Keep the
skeleton and painted weights once, with static rest transforms; place the rig once and use the
`scene_ref`'s `content.animation` to blend one action into the next (walk→idle). Set
`content.blending: "pass_through"` so limbs can reach beyond the rig's frame without canvas padding:
under pass_through the frame sizes and places, it does not clip. A layer treatment that needs a
composited result (mask, effect, non-normal blend, opacity below 1, motion blur, mesh, stroke or shadow,
adjustment or look) isolates and clips it. Action bodies have time keys, no `{"$eval": …}` or expressions;
layer expressions and constraints run after the mix. Step channels switch immediately. Delayed first
keys need the `beforeFirst: "rest"` action policy. `animations` is a layer field and the action stack is
`content.animation`; root `actions` are distinct from a track content's sequential `clips`. `rig-humanoid` and
`rig-humanoid-front` (the same body from the front) declare actions: `scene-animation-reference`. The schema is `picsart_scene_capabilities` with
`sections: ["schema:SceneAction"]`; the full crossfade example is in
`picsart_scene_recipe scene-animation-reference`.

## 0. Cartoon character rigs

A 2D cartoon character starts from a catalog rig (`scene://rig-humanoid`, `scene://rig-face`) or from named SVG parts built with `picsart_scene_build_model`. Read only the section the step needs, with `picsart_scene_recipe` `{name: "character-rigging", reference: <file>}`:

| Step | Read | Covers |
|---|---|---|
| Build a character from an SVG sheet | `references/rig-build.md` | the sheet, `character: {svg, check, view, duration}`, parts, face and hands; the frozen sheet prompt is `references/part-sheet-prompt.md`; a cut-out puppet from one picture is `references/cut-out-puppet.md` |
| Place a rig in a scene | `references/rig-place.md` | the two catalog rigs, `scene_ref` placement and size, sockets and held props, the bone map, draw order, head turn; sockets and held props in full are `references/sockets-and-props.md`, the 2D head turn `references/head-turn.md` |
| Bring a rig made in Spine | `picsart_scene_import_spine` | the skeleton .json, its .atlas and PNG pages (or one .zip) become an editable rig scene with its animations as actions, a scene that plays it, and a report of what was approximated or left out; a binary .skel and unsupported attachments or constraints are refused by name; review `playbackUrl` in `picsart_scene_editor`; the cartoon flow is in the animated-story use case |
| Know a rig's controls | `references/rig-controls.md` | the standard control names and ranges (visemes, moods, arms, hands, held props, head) |
| Act: walk, gesture, act, drive | `references/rig-act.md` | IK, gesture arms and the wave rule, `walk_cycle`, gestures, `acting`, actions, parameter drivers, ink lines |
| Story reactions | `references/story-motions.md` | Choose a front, three-quarter or side gesture for greetings, listening, surprise, invitations, apologies, relief, help, comfort, hesitation, suspicion, excitement, embarrassment or disagreement. |
| Your own gesture | `references/rig-clip.md` | a `clip`: look first, poses, overlay, touch, the check's numbers, three tries, the look |
| Hand-built limbs, skin, pins | `references/character-motion.md`, `references/skin-weights.md`, `references/live-pins.md` | a rig no template fits |
| Plan a cut-out character, check it before it acts | `references/character-rules.md` | clothes at every joint, shoulder with a raised arm, foot and shoe, the pose plan and cover map, real motion |
| Make a cartoon film of several scenes | `references/cartoon-film.md` | the scene table, one world, sets and props, staging, late layers, one document per scene, the review loop |

A cut-out puppet or side rig cut from ONE finished picture, with drawn poses, is `references/cut-from-one-picture.md`
(`picsart_scene_cut_parts`). The pictures it is cut from (the base, only the sheets this picture needs, a drawn pose per
plot beat the cut cannot bend into) are `references/picture-sheets.md`, read before anything is generated.
For a side-view photo, read `references/photo-walk.md` before generating edits. It covers the one-call photo cut, joint markers, far-arm repair and the measured walk.
For drawn outlines use `labels.regions.edge`: `"light"` for a pale rim or `{ color: [r,g,b] }` for a sampled line.
Read `references/cut-any-edge.md` for other boundaries.

Rules that hold on every step: animate only the rig's parameters (key them in the layer's `content.parameters`, or apply a rig preset); never write joint Lua by hand; verify a walk or a gesture on a `picsart_scene_contact_sheet`.

## 1 to 11. Morphing an outline

A path whose outline changes over time (one drawing becomes another; squash, bounce, faces, scene-to-scene morphs, bending a picture, explicit skin weights): read `references/morphing.md`; its sections are numbered 1 to 11 and each names the technique it covers. Its companions: `references/art-mesh.md` (bending a picture over a mesh), `references/layer-follow-through.md`, `references/traced-svg.md`, `references/outline-mechanics.md`.

## Tuning by hand — `picsart_scene_tune`

Open it as `motion-design-craft` describes. `rig-humanoid` and `rig-face` already declare their controls; a custom character exposes its own as `scene-building-basics` "Reusable parts" says. To keep a finished character, `picsart_scene_library_save` saves it under `Picsart Scene Library/Characters/<name>` with `name`, `kind: "character"`, `rights: "own"` (or `"licensed"` with a `license` note), and `scene` (the document or its HTTPS URL). Put render kinds (`vector`, `cutout`, `3d`, `live2d`, `spine`) in `tags`; assets and controls are derived from the scene. `previewUrl` supplies the portrait, or omit it to render one at `previewTime` (default 0); `videoUrl` is an optional demo. `pick: true` picks that version. A character drawn in several views (front, three-quarter, side) saves each under the same `name` with `view` (`front`, `threeQuarter` or `side`): one item, a version history per view. `picsart_scene_library_list` with `kind: "character"` returns the picked version or newest, its durable `sceneUrl`, controls and version count; `tag`, `name` and `folderUid` filter it. USE a saved character with `picsart_scene_apply_template`, `uri: "library:<libraryId>"` (picked version or newest, the front view of a character saved in views), a `uri` from the item's `views` (`library:<libraryId>#side`) or its `sceneUrl`: reference mode (the default) returns a `scene_ref` snippet naming its URL, which `picsart_scene_patch` adds as a layer (`add`, `kind: "layer"`); inline mode copies its body into the host as a scene asset, which makes the scene several MB larger, so keep it by reference.

## Not expressible (format findings, not rules)

- Weight-indexed in-betweens: no target "at weight 0.5"; the mid pose is a second target cross-faded
  by hand (`references/morphing.md` §3).
- Curved vertex trajectories: a vertex keyframe takes no spatial tangents (`inTangent`/`outTangent`
  are honoured on `position`/`anchor` only), so an arc needs a breakdown keyframe.
- A target's `weight.expression` reading another target's weight directly: unverified; the
  corrective pattern goes through parameters.
- No priority/override between procedural targets (VRM `overrideMouth`/`overrideBlink` block/blend):
  conflicts are authored by hand.
- `closed` is static and the hole count fixed: topology never morphs.
- No automatic volume preservation under a squash target.

## Films are scenes of scenes (no joiner tool)

A character rig or a shot is its own scene with its own Drive `sceneUrl`. The film that joins shots is just a root scene whose layers sit on a track of scene assets: `assets: [{id:"shot1", type:"scene", uri:<shot1 sceneUrl>}, ...]` and a `track` of clips that reference them in order, the root's `composition.duration` the sum of the clips (the film plays and exports only to it). Build and edit each shot alone (`returnSceneUrl: true` on every edit keeps it small), then export the root; the export fetches the nested scenes server-side. Nothing to call to "join" them.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `background-music`: `../../../animated-explainer/library/background-music/GUIDE.md`
- `large-scene-assembly`: `../large-scene-assembly/GUIDE.md`
- `motion-design-craft`: `../motion-design-craft/GUIDE.md`
- `motion-pattern-library`: `../motion-pattern-library/GUIDE.md`
- `motion-review`: `../motion-review/GUIDE.md`
- `scene-animation-reference`: `../scene-animation-reference/GUIDE.md`
- `scene-building-basics`: `../../../animated-explainer/library/scene-building-basics/GUIDE.md`
- `visual-styles`: `../../../animated-explainer/library/visual-styles/GUIDE.md`
- `voice-over-generation`: `../../../animated-explainer/library/voice-over-generation/GUIDE.md`
