---
name: linked-element-motion
description: Keep related scene elements aligned and moving together, including container resizing, shared fades, content reveals and sibling reflow. Use when labels detach, companions fade separately, panels fail to grow, a box must fit its text, content overflows, or an outside object must join a template at a particular time and remain attached.
metadata:
  category: authoring
  version: '1.8'
  ported-from: layout-choreography 1.8 at 58.5.0
---

# Layout relationships through motion

Served checks: `picsart_scene_lint_layout` runs declared relationships over one window, `picsart_scene_check_motion` runs frame-complete motion records, and `picsart_scene_inspect` pages large sources; the one remaining limit is that pixel records have no automated checker, so inspect full-resolution rendered frames for them.

Editable layers are not necessarily independent motion units. Before animating, state which things
belong together, which may change internally, and what must make room when new content appears.

## Construct the relationship before checking it

Choose the construction from how long the relationship must hold:

- **Always one motion unit:** put the plate, label and icon in one composition/scene reference;
  animate that owner once. Leave children in local coordinates. Use `parentId` for transform-only
  ownership when appropriate; it does not inherit opacity or lifetime. A shared fade belongs on
  the enclosing composition owner. Do not copy the same travel/press/exit tracks onto every child.
- **Always one layout rule:** declare shared width, height, padding and offsets, then derive the
  backing size and child placement from them. In a parameterized scene, use `{"$eval": …}` expressions
  such as `height / 2` for the label center as well as the backing center. Resizing an instance
  then changes one binding instead of several unrelated coordinates. `{"$eval": …}` resolves parameters;
  it is not a per-frame read of another layer's animated geometry.
- **A property follows another each frame:** use the supported Lua property-read API when the
  dependency is needed and a common owner is insufficient. Fetch `scene-animation-reference` for syntax,
  scope, coordinate and clock limits. Keep the dependency one-way; do not invent reactive fields
  or use another layer's local placement as if it were a root-space painted center.
- **Related only during a phase:** keep intentional independent motion, derive the attached phase
  from one path/progress source, and declare when it releases. Check those phases with relationships
  over their own windows and inspect the handoff. Static parenting is not an animated reparenting switch.

Relationship checks verify the construction; they do not create the relationship. For a simple rigid widget,
prefer one owner and a shared sizing formula over independent tracks plus many corrective checks.
Still verify initial layout, realistic parameter edits and the final painted result: parenting can
preserve an incorrect offset, and a shared formula can encode the wrong design.

## Assign motion and layout ownership

| Relationship | Authoring choice | Evidence |
|---|---|---|
| Panel + label + icon travel together | One inline composition or supported parent rig; common transform on the owner | Constant relative offsets during translation; inspect scale/rotation separately |
| Badge enters inside a moving card | Common card placement plus deliberate badge-local entrance | Card trajectory plus badge's local event window |
| Panel grows for another row | Animate panel geometry independently from text; move following rows/siblings explicitly | Fixed edge, attached gaps and padded containment throughout resize |
| Whole unit changes scale | Scale the semantic group intentionally | Text, stroke and corner appearance in rendered frames |
| Same object crosses a scene boundary | Keep the owner alive across the seam | Presence window and continuous video |
| Label on a plane in depth | Label is a child of the plane by `parentId`, no `z` of its own; titles over the scene are `cameraExempt: true` roots | `picsart_scene_lint_layout`: the label absent from `covered`, `order` on `depth`/`y` for the planes; rendered frame at the held camera: label on its plane, in front of it |

Record a component's common owner, members, entry/exit window and deliberate local exceptions
before animating. A local badge reveal can differ; a whole-card exit belongs to the owner. Derive
checks from this intent, not only from the final tracks: copied mistakes should not define success.

Grouping is a transform/ownership mechanism, **not an automatic content-sized layout solver**.
scene does not infer “this label belongs to that box” from spatial proximity. A validator accepting
independent layers does not mean they obey the designer's relationship. Do not invent a CSS auto-layout
field or duplicate identical keyframes on every child as the default substitute for a common owner.

Read the current `composition`, `parentId` and transform schema before building a rig. Child coordinates
must be authored in the chosen owner's space; use a query to confirm the first child before copying
the pattern. Use stable ids and query-returned composition scopes for repeated instances.
For a sized inline composition, its width/height define its own raster, not necessarily its drawn
size in the host. Use explicit bounds or `fit: "none"` when it should draw at its own size; otherwise
default fitting can enlarge the whole card. Validate and query this before adding motion.

