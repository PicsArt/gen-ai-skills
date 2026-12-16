---
name: scene-3d-authoring
description: Build a 3D scene (a composition whose space is 3d) - models (imported, ready-made or built from your own Blender script), camera, lighting presets, floor, groups and parenting, model parameters, 3D motion presets (drop_in, fly_in_arc, snap_settle, bounce, idle_bob, wiggle, turntable; camera orbit, dolly, push_in, crane, whip_pan) - then render and measure it. Use when making a product or toy showcase, a build-up sequence of parts, an object that builds itself and then moves (drives, walks, unfolds), a turntable, a 3D title or any 3D document, or when 3D motion lands wrong, sinks into the floor or fails to evaluate. Not for a 2D cartoon character, face or mascot (shapes and the cartoon rig templates, in the character-rigging skill when it is among your skills), nor for flat layers in depth (photo cards that flip, a camera orbiting cards or panels) - that is a 2D scene with layer depth and the composition camera, in scene-animation-reference.
metadata:
  category: authoring
  version: '1.1'
  ported-from: 3d-authoring 1.1 at 59.45.0
---

# 3D scenes — models, light, motion, render

Give `useCase: "scene-3d-authoring"` when you read `picsart_scene_capabilities` or the recipe index.

Tools in order: `picsart_scene_import_model` or `picsart_scene_build_model`, `picsart_scene_preview_model` (a job: `picsart_job_status`), `picsart_scene_patch` / `picsart_scene_apply_preset`, `picsart_scene_validate`, `picsart_scene_contact_sheet`, `picsart_scene_export`.

A 3D scene is a scene whose composition says `space: "3d"`: metres, y up, rotations in
degrees about x then y then z (intrinsic). Its layers are objects (a `model`, a `media` or 2D-scene card,
a `scene_ref` group, or a `light`), it is seen through one camera, and it plays as a rendered video:
`picsart_scene_contact_sheet` and `picsart_scene_export` render it, whether the 3D scene is the document
itself or one a 2D scene plays through a `scene_ref`. **Ask `picsart_scene_capabilities` for
`schema:Composition3D` and `schema:Layer3D` before writing a field** — a 3D object refuses 2D placement
fields (`anchor`, `effects`, `looks`, `transforms`) by name.

Flat layers in depth are not a 3D scene. Photo cards that flip in, panels that fan out, a camera
that orbits them: keep the 2D scene and give its layers `z`/`rotationX`/`rotationY` under the
composition camera (`picsart_scene_recipe scene-animation-reference`, "Depth and the camera"). The catalog
entries that work that way are tagged `2.5d` (`flip_in`, `flip`, `tilt_3d`, and the camera moves
`orbit`, `dolly`, `push_in`).

A look the 3D fields do not reach (custom geometry, particles, a shader-like effect) can be a three.js
module you write, played by a 2D scene: read
[references/three-js-scenes.md](references/three-js-scenes.md) for the module contract, a starter and
its render limits before writing one.

Every asset a 3D scene names — a model, a picture, a video — is a public https URL. Build the
document inline and change it with `picsart_scene_patch`.

## Start from a frame, a camera and a light

```json
{ "version": "1.0",
  "composition": { "space": "3d", "width": 1920, "height": 1080, "fps": 30, "duration": 8,
    "camera": { "eye": [0, 0.75, 1.7], "target": [0, 0.08, -0.1], "shutterAngle": 180 },
    "motionBlurSampleCount": 8 },
  "assets": { "brick": { "type": "model", "uri": "https://cdn.example.com/brick.glb" } },
  "layers": [ { "id": "b1", "content": { "kind": "model", "assetId": "brick",
      "materials": { "*": { "baseColor": "#e3000b", "roughness": 0.35, "clearcoat": 0.6 } } },
    "transform": { "position": [0, 0, 0], "scale": [10, 10, 10] } } ] }
```

- **Camera.** `eye` is where it stands, `target` what it looks at, both in metres; `lens.fov`
  is vertical degrees (default 35). Frame the subject by moving the eye, not by scaling the
  subject. `shutterAngle` 180 with 8 samples is film motion blur for the whole frame. The lens is a
  perspective lens only: `fov` runs 1 to 179 degrees and `fisheye` bends it, and there is no orthographic
  camera. For a nearly flat, isometric-looking view set `fov` to a few degrees and put the eye far back (not
  rendered here; check it on a contact sheet before relying on it).
