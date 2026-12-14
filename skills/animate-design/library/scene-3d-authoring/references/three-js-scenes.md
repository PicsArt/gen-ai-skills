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

- **`THREE` is given to you.** `import * as THREE from "three"` also works and is the same
  three.js. The only imports allowed are `three` and the allowlisted `three/addons/...` modules.
- **`render` draws the frame itself**: it calls `renderer.render(scene, camera)`.
- **Transparent where nothing is drawn.** Leave `scene.background` unset and the render keeps
  the transparency, so particles and glows can cross in front of text and 2D layers placed under
  the three.js layer. Set `scene.background = new THREE.Color(...)` when the scene should fill
  the frame. Over an empty composition, the see-through parts show the composition's black.
- **Motion depends on `t` only.** Frames render out of order and more than once, so a frame must be
  the same every time: pose from `t`, never by adding up `dt`. Use the given `random(...keys)`, never
  `Math.random` or `Date`: the same keys always give the same number in [0, 1), so key it by what it
  is for (`random("radius", i)`), not by call order.
- Shadows (`renderer.shadowMap.enabled`), fog and `MeshStandardMaterial` all render.

## What a module may not name

When three.js is available, `picsart_scene_validate` checks the source of up to 16 modules
it can read. A refused name gives `three_module_refused` with the line and rule. A hosted
module needs a direct HTTPS URL. A redirect fails even on the same host. The render checks
every module again before it draws a frame.

- **No network, page, timer or code-from-string globals.** fetch, XMLHttpRequest, WebSocket,
  document, window, globalThis, eval, Function, Reflect, Proxy, Symbol, setTimeout and the other
  timers, requestAnimationFrame, Worker, WebAssembly, console, Date, performance, Blob, URL, Image,
  OffscreenCanvas, AudioContext. Free names are limited to Math, Number, String, Boolean, Array, the
  typed arrays, ArrayBuffer, DataView, Map, Set, WeakMap, WeakSet, Promise, the Error classes,
  isFinite, isNaN, parseFloat and parseInt, plus `JSON.parse`/`JSON.stringify` and
  `Object.{assign, entries, freeze, fromEntries, hasOwn, is, isFrozen, isSealed, keys, seal, values}`.
- **No loaders.** Any name starting with `load` or `fetch` or ending in `Loader` is refused
  (`TextureLoader`, `loadAsync`, ...). Build geometry, materials and textures in code
  (`DataTexture` from a typed array works; a canvas does not).
- **No page elements.** `domElement`, `canvas`, `createElement`, `createCanvasElement`,
  `ownerDocument`, `parentNode`, `innerHTML`, `src`, `href`, `open` and the other DOM members are
  refused, as are `constructor`, `prototype`, `__proto__`, `arguments`, `String.fromCharCode` and
  `String.raw`. The same names are refused as object keys, as strings and as `o[name]` keys.
- **Particles and per-frame geometry.** Build positions with
  `new THREE.BufferGeometry().setFromPoints(points)`, and move them in `render` with
  `const p = geometry.getAttribute("position")`, then `p.setXYZ(i, x, y, z)` (or write `p.array`) and
  `p.needsUpdate = true`. `InstancedMesh` with `setMatrixAt` and `instanceMatrix.needsUpdate = true`
  also works, as does computing motion in a `ShaderMaterial` from a time uniform.
  `geometry.setAttribute(name, attribute)` and `geometry.attributes.name` also work, for extra
  per-particle attributes (colour, size). Only that dot form on a BufferGeometry is allowed: never `geometry["attributes"]`,
  `const { attributes } = geometry` or `geometry.attributes = ...`.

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

## Starter: particles orbiting

An orbit, a swirl or a vortex of particles is a three.js scene: the 2D `particles` field throws
particles in straight lines and cannot orbit. Each point stores its orbit, not its place, and the
vertex shader turns it from the time uniform, so the module never rewrites geometry. The
background stays transparent, so text under the three.js layer shows through the ring.

```js
export async function createScene({ THREE, renderer, width, height, random }) {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(45, width / height, 0.1, 100);
  camera.position.set(0, 1.2, 5);
  camera.lookAt(0, 0, 0);
  // Each point stores its orbit, not its place: x = radius, y = height, z = start angle.
  const orbits = [];
  for (let i = 0; i < 4000; i++) {
    orbits.push(new THREE.Vector3(1 + random("r", i) * 1.2, (random("y", i) - 0.5) * 0.4, random("a", i) * Math.PI * 2));
  }
  const material = new THREE.ShaderMaterial({
    uniforms: { uT: { value: 0 }, uSize: { value: height / 20 } },
    vertexShader: `
      uniform float uT;
      uniform float uSize;
      varying float vHue;
      void main() {
        float r = position.x;
        float a = position.z + uT * 1.6 / r;
        vec3 p = vec3(cos(a) * r, position.y + 0.15 * sin(a * 3.0 + uT), sin(a) * r);
        vHue = fract(position.z / 6.2831853);
        vec4 mv = modelViewMatrix * vec4(p, 1.0);
        gl_PointSize = uSize / -mv.z;
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: `
      varying float vHue;
      void main() {
        float d = length(gl_PointCoord - 0.5);
        if (d > 0.5) discard;
        vec3 c = mix(vec3(0.2, 0.9, 1.0), vec3(0.8, 0.4, 1.0), vHue);
        gl_FragColor = vec4(c, 1.0 - d * 2.0);
      }`,
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
  });
  scene.add(new THREE.Points(new THREE.BufferGeometry().setFromPoints(orbits), material));
  return {
    render({ t }) {
      material.uniforms.uT.value = t;
      renderer.render(scene, camera);
    },
  };
}
```

## Render and look

- **Render time is the limit, not length or size.** Each three.js scene has about 10 minutes
  to render; past that it fails with `three_module_bake_failed`. A light scene takes about 0.2 s
  per frame at 1280×720 and about 1.3 s at 1920×1080, so at 30 fps about 60 s fits at 720p
  and about 10 s at 1080p. Many objects, shadows and post-processing cost more. Before a long
  render, time a 2 s copy of the scene at the same size and fps and scale it up: a contact
  sheet first renders the whole three.js scene (below), so it takes as long as the render. If it is too slow, lower the fps or the size, or simplify the scene.
- **`picsart_scene_validate`** checks the document and module source as described above.
  It does not draw frames. Check for drawing errors with a short render.
- **`picsart_scene_editor`** cannot draw a module in the browser: it bakes a 2D copy
  and opens that (a job: read `lowering.job` with `picsart_job_status`). Fix the source scene
  (`source.sceneUrl`), never the baked copy, and open it again.
  It bakes only a module in the scene itself. A module inside a hosted shot that the scene
  references opens unbaked: the editor leaves that one layer out (`three_module_needs_bake`)
  and plays the rest. So put the module in the scene you open, not in a hosted shot.
- **`picsart_scene_export`** renders the video from the source scene.
- **`picsart_scene_contact_sheet`** on a three.js scene answers a job first: it renders every
  three.js scene in the document in full, as export does. Wait for it with `picsart_job_status`,
  then call the contact sheet again with the finished job's `result.loweredSceneUrl` as the scene,
  and send the first call's `times` or `frames` and any `resolution` again: the job does not keep them. Asking again for the same unchanged scene can reuse that render.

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