For a join between an outside object and a template, query the assembled host at the intended
root-time event before writing the approach. The existing destination can be measured before the
source exists. Use root geometry to derive the missing object's placement in its own parent space,
then re-query both; one snapshot does not create persistent following. Fetch `scene-template-remix`
and its **content replacement and template handoffs** reference for content replacement, clock/space conversion,
post-arrival ownership and same-time versus cross-time checks.

## Plan resize and reveal as one event

1. Name the event and its time: “the details row appears and the panel makes room.” Record old and new
   content extents, padding, minimum readable area, and which edge stays fixed.
2. Choose behavior: reserve space from the start, resize before/during reveal, or deliberately clip/scroll.
   These are different designs. Never make accidental clipping masquerade as a reveal.
3. Measure final text using the actual font and wrap width; use `picsart_scene_query_layout`, not character count.
   Calculate required container extent from visible child bounds + padding in a consistent space.
   When the container only has to fit one text block (a bubble, tag or badge), skip this: a
   `captions` layer's `line` / `behind` box decoration fits the box to the shaped text. See
   `app-ui-animation`'s "A box that fits its text" (`picsart_scene_recipe` `{name: "app-ui-animation"}`).
4. Author a shared progress/timing schedule for background size, sibling reflow and reveal. With a fixed
   top edge, a height increase of Δh needs a center shift of Δh/2. With centered growth, no shift is needed.
   Animate the supported shape geometry or the background's own scale/position, not the text-bearing
   group, unless scaling the text is intended. Background scaling can distort corners/strokes—inspect it.
5. Reveal only when there is room at **every relevant intermediate time**. Matching end states is not
   enough: different easing curves can make content overtake the growing panel. Keep readable holds.
6. Recompute after text, font, padding, duration or component-size edits. Do not promise automatic reflow
   from one hard-coded demonstration.

## Declare what the tooling should check

### Translate design intent into assertions

For each intended relationship, record **targets, expected relation, phase/root times, tolerance,
assertion and uncovered visual evidence**. Choose these from the design before using the measured
result as evidence. An unasserted relationship remains unchecked even when every declared relationship
passes. A centered label needs alignment checks as well as containment; constant relative motion
can preserve an initially wrong offset.

For buttons, chips, labels and icons, read [UI alignment checks](references/ui-alignment.md).
Through MCP, fetch `picsart_scene_recipe` with `name:"linked-element-motion"` and
`reference:"references/ui-alignment.md"`. It contains a runnable example and a deliberately
misaligned negative control, plus guidance for moving, resized and nested controls. Use one
representative negative control when introducing a new relationship check; do not change the
expected values to make the broken variant succeed.

### Relationships that change over time

Hierarchy expresses ownership; a relationship over a window expresses intent during a chosen interval. A badge can
stay in one card, travel freely, then belong visually to another card without dynamic reparenting.
Write the intended phases and exceptions before keyframes. Map those semantic roles to actual query
ids/scopes after assembly. Do not derive the expected result from the tracks being tested.

One `picsart_scene_lint_layout` call covers one window, shared by every relationship in it, so a relationship that changes over time becomes one call per phase. Keep the intent (which relationships hold over which windows, and which gaps are deliberate) in the handoff notes as a record of independent design intent, not as an extra scene field; no file the tools read holds it. The following calls for `source`, `destination` and `badge` check the badge's phases: inside `source` from 0 to 2 s, inside `destination` from 3 to 5 s, and present on the arrival frame at 3 s. The 2–3 s stretch is independent travel and is deliberately unchecked. Read `pass`, `fail` or `inconclusive` per relationship and report any unexecuted relationships as unchecked.

```json
{
  "t0": 0,
  "t1": 2,
  "step": 0.1,
  "relationships": [
    { "kind": "contains", "anchor": { "id": "source" }, "members": [{ "id": "badge" }], "paddingPx": 12 }
  ]
}
```

```json
{
  "t0": 3,
  "t1": 5,
  "step": 0.1,
  "relationships": [
    { "kind": "contains", "anchor": { "id": "destination" }, "members": [{ "id": "badge" }], "paddingPx": 12 }
  ]
}
```

