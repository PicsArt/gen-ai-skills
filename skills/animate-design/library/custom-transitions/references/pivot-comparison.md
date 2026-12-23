# Pivot comparison

A fine seam stops at the centre, pivots a half turn, then clears to the left. Both shots stay upright. Match the subjects at the centre and allow 2.5 seconds.

Use `pivot_comparison` when the catalogue and target player support it. Otherwise merge this entry into the
scene's `assets` and put `{"between": 0, "id": "local_pivot_comparison", "duration": 2.5}`
in the track's `transitions` for the first cut. Keep the other assets. On a name collision, rename
the entry, its `meta.id` and the firing together.

Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.
For two 2.5 s transitions, allow at least 2.5 s for the middle clip. Leave extra time for action or shorten the transitions together.

This preset holds the boundary frames. For continuous video, animate masks over overlapping media layers instead. Check that the rule and matte share a pivot. Set `edge` and `thickness` to suit the contrast.

```json
{
  "local_pivot_comparison": {
    "type": "transition",
    "transition": {
      "meta": {"id":"local_pivot_comparison","displayName":"Pivot comparison","description":"A fine seam stops at the centre, pivots a half turn, then clears to the left. Both shots stay upright. Match the subjects at the centre and allow 2.5 seconds."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "parameters": {"edge":{"type":"color","default":"#fffefaff","description":"Colour of the dividing line."},"thickness":{"type":"number","default":0.021,"min":0.003,"max":0.05,"description":"Width of the line as a fraction of the shorter side."}},
        "layers": [
          {"id":"source","start":0,"duration":{"$eval":"duration"},"timeMode":"layer","content":{"kind":"slot","role":"source"},"animations":{"opacity":{"keyframes":[{"time":{"$eval":"0.87 * duration"},"value":1},{"time":{"$eval":"0.963 * duration"},"value":0}]}}},
          {
            "id": "destination",
            "start": 0,
            "duration": {"$eval":"duration"},
            "timeMode": "layer",
            "content": {"kind":"slot","role":"destination"},
            "mask": {
              "clip": {
                "id": "pivot_half",
                "transform": {"position":[{"$eval":"width / 2"},{"$eval":"height / 2"}]},
                "content": {
                  "kind": "shape",
                  "items": [{"type":"rect","size":[{"$eval":"sqrt(width * width + height * height) * 2"},{"$eval":"sqrt(width * width + height * height) * 2"}],"position":[{"$eval":"-1 * sqrt(width * width + height * height)"},0]},{"type":"fill","color":"#ffffffff"}]
                },
                "animations": {
                  "position": {
                    "keyframes": [
                      {"time":0,"value":[{"$eval":"-0.04 * width"},{"$eval":"0.5 * height"}],"easing":"ease_out"},
                      {"time":{"$eval":"0.235 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}]},
                      {"time":{"$eval":"0.745 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},
                      {"time":{"$eval":"0.955 * duration"},"value":[{"$eval":"-0.04 * width"},{"$eval":"0.5 * height"}]}
                    ]
                  },
                  "rotation": {"keyframes":[{"time":{"$eval":"0.29 * duration"},"value":0,"easing":"ease_in_out"},{"time":{"$eval":"0.69 * duration"},"value":180}]}
                }
              }
            }
          },
          {
            "id": "divider",
            "start": 0,
            "duration": {"$eval":"duration"},
            "timeMode": "layer",
            "transform": {"position":[{"$eval":"width / 2"},{"$eval":"height / 2"}]},
            "content": {"kind":"shape","items":[{"type":"rect","size":[{"$eval":"thickness * min(width, height)"},{"$eval":"sqrt(width * width + height * height) * 1.15"}],"position":[0,0]},{"type":"fill","color":{"$eval":"edge"}}]},
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"-0.04 * width"},{"$eval":"0.5 * height"}],"easing":"ease_out"},
                  {"time":{"$eval":"0.235 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}]},
                  {"time":{"$eval":"0.745 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.955 * duration"},"value":[{"$eval":"-0.04 * width"},{"$eval":"0.5 * height"}]}
                ]
              },
              "rotation": {"keyframes":[{"time":{"$eval":"0.29 * duration"},"value":0,"easing":"ease_in_out"},{"time":{"$eval":"0.69 * duration"},"value":180}]}
            }
          }
        ]
      }
    }
  }
}
```
