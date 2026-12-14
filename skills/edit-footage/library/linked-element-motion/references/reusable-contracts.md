# Reuse intent without copying root coordinates and timelines

The same intended relationship can apply to several parameter variants or nested instances. Keep ownership and shared-parameter construction first. Nothing carries the intent from one instance to the next: for each assembled instance, write its own `picsart_scene_lint_layout` input and bind that instance's ids, composition scopes, numbers and window by hand. Derive expected values from design, not from observations. Keep the intent itself (which relationships, over which windows) in the handoff notes, in the design's own local terms; no file the tools read holds it.

Bind actual ids and composition scopes from `picsart_scene_query_layout`; the names below are examples,
not selectors. The example is one nested instance that the design places at root 3 seconds and
stretches to two root seconds (local [0, 1) is root [3, 5)), under a uniform 0.5 host scale. Its
400 px design surface is therefore 200 root pixels wide, and 16 px of design padding is 8 root
pixels. This lint input binds that instance's window, ids and padding:

```json
{
  "t0": 3,
  "t1": 5,
  "step": 0.5,
  "relationships": [
    {
      "kind": "contains",
      "anchor": { "id": "instance__surface", "composition": "instance" },
      "members": [{ "id": "instance__label", "composition": "instance" }],
      "paddingPx": 8
    }
  ]
}
```

The surface's own width is a bound on a value, not a relationship: give `picsart_scene_check_motion` a
`value_range` on `width` for `instance__surface` over the same window, at the export frame rate, with
limits around 200. Do not take the measured width as the expected width: that would encode a resizing
bug as success. For a tolerance, give distinct lower and upper limits instead of expecting exact equality.

## Clock and geometry boundaries

- **root time = offset + scale × local time**; the identity clock is offset 0, scale 1. Scale is
  positive. Map `t0` and `t1` as timestamps and `step` as a duration: the example's local 0.25-second
  step is a root step of 0.5. Set `step` explicitly, because lint's default 0.25-second step is in
  root seconds and does not scale with a clock. `t1` stays unsampled.
- A component starting at root 3 with normal speed has offset 3 and scale 1. A deliberate 2x
  timeline stretch has scale 2, not playback speed 2. Use the actual supported host time mapping.
- One affine clock does not represent loops, reverse, nonlinear remapping, or arbitrary trimming.
  Split those cases into explicit root-time windows, one lint call each; do not infer a clock from
  first/last bounds. A cross-component handoff with different clocks also needs explicit root-time moments.
- Numbers stay in root pixels, degrees or opacity. Clock scaling does not scale geometry, tolerances
  or opacity: bind expected root values for each assembled instance (the host scale above is what
  turned 400 into 200). For rotating/scaling geometry, honor each relationship's documented evidence limits.
- A variant with a different number of list items or a different set of relationships needs its own
  input, written again from the design; do not edit an old input's numbers until it passes.

## Read the evidence, not just the verdict

For each relationship, list the explicit ids, the relation and the window. Inspect observed values
against independent expectations; a `present` relationship does not establish centering, padding or
opacity, and finding a layer by id is not proof that it is correct. Read `pass`, `fail` or
`inconclusive` per relationship against the actual assembled scene, and preserve deliberate unchecked
layers and intervals in the handoff.

For a new reusable check, run a valid parameter variant and a deliberately broken variant with
the SAME intended relationships and expected numbers (for example, move the child 8 local pixels
without changing the center constraint). Confirm the latter fails with useful issues, then restore
the scene. Also test one delayed/nested placement. Geometry analysis does not replace painted-text
alignment, occlusion or continuous-motion inspection.