- **Light.** Set `composition.lighting` (`schema:Composition3D`): a `preset` — `studio`, `dark`,
  `sky` or `white_room` — then tune any one light over it (`key`, `fill`, `rim`, `ambient`: a key's
  `intensity`, `color`, `direction`, `shadow.softness`). `background`, `environment` and `ground`
  finish the look: a warm paper sweep with a soft-shadowed key is `studio`; a low orange key from the
  side with a dusk-gradient `background` reads as sunset; near-black with a bright cool `rim` is dramatic.

- **Post effects.** `composition.effects` is the 3D scene's post stack: `glow`,
  `ambient_occlusion`, `depth_of_field`, `color_grade`, `vignette`, `film_grain`,
  `channel_shift`. Their params, ranges and units are the `space: "3d"` entries of
  `picsart_scene_capabilities` `effects` — `sections: ["effect:ambient_occlusion"]` for one, or
  the whole `effects` section, keeping the entries whose `space` is `3d`. A glow spreads only emitted light: a lamp or an LED
  (`emissive` with an `emissiveStrength` above the `threshold`), never a lit surface.
- **Floor.** `ground` is the plane y = 0 and takes the key's shadows. An object stands on it
  when its lowest point is at y = 0 — see *Models* for where that is. Over a drawn floor the
  backdrop shows only where the floor does not: a camera looking down sees floor, not sky. To
  show a gradient or sky, lower the eye or raise the target until the horizon is in frame.
- **Seamless sweep.** A lit floor never matches an unlit backdrop: the lights shade it, so its
  horizon shows. `ground.shadowOnly: true` over a `background` draws the backdrop itself as the
  floor, with only the shadows on it (`studio` does this), and no horizon at any camera height.
- **Matte.** `ground.shadowOnly: true` with no `background` renders a matte that carries the
  shadows onto whatever 2D scene plays it.
- **Casts nothing.** A sky dome or a far backdrop model takes `content.castShadow: false`: it neither shuts
  the key out nor widens the shadow's fit, which follows the casters only, so shadows stay sharp.

## Models

A glTF model uses a `model` asset at a public https URL. Asset keys are identifiers: `p3004`, never `3004`.

- **Origin at the base.** The origin is what `position` places, what a turn pivots on and
  what a squash flattens toward. With the origin at the centre of the base the object stands on
  the floor at `[x, 0, z]` and squashes onto it. A model whose origin is elsewhere is lifted by its
  height (the import and build reports give `bounds` as min, max and size in scene units, and `clipSeconds`), or fixed in the file it came from.
- **Bring a model in.** `picsart_scene_import_model` takes a model file (its description lists the
  formats) from a public https URL and returns one uncompressed GLB plus a report of its nodes, bones, morph targets,
  materials and clips, with the model parameters it proposes. `expose` picks the parameter kinds (`bones`, `morphs`, `materials`, `clips`);
  a bone a clip already turns is proposed only when `bones` is named, so a walk clip still walks.
  Look at it with `picsart_scene_preview_model` (a still or a turntable) before building on it.
- **A ready-made model.** `picsart_scene_build_model` builds one GLB: `character` (a rigged toy
  bear with `blink`, `aa`, `happy` and body controls such as `headNod`, `leftUpperArmRaise`) or
  `set` (a meadow of props: path, hills, trees, flowers, blocks, mushrooms, castle, clouds, fence,
  bunting, balloons, sky; the same arguments build the same model). `sky` is an unlit dome: give that
  layer `castShadow: false`. Build the far set (sky, hills, clouds) and the near one (trees, fence,
  flowers) as two models.
- **A model nothing else has: write it.** When no import fits (a train, a chair, a logo in relief, a
  machine part), `picsart_scene_build_model` with `script` builds your own model in an empty
  scene and returns it as one GLB, like the other builds. The script is a short list of calls, one
  per line (`x = cube(...)`, `join(...)`, `x.location = (...)`), not Python: shapes, modifiers,
  booleans, joins and materials from a fixed list, with no imports, loops, `if`, functions or
  arithmetic. It may have up to 2000 statements and 2000 objects, and up to 1,000,000 faces in one
  object and 2,000,000 in all. A script that breaks a rule is refused with the line, the rule and a
  hint: fix that line and call again.
  How to plan, build and check such a model:
  [references/model-from-script.md](references/model-from-script.md).
