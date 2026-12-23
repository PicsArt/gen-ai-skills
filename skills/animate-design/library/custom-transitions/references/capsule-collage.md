# Capsule collage

A tall lower-right strip leads six offset rounded openings. Each reveals the same incoming image, then the gaps close. Use a one-second cut.

Use `capsule_collage` when the catalogue and target player support it. Otherwise merge this entry into the
scene's `assets` and put `{"between": 0, "id": "local_capsule_collage", "duration": 1}`
in the track's `transitions` for the first cut. Keep the other assets. On a name collision, rename
the entry, its `meta.id` and the firing together.

Each clip needs at least `(incoming duration + outgoing duration) / 2` seconds. Count a missing transition as zero.
For two 1 s transitions, allow at least 1 s for the middle clip. Leave extra time for action or shorten the transitions together.

This preset holds the boundary frames. For continuous video, animate masks over overlapping media layers instead. Use `rounding` near 1 for the original curved ends. A value of 0 squares the openings. Check for a clean hold in all four corners.

```json
{
  "local_capsule_collage": {
    "type": "transition",
    "transition": {
      "meta": {"id":"local_capsule_collage","displayName":"Capsule collage","description":"A tall lower-right strip leads six offset rounded openings. Each reveals the same incoming image, then the gaps close. Use a one-second cut."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "parameters": {"rounding":{"type":"number","default":1,"min":0,"max":1.4,"description":"Multiplier for the different corner radii. Zero gives square corners."}},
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
                "id": "capsules",
                "transform": {"position":[{"$eval":"width / 2"},{"$eval":"height / 2"}]},
                "content": {
                  "kind": "shape",
                  "items": [
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":0,"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.634 * duration"},"value":[{"$eval":"0.36011 * width"},{"$eval":"0.80673 * height"}]}]},
                      "position": [{"$eval":"0.32435 * width"},{"$eval":"0.31235 * height"}],
                      "roundness": {"$eval":"rounding * 0.058333 * min(width, height)"}
                    },
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":{"$eval":"0.234 * duration"},"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.701 * duration"},"value":[{"$eval":"0.64351 * width"},{"$eval":"0.33005 * height"}]}]},
                      "position": [{"$eval":"0.32435 * width"},{"$eval":"-0.20901 * height"}],
                      "roundness": {"$eval":"rounding * 0.12407 * min(width, height)"}
                    },
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":{"$eval":"0.334 * duration"},"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.901 * duration"},"value":[{"$eval":"1.0876 * width"},{"$eval":"0.45881 * height"}]}]},
                      "position": [{"$eval":"0.014777 * width"},{"$eval":"0.31025 * height"}],
                      "roundness": {"$eval":"rounding * 0.11019 * min(width, height)"}
                    },
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":{"$eval":"0.3 * duration"},"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.868 * duration"},"value":[{"$eval":"0.70578 * width"},{"$eval":"0.4935 * height"}]}]},
                      "position": [{"$eval":"0.014777 * width"},{"$eval":"0.13576 * height"}],
                      "roundness": {"$eval":"rounding * 0.52963 * min(width, height)"}
                    },
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":{"$eval":"0.167 * duration"},"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.834 * duration"},"value":[{"$eval":"0.49008 * width"},{"$eval":"0.51242 * height"}]}]},
                      "position": [{"$eval":"-0.29479 * width"},{"$eval":"0.13418 * height"}],
                      "roundness": {"$eval":"rounding * 0.025926 * min(width, height)"}
                    },
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":{"$eval":"0.3 * duration"},"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.934 * duration"},"value":[{"$eval":"0.69495 * width"},{"$eval":"0.24071 * height"}]}]},
                      "position": [{"$eval":"-0.2942 * width"},{"$eval":"-0.20826 * height"}],
                      "roundness": {"$eval":"rounding * 0.040741 * min(width, height)"}
                    },
                    {
                      "type": "rect",
                      "size": {"keyframes":[{"time":{"$eval":"0.2 * duration"},"value":[0,0],"easing":{"kind":"cubic_bezier","control":[0.333,0,0,1]}},{"time":{"$eval":"0.734 * duration"},"value":[{"$eval":"1.7717 * width"},{"$eval":"0.24438 * height"}]}]},
                      "position": [{"$eval":"-0.29479 * width"},{"$eval":"-0.38139 * height"}],
                      "roundness": {"$eval":"rounding * 0.1037 * min(width, height)"}
                    },
                    {"type":"rect","size":{"keyframes":[{"time":{"$eval":"0.78 * duration"},"value":[0,0]},{"time":{"$eval":"0.958 * duration"},"value":[{"$eval":"1.02 * width"},{"$eval":"1.02 * height"}]}]},"position":[0,0]},
                    {"type":"fill","color":"#ffffffff"}
                  ]
                }
              }
            }
          }
        ]
      }
    }
  }
}
```
