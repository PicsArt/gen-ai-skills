# Relay halves

## Placement

Two staggered shutters reveal one continuous frame from opposite ends.

Use `design_relay_halves` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "relay_halves", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition. Put overrides in the cut's `params` object.

Set `lag` between 0.04 and 0.30 as a fraction of the transition duration. The default is 0.15. Keep a two-pixel overlap at the centre to prevent a gap. Check the two halves join on the same frame.

## Asset

```json
{
  "relay_halves": {
    "type": "transition",
    "transition": {
      "meta": {"id":"relay_halves","displayName":"Relay halves","description":"The left half of the incoming view descends, then the right half rises to meet it."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "layers": [
          {
            "id": "source",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"slot","role":"source"},
            "mask": {
              "invert": true,
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {
                      "type": "group",
                      "contents": [{"type":"rect","size":[{"$eval":"width / 2 + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],
                      "position": {"keyframes":[{"time":0,"value":[{"$eval":"0.25 * width"},{"$eval":"-0.52 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"(0.96 - lag) * duration"},"value":[{"$eval":"0.25 * width"},{"$eval":"0.5 * height"}]}]}
                    },
                    {
                      "type": "group",
                      "contents": [{"type":"rect","size":[{"$eval":"width / 2 + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],
                      "position": {"keyframes":[{"time":{"$eval":"lag * duration"},"value":[{"$eval":"0.75 * width"},{"$eval":"1.52 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.96 * duration"},"value":[{"$eval":"0.75 * width"},{"$eval":"0.5 * height"}]}]}
                    }
                  ]
                },
                "transform": {"position":[0,0]}
              }
            }
          },
          {
            "id": "destination",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"slot","role":"destination"},
            "mask": {
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {
                      "type": "group",
                      "contents": [{"type":"rect","size":[{"$eval":"width / 2 + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],
                      "position": {"keyframes":[{"time":0,"value":[{"$eval":"0.25 * width"},{"$eval":"-0.52 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"(0.96 - lag) * duration"},"value":[{"$eval":"0.25 * width"},{"$eval":"0.5 * height"}]}]}
                    },
                    {
                      "type": "group",
                      "contents": [{"type":"rect","size":[{"$eval":"width / 2 + 2"},{"$eval":"height + 2"}],"position":[0,0]},{"type":"fill","color":"#FFFFFF"}],
                      "position": {"keyframes":[{"time":{"$eval":"lag * duration"},"value":[{"$eval":"0.75 * width"},{"$eval":"1.52 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.96 * duration"},"value":[{"$eval":"0.75 * width"},{"$eval":"0.5 * height"}]}]}
                    }
                  ]
                },
                "transform": {"position":[0,0]}
              }
            },
            "blendMode": "add"
          }
        ],
        "parameters": {"lag":{"type":"number","default":0.15,"min":0.04,"max":0.3,"description":"Delay between the two halves as a fraction of the transition duration."}}
      }
    }
  }
}
```