- **A built or imported model is saved only when you save it.** Import and every GLB build answer
  with the GLB `url` (on expiring storage) and the `jobId`; nothing goes to your scene library. In
  this 3D scene, place `url` as a `model` asset and set its parameters and actions on that layer.
  To keep it, or to use it in a 2D scene, call `picsart_scene_library_save` with `jobId` and a
  `name`: it saves one model scene (kind `model`) that declares the model's parameters as its own,
  and its `sceneUrl` goes in a 2D scene as a scene asset or `scene_ref`. Saving files the GLB in
  the user's Drive and the saved scene carries that Drive URL, so a saved model outlives the expiring
  `url` of the build. Do not upload the GLB to Drive yourself.
- **Materials.** `content.materials` overrides by material name, `"*"` for all of them.
- **Model parameters.** A knob the model declares (a colour that makes the studs glow, a bone,
  a shape key) is set per layer through `content.parameters` — a constant or a track, so it can flash
  on a beat. What a parameter binds, aggregate mode, response curves, several actions mixed in tiers,
  lip sync, the standard character control names and a car without bones:
  [references/model-parameters.md](references/model-parameters.md).
- **Steam, smoke, a trail behind a mover, overhead wires and cables** are particles and a `wire` content:
  [references/model-parameters.md](references/model-parameters.md), "Steam, smoke and wires".
- **A face or screen on a model** is a material texture slot, not a card:
  [references/model-parameters.md](references/model-parameters.md), "Faces and screens on a model".

## Groups and parenting

- **Group** — several objects that move as one: a `scene_ref` layer whose scene is a 3D
  scene with only `space` (and `duration`) in its composition. The group's `transform` and
  `animations` place the whole; its objects keep their own motion inside, on the group's clock.
  A sub-assembly built beside the main model, then flown in, is a group.
- **`parentId`** — one object rides a sibling's placement (position, rotation, scale) at
  every instant, keyframes and expressions included; opacity and time stay its own. Use it for
  a part that must stay attached to something that moves.
- **A carrier** — motion with nothing drawn, for several objects to ride: a group whose scene
  has no layers, holding the motion, and the objects parented to it. An object's own
  `animations` then stay free for its entrance or its loop.

  ```json
  "assets": { "rig": { "type": "scene", "scene": { "composition": { "space": "3d" }, "layers": [] } } },
  "layers": [
    { "id": "rig", "content": { "kind": "scene_ref", "assetId": "rig" },
      "animations": { "position": { "keyframes": [{ "time": 0, "value": [-1, 0, 0] }, { "time": 2, "value": [1, 0, 0] }] } } },
    { "id": "car", "parentId": "rig", "content": { "kind": "model", "assetId": "car" } }
  ]
  ```

## Controls and actions on a group

A character is a group built once and played many times: the scene declares **controls**
(`parameters`), its parts read them in expressions, and **actions** key the controls over time.

- **Controls are streams.** A 3D scene's `parameters` of type `number`, `boolean`, `vec2`, `vec3`, `color` or
  `text` are live values of that scene (the root's too). A layer's expression reads one as
  `ctx.composition:getParameters():swing()` and sees it change on the scene's clock. The same call in
  a group's scene reads that scene's controls, never the root's.
- **Parts at joints.** One `model` layer per part, each placed by an expression over the controls: an arm's
  `rotation` is `Vec.v3(ctx.composition:getParameters():armSwing(), 0, 0)`, a leg's reads `legSwing()`, the body's
  height reads `bounce()`. Proportions are controls too (`armLength`, `legLength`): another character is the
  same scene with other values bound.
- **One GLB, node-bound parameters.** A character exported as one model with its joints as nodes needs no part
  layers: declare its parameters in the GLB (`bind: "node:upperarm.r.rotation.z"`) and bind each on the model layer in
  the scene, as an expression over the control: `"parameters": { "armSwing": { "expression": "return
  ctx.composition:getParameters():armSwing()" } }`. A binding is written in the scene, so `ctx.composition` is the
  scene's controls (a group's own scene inside a group) and `ctx.layer` is the model's declarations. A control the
  scene does not declare is `parameter_read_unknown`, naming the scene's; so is a suffixed read of one
  (`swingVelocity()`, `swingDirection()`, `swingSince()`), which the sampler does not read there: read `swing`
  itself. A read cycle through a control (a control computed from the model's parameter that reads it) is refused
  by the sampler, naming both. A default inside the GLB
  (`extras.mpParameters`) that reads `ctx.composition` is refused as `model_param_default_reads_scene` at the bake and export (validate does not read the GLB, so it
  passes there): an asset names no scene's controls, so its scene binds them instead.
- **Actions key controls.** The scene's `actions` carry `parameters` tracks (keyframes, like a 2D rig's):
  `"actions": { "walk": { "duration": 1, "parameters": { "armSwing": { "keyframes": [...] }, "legSwing": {...} } } }`.
  The same body plays on any character whose scene declares those controls. An action's `layers` tracks are refused
  in a 3D scene (`action_layers_3d_unsupported`); key a control and read it instead.