```json
{
  "t0": 2.9666666666666668,
  "t1": 3.05,
  "step": 0.03333333333333333,
  "relationships": [
    { "kind": "present", "members": [{ "id": "badge" }] }
  ]
}
```

The third window puts the arrival on the sample grid with one frame either side (30 fps here), so it samples 2.966667, 3 and 3.033333.

Each call has one explicit root-time window: `t0` is sampled and `t1` is not. To observe an event, place it on the sample grid with a frame either side, as the third call does, or read `picsart_scene_query_layout` at the three times. A cross-time handoff compares separately chosen moments: read `picsart_scene_query_layout` once per moment and compare the edges by hand against the design; see `motion-scene-continuity` for the intended geometry and limits. Retiming requires rebasing every window recorded in the handoff. For binding ids, numbers and windows by hand across variants or nested instances, and for affine clock mapping, read [reusing relationships](references/reusable-contracts.md). Report a comparison made from queries as your own comparison, not as a lint verdict.

Use `present` if a member must exist, not only `contains`: containment can legitimately skip a member
outside its lifetime. `co_presence` checks intended joint geometric lifetime, not visual opacity.
`translation` requires fixed sizes/rotations; `contains` can check explicitly resizing unrotated boxes.
During a free-travel phase, omitting containment is a deliberately **unchecked** phase, not proof the
path is safe. Add a `present` relationship over that window if disappearance must be caught during that travel.

Read each relationship's verdict and its `issues`; the report's `window`, `step` and `samples` say
what was actually sampled. Missing or ambiguous measurements report `inconclusive`, never a clipped
`pass` (a `present` member that is absent, off canvas or not found fails instead); a measured
violation still reports `fail`. `maxErrorPx:0` does not mean a `present` relationship passed.
Missing/ambiguous geometry is not evidence of correctness.

Keep all intended relationships and their windows in the handoff, split by meaningful beats, and name
what is unchecked: a free-travel phase, a layer no relationship names, an interval between samples.
Decorative layers need not all acquire relationships. Missing or ambiguous measurements, omitted
issues and unchecked intervals belong in the handoff. There is no whole-scene percentage of what was
checked, and no proof between sampled times. A successful tool call is not proof that its checks
passed: read each available result and distinguish `pass`, `fail` and `inconclusive` evidence. Do not
invent a report; report the verdicts `picsart_scene_lint_layout` returned.

### Reading a `picsart_scene_query_layout` report

One moment, one report. What its fields do and do not say:

- **Opacity.** `opacity` is the layer's evaluated opacity; `effectiveOpacity` multiplies it
  through enclosing compositions, not transform-only `parentId` links. Neither is painted alpha.
  An absent value means the build could not evaluate it, not that the layer is opaque.
- **Ids.** Every id is a `picsart_scene_patch` layer address, except layers inside a referenced
  scene (edit them through `scope`) and `internal: true` implementation layers. Named track and
  mask clips keep their own id; other nested children are `host__child`.
- **Activity.** An inactive layer has `active: false` and no box, but held content can keep its
  geometry while inactive. Audio `volume` is in percent.
- **Bounds** are conservative layer geometry, not painted pixels: transparent shape branches
  still count. Degenerate boxes come with a note.
- **Perspective.** A layer drawn through its composition's perspective camera reports `quad`
  (its four projected corners, top-left first in its own corner order), `box`/`aabb` as their
  envelope, the projected center and `depth`, and no `rotationDeg`; `onCanvas` reads the envelope.
  A layer reaching the camera's eye has no geometry and is noted. A composition in depth paints
  far to near, so `zIndex` follows depth there.
- The query may fetch referenced scenes, fonts and caption transcripts through guarded
  public-URL reads; it saves no report file. It certifies no effects, assets or codecs: look at
  rendered frames before export.

### One-off checks and collision scanning

A follower's offset or a distance between layers: compute it (the `computing-values` recipe), then write it live.

After `picsart_scene_validate`, get actual ids/scopes with `picsart_scene_query_layout`. Then call `picsart_scene_lint_layout`
with the scene, a narrow `t0`/`t1` window, a useful `step`, and explicit relationships, for example:

