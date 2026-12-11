# three.js scenes

A scene can play a three.js module you write: anything a three.js scene draws (meshes, lights,
shadows, fog, particles, a moving camera), rendered frame by frame when the scene renders. Use it for a
look the 3D scene fields do not reach. For models, presets and a camera you can keep editing as
fields, build a 3D scene instead (SKILL.md).

three.js modules are not available everywhere yet. When `picsart_scene_validate` answers "This scene
contains unsupported executable content", they are not: say so and build the look another way.

## The document

The root stays a plain 2D scene: no `space: "3d"`, no `camera` (the validator's
`three_scene_2d_only`). The module is an asset of `type: "three_scene"`, placed by a layer that
plays it through a `scene_ref`:

```json
{ "version": "1.0",
  "composition": { "width": 1280, "height": 720, "fps": 30, "duration": 4 },
  "assets": { "torus": { "type": "three_scene",
      "uri": "data:text/javascript;base64,<the module, base64>",
      "width": 1280, "height": 720, "fps": 30, "duration": 4 } },
  "layers": [ { "id": "torus", "content": { "kind": "scene_ref", "assetId": "torus" } } ] }
```

- **Host the module inline.** Put it in `uri` as `data:text/javascript;base64,` followed by the
  module's base64. Export and the editor both take it as it is. The upload tools do not take a
  `.mjs` file.
- **At most 256 KiB** of module source.
- **Match the asset to the composition**: the same `width`, `height`, `fps` and `duration`.
- Text, captions and 2D layers go beside the `scene_ref` layer, over or under it, as in any 2D scene.

## The module

```js
export async function createScene({ THREE, renderer, width, height, fps, duration, params, random }) {
  // build the scene once
  return {
    render({ t, dt, params }) {
      // pose everything for time t (seconds), then draw
      renderer.render(scene, camera);
    },
  };
}
```

- **`THREE` is given to you.** Never `import * as THREE from "three"`. The only imports allowed
  are `three` and the allowlisted `three/addons/...` modules.
- **`render` draws the frame itself**: it calls `renderer.render(scene, camera)`.
- **Give the scene an opaque background** (`scene.background = new THREE.Color(...)`), or the
  frames come out black.
- **Motion depends on `t` only.** Frames render out of order and more than once, so a frame must be
  the same every time: pose from `t`, never by adding up `dt`. Use the given `random`, never
  `Math.random` or `Date`.
- Shadows (`renderer.shadowMap.enabled`), fog and `MeshStandardMaterial` all render.

## Starter: a spinning lit torus

Start from this module and change it. It renders as an orange torus turning on a blue background.

```js
export async function createScene({ THREE, renderer, width, height }) {
  const scene = new THREE.Scene();
  scene.background = new THREE.Color(0x1e3a8a);
  const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 100);
  camera.position.set(0, 0, 4);
  scene.add(new THREE.AmbientLight(0xffffff, 0.5));
  const light = new THREE.DirectionalLight(0xffffff, 2);
  light.position.set(3, 3, 5);
  scene.add(light);
  const torus = new THREE.Mesh(
    new THREE.TorusGeometry(0.8, 0.3, 32, 96),
    new THREE.MeshStandardMaterial({ color: 0xff7a1a, roughness: 0.4, metalness: 0.1 }),
  );
  scene.add(torus);
  return {
    render({ t }) {
      torus.rotation.x = t;
      torus.rotation.y = 2 * t;
      renderer.render(scene, camera);
    },
  };
}
```

## Render and look

- **Keep it short.** A render takes about 0.2 to 0.3 s per frame at 720p and stops at 300 s,
  so keep a three.js scene near 1280×720 and at most 4 s. Longer is several scenes joined.
- **`picsart_scene_validate`** checks the document; it does not run the module, so a module error
  shows up only when it renders.
- **`picsart_scene_editor`** cannot draw a module in the browser: it bakes a 2D copy
  and opens that (a job: read `lowering.job` with `picsart_job_status`). Fix the source scene
  (`source.sceneUrl`), never the baked copy, and open it again.
  It bakes only a module in the scene itself. A module inside a hosted shot that the scene
  references opens unbaked: the editor leaves that one layer out (`three_module_needs_bake`)
  and plays the rest. So put the module in the scene you open, not in a hosted shot.
- **`picsart_scene_export`** renders the video from the source scene.
- **`picsart_scene_contact_sheet`** renders real frames of the module, like export.

## What the other tools see

The layout tools see a three.js layer **as its box only**: its size, place and timing. They
never see what the module draws inside that box. The tools are `picsart_scene_query_layout`,
`picsart_scene_lint_layout`, `picsart_scene_check_motion` and
`picsart_scene_evaluate_expressions`. Each answer says so in `notes`.
- To check what is drawn, look at a contact sheet.
- To place, size, fade or time the layer, use these tools as usual.

`picsart_scene_patch`, `picsart_scene_apply_preset` and `picsart_scene_apply_template` edit the
scene and keep the module as written.
- An edit that would drop or copy the module is refused.
- Preset `mode: "expand"` is refused on such a scene.

A three.js module can also sit inside a hosted scene that this scene references.
- `picsart_scene_lint_layout` and `picsart_scene_check_motion` read such a module as its box, as
  above.
- `picsart_scene_query_layout` and `picsart_scene_evaluate_expressions` refuse it in plain words.
  Put the three.js layer in the scene itself, or use the contact sheet.
