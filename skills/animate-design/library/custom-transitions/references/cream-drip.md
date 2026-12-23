# Cream drip

## Contents

- [Placement](#placement)
- [Asset](#asset)

## Placement

Use this when a downward pour or brush stroke motivates a change of shot. End the move before the liquid lands.

Use `design_cream_drip` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "cream_drip", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition.

Change the two rim fills together to match the subject. Keep the same curve on both bands and the mask.
Check the tips on entry and the slowest valley on exit.

## Asset

```json
{
  "cream_drip": {
    "type": "transition",
    "transition": {
      "meta": {"id":"cream_drip","displayName":"Cream drip","description":"Rounded drops sweep down the frame with a caramel rim."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "layers": [
          {
            "id": "source",
            "content": {"kind":"slot","role":"source"},
            "duration": {"$eval":"duration"},
            "start": 0,
            "mask": {
              "invert": true,
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.6 * width"},{"$eval":"-1.65 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"0.12 * height"}]},{"point":[{"$eval":"-0.53 * width"},{"$eval":"0.07 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.424 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.318 * width"},{"$eval":"0.16 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.212 * width"},{"$eval":"-0.17 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.106 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.09 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.106 * width"},{"$eval":"0.185 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.212 * width"},{"$eval":"-0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.318 * width"},{"$eval":"0.095 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.424 * width"},{"$eval":"-0.165 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.53 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.14 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"-1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"-0.226 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"1.294 * height"}]}]}}
              }
            }
          },
          {
            "id": "edge-1",
            "content": {
              "kind": "shape",
              "items": [
                {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.6 * width"},{"$eval":"-1.65 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"0.12 * height"}]},{"point":[{"$eval":"-0.53 * width"},{"$eval":"0.07 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.424 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.318 * width"},{"$eval":"0.16 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.212 * width"},{"$eval":"-0.17 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.106 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.09 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.106 * width"},{"$eval":"0.185 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.212 * width"},{"$eval":"-0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.318 * width"},{"$eval":"0.095 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.424 * width"},{"$eval":"-0.165 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.53 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.14 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"-1.65 * height"}]}]},
                {"type":"fill","color":"#E98F4C"}
              ]
            },
            "duration": {"$eval":"duration"},
            "start": 0,
            "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"-0.226 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"1.294 * height"}]}]}},
            "mask": {
              "invert": true,
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.6 * width"},{"$eval":"-1.65 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"0.12 * height"}]},{"point":[{"$eval":"-0.53 * width"},{"$eval":"0.07 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.424 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.318 * width"},{"$eval":"0.16 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.212 * width"},{"$eval":"-0.17 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.106 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.09 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.106 * width"},{"$eval":"0.185 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.212 * width"},{"$eval":"-0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.318 * width"},{"$eval":"0.095 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.424 * width"},{"$eval":"-0.165 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.53 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.14 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"-1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"-0.259 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"1.261 * height"}]}]}}
              }
            },
            "blendMode": "add"
          },
          {
            "id": "edge-2",
            "content": {
              "kind": "shape",
              "items": [
                {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.6 * width"},{"$eval":"-1.65 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"0.12 * height"}]},{"point":[{"$eval":"-0.53 * width"},{"$eval":"0.07 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.424 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.318 * width"},{"$eval":"0.16 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.212 * width"},{"$eval":"-0.17 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.106 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.09 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.106 * width"},{"$eval":"0.185 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.212 * width"},{"$eval":"-0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.318 * width"},{"$eval":"0.095 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.424 * width"},{"$eval":"-0.165 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.53 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.14 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"-1.65 * height"}]}]},
                {"type":"fill","color":"#FFEDC5"}
              ]
            },
            "duration": {"$eval":"duration"},
            "start": 0,
            "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"-0.259 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"1.261 * height"}]}]}},
            "mask": {
              "invert": true,
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.6 * width"},{"$eval":"-1.65 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"0.12 * height"}]},{"point":[{"$eval":"-0.53 * width"},{"$eval":"0.07 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.424 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.318 * width"},{"$eval":"0.16 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.212 * width"},{"$eval":"-0.17 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.106 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.09 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.106 * width"},{"$eval":"0.185 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.212 * width"},{"$eval":"-0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.318 * width"},{"$eval":"0.095 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.424 * width"},{"$eval":"-0.165 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.53 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.14 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"-1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"-0.29 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"1.23 * height"}]}]}}
              }
            },
            "blendMode": "add"
          },
          {
            "id": "destination",
            "content": {"kind":"slot","role":"destination"},
            "duration": {"$eval":"duration"},
            "start": 0,
            "mask": {
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.6 * width"},{"$eval":"-1.65 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"0.12 * height"}]},{"point":[{"$eval":"-0.53 * width"},{"$eval":"0.07 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.424 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.318 * width"},{"$eval":"0.16 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.212 * width"},{"$eval":"-0.17 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.106 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.09 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.106 * width"},{"$eval":"0.185 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.212 * width"},{"$eval":"-0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.318 * width"},{"$eval":"0.095 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.424 * width"},{"$eval":"-0.165 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.53 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.076 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.076 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.14 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"-1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"-0.29 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"1.23 * height"}]}]}}
              }
            },
            "blendMode": "add"
          }
        ]
      }
    }
  }
}
```