```json
{
  "t0": 0.8,
  "t1": 1.8,
  "step": 0.03333333333333333,
  "relationships": [
    { "kind": "present", "members": [{ "id": "card" }] },
    { "kind": "co_presence", "anchor": { "id": "card" }, "members": [{ "id": "label" }] },
    { "kind": "translation", "anchor": { "id": "card" }, "members": [{ "id": "label" }], "tolerancePx": 1 },
    { "kind": "contains", "anchor": { "id": "panel-bg" }, "members": [{ "id": "new-row" }], "paddingPx": 16 }
  ]
}
```

These are alternatives for appropriate targets/windows, not a requirement that a growing panel also
passes the translation check. `translation` only measures constant relative center offsets with
unchanged sizes/rotations; resizing or rotating rigs are **inconclusive**, not broken by definition.
`contains` uses unclipped unrotated boxes so a clip cannot hide overflow. `present` requires geometric
presence at each sample; `co_presence` compares member/anchor geometric presence, catching different
lifetimes or departures. Use the latter only in a window where simultaneous presence is intended;
exclude deliberate local entrances. At least one jointly present sample is required per member.
Neither check measures opacity: a fully faded layer may still have geometry and `visible:true`.
For a shared fade, put opacity on the common composition owner and inspect child-local exceptions.
Transform-only `parentId` links do not propagate opacity. Add `composition` for ambiguous ids.
Missing geometry is inconclusive; a never-measured member cannot succeed.

### Matching fades, separately from presence

When companions should have the **same evaluated layer opacity** during a shared event, add this
relationship to the lint call whose window is that event:

```json
{ "kind": "opacity_match", "anchor": { "id": "card__background" }, "members": [{ "id": "card__label" }], "toleranceOpacity": 0.01 }
```

It compares `effectiveOpacity`: evaluated layer opacity multiplied through enclosing compositions,
not transform-only parents. Query reports also expose local `opacity`, so a mismatch can be traced
to an owner or a child-local fade. Use equal-opacity companions; a deliberately translucent label
or independent reveal should not be constrained to match its opaque background. Scope the check to
the shared event rather than suppressing an intentional earlier difference with a large tolerance.

Read `maxErrorOpacity` and the timestamped `issues`, not `maxErrorPx`. Tolerance is an absolute opacity
difference (default 0.01), not pixels or a timing tolerance. Missing evaluated opacity—older query
builds or an unavailable layer state—makes the check inconclusive, never implicitly opaque or zero.
Two zeros match: this check alone does not require visible content or prove a desired fade happened.
Pair it with the declared geometric lifetime checks and inspect the fade window in a preview.
Masks, source alpha, effects, occlusion and missing decoded media can still change painted visibility.

### Fixed edges and attached content during resize

Containment alone can succeed while a panel's fixed edge drifts or an internal gap grows incorrectly.
Do not use `translation` on a growing panel: it requires unchanged sizes. Instead declare expected
edges/gaps from the design, not from the first measured frame. This complete lint input assumes a
panel whose top must stay at root y=40 and a footer whose top follows 12 px below its bottom:

```json
{
  "t0": 0,
  "t1": 2.1,
  "step": 0.1,
  "relationships": [
    { "kind": "fixed_edge", "members": [{ "id": "panel" }], "edge": "top", "valuePx": 40, "tolerancePx": 1 },
    { "kind": "edge_attachment", "anchor": { "id": "panel" }, "members": [{ "id": "footer" }], "edge": "top", "anchorEdge": "bottom", "gapPx": 12, "tolerancePx": 1 }
  ]
}
```

Both relationships share the one window. Edges are `left`, `right`, `top`,
`bottom` of **unclipped, unrotated root-space boxes**, not a local parent frame. Attachment edges
must share an axis. Its signed gap is **member edge minus anchor edge**: a row bottom 20 px above
the panel bottom uses `edge:"bottom", anchorEdge:"bottom", gapPx:-20`. An inset header top 20 px
below the panel top uses both `top` edges and `gapPx:20`. `fixed_edge.valuePx` is an explicit root
coordinate, including negative values; neither check learns a passing baseline from the scene.

Sizes may change. Each sampled member (and attachment anchor) must have measured on-canvas geometry;
known absence fails, while missing/ambiguous/unmeasured/rotated geometry is inconclusive. A held
frame with `active:false` can still have usable geometry. Any measured violation keeps the verdict
`fail` even when another observation is unavailable. Scope checks to the phase where the relationship
is intended; a later independent departure needs a separate window (its own lint call), not a relaxed tolerance.