- **Play it on the group.** `content.animation` on the `scene_ref` is the stack, as on a 2D scene: `[ { "action": "walk",
  "duration": 3 }, { "action": "wave", "start": 3, "fade": 0.25 } ]` is walk, then wave, with a
  0.25 s fade. The entries run on the scene's own clock; `trim` and `speed` with `animation` are refused. A 2D scene
  that plays a 3D scene refuses `animation` (`scene_ref_animation_3d_unsupported`: it is baked once as a picture), and
  so does a 3D scene playing a 2D card; place the 3D scene as a group in a 3D scene instead.
- **Who wins.** A control the caller binds on the `scene_ref` (`content.parameters`) to a constant or to
  keyframes is the caller's: the actions leave it. Unbound, it is the mix of the actions that key it, resting at the
  declared `default` where none plays. A binding written as an expression builds on the action's value, which it reads
  as `value`: `{ "expression": "return value * 1.5" }` scales a playing walk, never replaces it. A binding or
  `animation` weight written as an expression that reads `ctx` is refused (`scene_group_expression_reads_host`): it
  would run in the group's scene, so bind a value, a track, or an expression of its own time. A track binding on a
  group with `trim` or `speed` is refused (`scene_group_track_binding_clock`).
- **The trap.** Binding a **constant** to a control `walk` keys switches that part **off**: `parameters: { "armSwing": 0 }`
  freezes the arms under a playing walk, and the validator warns `scene_ref_parameter_overrides_action`. To change the
  part, bind an expression over `value`; to leave it to the action, bind nothing.
- **Not here.** Per-layer keyframes inside the scene do not mix with a stack; only controls do. A bound
  scene's constant `{"$eval": …}` expressions read the bound or default value, never the playing action; only a layer's expression
  reading `getParameters()` follows it.

## Lights

- **A light layer** — `content: { kind: "light", type: "point" | "spot", intensity, color }`: a light that
  stands in the scene, placed by the layer's `transform` and `animations` and parented by `parentId`. The rig's
  `key`, `fill` and `rim` are directional and light everything; a light layer lights what is near it. `scale`
  and `opacity` on it are refused (`light_layer_field`); dim it with `intensity`.
- **Units.** At 1 m a surface facing it is as bright as under a key of the same `intensity`; it falls off as
  `1 / d^decay` (`decay` 2 by default), and `range` (metres) fades it to nothing there.
- **A spot** shines along the layer's −z: `rotation: [-90, 0, 0]` shines straight down. `angle` is degrees from
  its axis to the cone's edge (default 30), `penumbra` 0..1 softens the edge.
