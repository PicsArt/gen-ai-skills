# Accordion gate

## Placement

Reveal a centred subject through the first opening and let the surrounding shot follow.

Use `design_accordion_gate` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "accordion_gate", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition. Put overrides in the cut's `params` object.

Set `focus` between 0.22 and 0.70 as a fraction of the frame width. The default is 0.42. Check the outer shutters clear the edges before the next shot moves.

## Asset

```json
{"accordion_gate":{"type":"transition","transition":{"meta":{"id":"accordion_gate","displayName":"Accordion gate","description":"A centre opening leads, then two outer shutters fan out to reveal a continuous shot."},"scene":{"version":"1.0","composition":{"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},"layers":[
    {"id":"source","start":0,"duration":{"$eval":"duration"},"content":{"kind":"slot","role":"source"},"mask":{"invert":true,"clip":{"content":{"kind":"shape","items":[{"type":"group","contents":[{"type":"rect","size":[{"$eval":"((1 - focus) / 2) * width + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],"position":[{"$eval":"(1 - focus) * 0.25 * width"},{"$eval":"height / 2"}],"scale":{"keyframes":[{"time":{"$eval":"0.31 * duration"},"value":[0,1],"easing":"ease_in_out"},{"time":{"$eval":"0.85 * duration"},"value":[1,1]}]}},{"type":"group","contents":[{"type":"rect","size":[{"$eval":"(focus) * width + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],"position":[{"$eval":"0.5 * width"},{"$eval":"height / 2"}],"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_in_out"},{"time":{"$eval":"0.52 * duration"},"value":[1,1]}]}},{"type":"group","contents":[{"type":"rect","size":[{"$eval":"((1 - focus) / 2) * width + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],"position":[{"$eval":"(3 + focus) * 0.25 * width"},{"$eval":"height / 2"}],"scale":{"keyframes":[{"time":{"$eval":"0.4 * duration"},"value":[0,1],"easing":"ease_in_out"},{"time":{"$eval":"0.95 * duration"},"value":[1,1]}]}}]},"transform":{"position":[0,0]}}}},
    {"id":"destination","start":0,"duration":{"$eval":"duration"},"content":{"kind":"slot","role":"destination"},"mask":{"clip":{"content":{"kind":"shape","items":[{"type":"group","contents":[{"type":"rect","size":[{"$eval":"((1 - focus) / 2) * width + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],"position":[{"$eval":"(1 - focus) * 0.25 * width"},{"$eval":"height / 2"}],"scale":{"keyframes":[{"time":{"$eval":"0.31 * duration"},"value":[0,1],"easing":"ease_in_out"},{"time":{"$eval":"0.85 * duration"},"value":[1,1]}]}},{"type":"group","contents":[{"type":"rect","size":[{"$eval":"(focus) * width + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],"position":[{"$eval":"0.5 * width"},{"$eval":"height / 2"}],"scale":{"keyframes":[{"time":0,"value":[0,1],"easing":"ease_in_out"},{"time":{"$eval":"0.52 * duration"},"value":[1,1]}]}},{"type":"group","contents":[{"type":"rect","size":[{"$eval":"((1 - focus) / 2) * width + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],"position":[{"$eval":"(3 + focus) * 0.25 * width"},{"$eval":"height / 2"}],"scale":{"keyframes":[{"time":{"$eval":"0.4 * duration"},"value":[0,1],"easing":"ease_in_out"},{"time":{"$eval":"0.95 * duration"},"value":[1,1]}]}}]},"transform":{"position":[0,0]}}},"blendMode":"add"}
  ],"parameters":{"focus":{"type":"number","default":0.42,"min":0.22,"max":0.7,"description":"Width of the opening centre strip as a fraction of the frame."}}}}}}
```