Read the timestamped `issues` and their `measurement:{actualPx,expectedPx}` for a mismatch. For fixed
edges these are root coordinates; for attachments they are signed gaps. `maxErrorPx` is their absolute
difference and `tolerancePx` defaults to 1. Matching endpoints can hide intermediate easing errors:
sample through the growth/reveal, not only before and after it.

A vertical attachment says nothing about horizontal alignment, containment or paint. Add the other
axis or padded `contains` assertion when intended. These checks validate authored reflow; they do
not compute layout, scale text, or prove a reveal is readable. Still inspect intermediate frames.

Sampling includes `t0` and excludes `t1` (and the composition end); to inspect a seam,
place it on the sample grid and extend `t1` beyond it. Query the exact seam separately if needed.

Read `relationships` independently of collision `findings`. `allow` only acknowledges deliberate
overlap; it does not waive a relationship. A violation reports the input index, worst measured time,
pixel error and bounded issues. Missing measurements report `inconclusive`. Lint never fixes the scene.

### Reading the overlap report

Overlap candidates are visible on-canvas layers with geometry (held frames too) in the same
composition scope; nested wrappers use their painted child bounds. Each overlapping pair is
classified:

| Class | When | Where it lands |
|---|---|---|
| backdrop | the lower layer covers 85%+ of the canvas | `intentional` |
| containment | 90%+ coverage for 80% of the shared time | `intentional` |
| transient | overlapping for under 0.4 s | `info` |
| collision | sustained overlap at or above `iou` (default 0.05) | `findings` |
| graze | sustained overlap below `iou` | `info` |

- **Layers in depth** overlap on their projected quads, in each sample's paint order. A collision
  between two planes of a perspective camera stays a finding, annotated `depthStacked {near, far}`:
  judge it yourself, with `covered` as the hidden-text check.
- **`covered`** lists layers left under half visible at some sample by layers drawn after them, in
  any composition, that the document states opaque (alpha and `effectiveOpacity` 0.98+): a color, a
  JPEG or MP4 picture, a filled rectangle. A text layer under half visible for 0.4 s or more is a
  finding; anything else is info. A cover the document does not state opaque is noted unmeasured.
- **`allow`** moves the named pairs to `allowed`, keeping their class, and clears a covered layer
  whose every cover is allowed. An entry that never overlaps is reported as stale.
- **`mostlyOffCanvas`** lists root layers whose best visible share stayed below half.
- Text boxes are metric envelopes, not glyph bounds.
- Findings never fail the call. Bad options, a bad window and query errors do.

Sampling is bounded to 600 samples per call: a window that needs more, at the default 0.25 s step
or an explicit one, is refused with the smallest step that fits. It can miss a brief violation. Use windows around event/seam
times and frame-spaced samples; include before, during and settled states. Then inspect
`picsart_scene_contact_sheet` with explicit `times` and `resolution` equal to the composition dimensions and continuous scene video. Geometry alone cannot judge smoothness, painted
occlusion, typography or whether the story is understandable.

For timing syntax use scene-animation-reference (fetch with `picsart_scene_recipe`, name `scene-animation-reference`); for interactive causality
use app-ui-animation (fetch with `picsart_scene_recipe`, name `app-ui-animation`); for big compositions use
large-scene-assembly (fetch with `picsart_scene_recipe`, name `large-scene-assembly`).

**Research note:** independently authored for scene from the observed authoring failure modes and
general motion/layout principles. This is not an imported Hyperframes implementation.

## Skills inside this plugin
This plugin keeps its supporting skills inside its folder, not as separate skills. When these instructions say to load, read or follow a supporting skill, read its guide at the path listed below (GUIDE.md, never SKILL.md; the path is relative to this file's folder) and use the files beside it as that skill's own; each guide's own map works the same way. Never search the skill list for them.
- `app-ui-animation`: `../../../animate-design/library/app-ui-animation/GUIDE.md`
- `large-scene-assembly`: `../../../animate-design/library/large-scene-assembly/GUIDE.md`
- `motion-scene-continuity`: `../../../animate-design/library/motion-scene-continuity/GUIDE.md`
- `scene-animation-reference`: `../scene-animation-reference/GUIDE.md`
- `scene-template-remix`: `../../../animate-design/library/scene-template-remix/GUIDE.md`