- **Shadows.** `shadow: { softness }` makes it cast them (a point light every way; a spot's `angle` at most 85);
  omitted, it casts none. Each one renders a shadow map (six for a point light) every frame: give it to the
  lights that need one.
- **Its tracks** are on the layer's clock. A colour expression returns `Color.rgb(r, g, b)` (0..1), never a hex
  string. Lights pulsing on a beat: [references/recipes.md](references/recipes.md).

## Cards

A card is a flat picture `width` metres wide (default 1), its height from the picture's aspect,
facing +z; `lit: false` shows it at its own colours.

- **Media card** — `content.kind: "media"` with an `image`, `svg`, `video` or `video_with_matte`
  asset. A video plays on the layer's clock: at layer time t it shows `trim.in + t × speed`,
  holding its last frame past `trim.out` unless `loop`. A `video_with_matte` is cut out by its
  matte. A video card is muted, played live or rendered: put the sound in the 2D scene around the
  3D one. Where a 3D scene plays live (`picsart_scene_editor`), each 2D or video card takes one
  more of the browser's drawing surfaces, and a page has about 16: keep a live scene to a few cards.
- **Scene card** — a `scene_ref` whose scene is 2D (`assetId`, or an inline `asset`): the scene
  drawn flat, its composition `width`/`height` its aspect. `parameters` are its bindings, keyed
  on the card layer's clock: a sign's text, a screen's colour, a track a 2D template animates.
  A card's body is written out: to play a template, the body declares the parameters it takes
  and passes them to one `scene_ref` layer pointing at the template. `width` and `lit` belong to
  a scene card only; a group refuses them.
- A card is a flat plane: use it for screens, signs, posters and other 2D in 3D. It does not
  follow a bone; a picture painted on a model's surface is a material slot.

```json
{ "id": "sign", "transform": { "position": [0, 1.6, -2] },
  "content": { "kind": "scene_ref", "width": 1.2, "lit": true,
    "asset": { "type": "scene", "scene": { "composition": { "width": 600, "height": 200, "duration": 4 },
      "parameters": { "label": { "type": "text", "default": "OPEN" } },
      "layers": [{ "id": "t", "content": { "kind": "text", "text": { "$eval": "label" } } }] } },
    "parameters": { "label": "PLAY TIME" } } }
```

## Motion presets

`picsart_scene_apply_preset` with `preset: "motionPreset:<id>"` puts a preset on a 3D object
(`layerId`) or on the camera (no `layerId`). Defaults are tuned; give only what you change. `orbit`,
`dolly` and `push_in` also name a 2D composition-camera preset; on a 3D scene the 3D one below
applies. Every `motionPresets` entry of `picsart_scene_capabilities` says its `space`; keep the
entries whose `space` is `3d`.

| Object preset | What it does | Params (default) |
|---|---|---|
| `drop_in` | Falls from above, lands, squashes | `duration` 0.5, `height` 0.6, `squash` 0.12 |
| `fly_in_arc` | Flies in on a rising arc, spinning, slows into place | `duration` 0.8, `distance` 0.8, `direction` right, `arc` 0.4, `spin` 1 |
| `snap_settle` | Drawn in, overshoots, swings back, squashes on contact | `duration` 0.3, `distance` 0.15, `direction` down, `intensity` 0.3, `settle` 10, `bounces` 25, `squash` 0.1 |
| `bounce` | Hops and lands, squashing, every period | `height` 0.15, `period` 0.6, `squash` 0.1 |
| `idle_bob` | Slow rise, fall and tilt that never resolves | `period` 3, `distance` 0.03, `angle` 2 |
| `wiggle` | Smooth never-repeating drift and turn | `frequency` 1.5, `amount` 0.02, `angle` 3, `seed` 0 |
| `turntable` | Turns about the world vertical, keeping its tilt | `period` 8, `direction` counterclockwise |

| Camera preset | What it does | Params (default) |
|---|---|---|
| `orbit` | Circles the point it looks at | `start` 0, `duration` 6, `angle` 360, `easing` ease_in_out |
| `dolly` | Travels along the view, target with it | `start` 0, `duration` 2, `distance` 1 |
| `push_in` | Closes in on the target, which stays | `start` 0, `duration` 3, `amount` 0.3 |
| `crane` | Rises, still looking at the target | `start` 0, `duration` 2.5, `height` 1 |
| `whip_pan` | Swings the view fast, standing still | `start` 0, `duration` 0.3, `angle` 70, `direction` left |

How they combine:

- **An object's motion is relative to where it rests.** Entrances end exactly at the object's
  `transform`, loops start from it. Move the object afterwards and its motion moves with it.
  Time is the object's own: an entrance starts at the object's `start`.
- **One channel carries one expression.** Two presets that both drive an object's position
  (say `drop_in`, then `idle_bob`) — the second replaces the first, and the result says so in
  `notes`. To follow an entrance with a loop, give the loop its own object: a group or a
  `parentId` parent holding the loop, the object holding the entrance.
- **Camera moves chain.** Each move starts where the camera is at its `start`; keyframed moves
  (`dolly`, `push_in`, `crane`) append, so `dolly` 0–2 then `crane` 2–4 runs as one path. A move
  starting inside existing camera keyframes is refused; start it at or after the last one.
  `orbit` and `whip_pan` ride whatever path is there and hold their end angle — so apply them
  **last**: a keyframed move after one cannot tell where the camera is, and is refused. They
  turn about the point the camera looks at (orbit) or stands at (whip pan) as it is at their
  `start`, so that point must have stopped moving by then. Each reads the channel the other
  turns, so a camera takes one of them: orbit through a shot, or whip pan out of one.

Worked sequences — a build of parts on a beat grid, an object that builds itself and then drives
off, the whole scene pulsing on the beat — are in [references/recipes.md](references/recipes.md).

## Render and verify

Where a node or point lands under parenting and the camera, or an orbit or dolly position at time `t`: compute it (the `computing-values` recipe), then write the same text live.

- **Validate.** `picsart_scene_validate`; a 3D document always carries a warning that a translated
  target cannot draw it — that warning is expected, nothing else is. Validation does not read a model
  at a URL: a `materials` override or `action` the model lacks shows up only when it renders, so take
  the names from the `picsart_scene_import_model` report.
- **Render.** `picsart_scene_contact_sheet` with `times` draws the moments you name into one sheet;
  `picsart_scene_export` renders the video, or one frame with `mediaType: "png"` and `startTime`. Both
  take the 3D document as it is, or a 2D scene that plays it, and draw the same frame at the same
  time. `parameters` set the scene's declared parameters on both. Look at **one** contact sheet
  through several `times`, not one render per still.

  ```jsonc
  // a bare 3D scene at fps 15 declaring `tilt`; times are multiples of 1/15 (the render's frame grid):
  picsart_scene_contact_sheet { "scene": <scene>, "parameters": { "tilt": 30 }, "times": [0.4, 1.2, 1.8] }
  ```

- **Text goes over it in 2D.** A 3D object is a model, a card or a group — no text drawn in 3D. A
  title is a 2D scene playing the 3D one through a `scene_ref` whose `parameters` carry the caller's
  values on, with the text layer beside it; render and export that 2D scene as it is.
- **Measure, don't eyeball.** Render a check view: a side or top `camera`, no `shutterAngle`, a
  small `width`/`height`, and a contact sheet with `times` around the motion — exact frames to
  look at. `picsart_media_track_motion` on the exported video (`targets: [{ bbox }]` on the moving
  part) returns the part's position every frame — of the final composite, so a 2D layer drawn over
  the part, or a background of the part's colour, moves the box too: track a check view with a plain
  contrasting `background` on the 3D document and nothing over it. Check that an entrance lands
  exactly on its `transform`, that nothing sinks below y = 0, that a moving part's box never crosses
  one already placed, and that the camera path is continuous across shot seams.
- **Pitfalls.**
  - A `parameters` name the scene does not declare is refused, naming the tool and the names it
    does declare: read them from the scene's `parameters` block, not from memory.
  - A value passed to the 3D scene is a constant or keyframes on the 3D scene's clock. One that reads
    the 2D scene around it (an `expression`, or a `by` dial) is refused as
    `scene_3d_argument_reads_host`, naming it: key the value in the 3D scene instead.
  - The render is a video at the scene's `fps`: a time between two of its frames draws one of them.
    Ask for times on the grid (`n / fps`) when comparing moments, or two "different" times can show
    the same frame.

## Gotchas

- **A one-number `scale` is one number to an expression.** `transform.scale: 10` makes a
  hand-written expression's `value.y` fail; write `[10, 10, 10]`. Presets convert it for you.
- **An expression returns `Vec.v3(x, y, z)`, never a Lua table** — `{1, 2, 3}` fails to
  evaluate. Read components as `value.x` or `value[1]`; `value * 2` and `value + Vec.v3(…)` work.
- **Another layer's depth is `getPlacement():z()`**, beside `position()` and its heading `rotationY()`.
- **The camera's `eye` and `target` have no resting value**, so an expression on one needs
  keyframes to start from; `orbit` and `whip_pan` write that keyframe for you.
- **Rotation keyframes interpolate the numbers.** `[0, 0, 0]` to `[0, 360, 0]` is a full turn;
  `[0, 350, 0]` to `[0, 10, 0]` turns 340° back. A turn about the world vertical on a tilted
  object is `turntable`, not a y keyframe.
- **Final values exactly.** A landing pose written with rounded numbers lands a hair off its
  neighbours; write the same numbers as the resting `transform`.
- **A constant bound to a keyed control stops the action.** `content.parameters: { "armSwing": 0 }` on a group
  whose `walk` keys `armSwing` freezes that part; bind an expression over `value` to adjust a playing action.
- **Something sinks into the floor.** Its origin is not at its base — lift it by its height.
- **A squash lifts the object off the floor.** Same cause: a squash flattens toward the origin.
- **The backdrop never shows.** The camera is looking down at a drawn floor; bring the horizon
  into frame, or make the ground `shadowOnly`.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `character-rigging`: `../character-rigging/GUIDE.md`
- `scene-animation-reference`: `../scene-animation-reference/GUIDE.md`
