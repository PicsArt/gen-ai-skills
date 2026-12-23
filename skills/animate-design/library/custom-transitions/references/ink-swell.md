# Ink swell

## Contents

- [Placement](#placement)
- [Asset](#asset)

## Placement

Let an uneven painted edge follow a downward gesture.

Use `design_ink_swell` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "ink_swell", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition. Put overrides in the cut's `params` object.

Set `rim` from 0.004 to 0.055 as a fraction of the frame height. The default is 0.02. Keep the painted edge and the reveal on the same path and vary their offset. Check the deepest valley clears the picture.

## Asset

```json
{
  "ink_swell": {
    "type": "transition",
    "transition": {
      "meta": {"id":"ink_swell","displayName":"Ink swell","description":"An uneven wave rolls diagonally down with a narrow painted edge."},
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
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.67 * width"},{"$eval":"-1.42 * height"}]},{"point":[{"$eval":"-0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"-0.13 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.5 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.4 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.3 * width"},{"$eval":"0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.2 * width"},{"$eval":"0.08 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.1 * width"},{"$eval":"-0.024 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.1 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.2 * width"},{"$eval":"-0.1 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.3 * width"},{"$eval":"0.09 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.4 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.5 * width"},{"$eval":"0.15 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"-1.42 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":".46 * width"},{"$eval":"(-0.25 + rim) * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.95 * duration"},"value":[{"$eval":".55 * width"},{"$eval":"(1.24 + rim) * height"}]}]}}
              }
            }
          },
          {
            "id": "edge",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {
              "kind": "shape",
              "items": [
                {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.67 * width"},{"$eval":"-1.42 * height"}]},{"point":[{"$eval":"-0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"-0.13 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.5 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.4 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.3 * width"},{"$eval":"0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.2 * width"},{"$eval":"0.08 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.1 * width"},{"$eval":"-0.024 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.1 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.2 * width"},{"$eval":"-0.1 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.3 * width"},{"$eval":"0.09 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.4 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.5 * width"},{"$eval":"0.15 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"-1.42 * height"}]}]},
                {"type":"fill","color":"#FEFFB7"}
              ]
            },
            "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":".46 * width"},{"$eval":"(-0.25 + rim) * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.95 * duration"},"value":[{"$eval":".55 * width"},{"$eval":"(1.24 + rim) * height"}]}]}},
            "mask": {
              "invert": true,
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.67 * width"},{"$eval":"-1.42 * height"}]},{"point":[{"$eval":"-0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"-0.13 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.5 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.4 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.3 * width"},{"$eval":"0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.2 * width"},{"$eval":"0.08 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.1 * width"},{"$eval":"-0.024 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.1 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.2 * width"},{"$eval":"-0.1 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.3 * width"},{"$eval":"0.09 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.4 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.5 * width"},{"$eval":"0.15 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"-1.42 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":".46 * width"},{"$eval":"(-0.25 + 0) * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.95 * duration"},"value":[{"$eval":".55 * width"},{"$eval":"(1.24 + 0) * height"}]}]}}
              }
            },
            "blendMode": "add"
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
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.67 * width"},{"$eval":"-1.42 * height"}]},{"point":[{"$eval":"-0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"-0.6 * width"},{"$eval":"-0.13 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.5 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.4 * width"},{"$eval":"0.14 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.3 * width"},{"$eval":"0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.2 * width"},{"$eval":"0.08 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"-0.1 * width"},{"$eval":"-0.024 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.0 * width"},{"$eval":"-0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.1 * width"},{"$eval":"-0.06 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.2 * width"},{"$eval":"-0.1 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.3 * width"},{"$eval":"0.09 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.4 * width"},{"$eval":"0.05 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.5 * width"},{"$eval":"0.15 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.6 * width"},{"$eval":"0.12 * height"}],"inTangent":[{"$eval":"-0.034 * width"},{"$eval":"0 * height"}],"outTangent":[{"$eval":"0.034 * width"},{"$eval":"0 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"0.05 * height"}]},{"point":[{"$eval":"0.67 * width"},{"$eval":"-1.42 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":".46 * width"},{"$eval":"(-0.25 + 0) * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.95 * duration"},"value":[{"$eval":".55 * width"},{"$eval":"(1.24 + 0) * height"}]}]}}
              }
            },
            "blendMode": "add"
          }
        ],
        "parameters": {"rim":{"type":"number","default":0.02,"min":0.004,"max":0.055,"description":"Width of the painted rim relative to the frame."}}
      }
    }
  }
}
```
