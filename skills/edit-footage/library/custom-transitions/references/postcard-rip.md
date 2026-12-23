# Postcard rip

## Contents

- [Placement](#placement)
- [Asset](#asset)

## Placement

Use this between album pages when the bottom of a picture should lift like torn paper.

Use `design_postcard_rip` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "postcard_rip", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition.

Keep the same jagged path on the paper and the incoming mask. A small vertical offset exposes the fibres.
Check that the fringe begins below the frame and clears the highest corner before the next title.

## Asset

```json
{
  "postcard_rip": {
    "type": "transition",
    "transition": {
      "meta": {"id":"postcard_rip","displayName":"Postcard rip","description":"A slanted torn edge pulls up, exposing the next picture behind a strip of ivory paper."},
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
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.64 * width"},{"$eval":"1.65 * height"}]},{"point":[{"$eval":"-0.64 * width"},{"$eval":"-0.135 * height"}]},{"point":[{"$eval":"-0.48 * width"},{"$eval":"-0.11 * height"}]},{"point":[{"$eval":"-0.438 * width"},{"$eval":"-0.077 * height"}]},{"point":[{"$eval":"-0.407 * width"},{"$eval":"-0.081 * height"}]},{"point":[{"$eval":"-0.38 * width"},{"$eval":"-0.063 * height"}]},{"point":[{"$eval":"-0.34 * width"},{"$eval":"-0.071 * height"}]},{"point":[{"$eval":"-0.288 * width"},{"$eval":"-0.05 * height"}]},{"point":[{"$eval":"-0.256 * width"},{"$eval":"-0.055 * height"}]},{"point":[{"$eval":"-0.182 * width"},{"$eval":"-0.018 * height"}]},{"point":[{"$eval":"-0.13 * width"},{"$eval":"-0.031 * height"}]},{"point":[{"$eval":"-0.093 * width"},{"$eval":"-0.012 * height"}]},{"point":[{"$eval":"-0.074 * width"},{"$eval":"-0.016 * height"}]},{"point":[{"$eval":"-0.043 * width"},{"$eval":"-0.004 * height"}]},{"point":[{"$eval":"-0.009 * width"},{"$eval":"-0.014 * height"}]},{"point":[{"$eval":"0.032 * width"},{"$eval":"0.014 * height"}]},{"point":[{"$eval":"0.074 * width"},{"$eval":"0.004 * height"}]},{"point":[{"$eval":"0.104 * width"},{"$eval":"0.028 * height"}]},{"point":[{"$eval":"0.16 * width"},{"$eval":"0.021 * height"}]},{"point":[{"$eval":"0.207 * width"},{"$eval":"0.055 * height"}]},{"point":[{"$eval":"0.247 * width"},{"$eval":"0.043 * height"}]},{"point":[{"$eval":"0.298 * width"},{"$eval":"0.058 * height"}]},{"point":[{"$eval":"0.309 * width"},{"$eval":"0.052 * height"}]},{"point":[{"$eval":"0.366 * width"},{"$eval":"0.077 * height"}]},{"point":[{"$eval":"0.407 * width"},{"$eval":"0.07 * height"}]},{"point":[{"$eval":"0.45 * width"},{"$eval":"0.092 * height"}]},{"point":[{"$eval":"0.493 * width"},{"$eval":"0.08 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"0.111 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"1.156 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"-0.184 * height"}]}]}}
              }
            }
          },
          {
            "id": "edge-1",
            "content": {
              "kind": "shape",
              "items": [
                {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.64 * width"},{"$eval":"1.65 * height"}]},{"point":[{"$eval":"-0.64 * width"},{"$eval":"-0.135 * height"}]},{"point":[{"$eval":"-0.48 * width"},{"$eval":"-0.11 * height"}]},{"point":[{"$eval":"-0.438 * width"},{"$eval":"-0.077 * height"}]},{"point":[{"$eval":"-0.407 * width"},{"$eval":"-0.081 * height"}]},{"point":[{"$eval":"-0.38 * width"},{"$eval":"-0.063 * height"}]},{"point":[{"$eval":"-0.34 * width"},{"$eval":"-0.071 * height"}]},{"point":[{"$eval":"-0.288 * width"},{"$eval":"-0.05 * height"}]},{"point":[{"$eval":"-0.256 * width"},{"$eval":"-0.055 * height"}]},{"point":[{"$eval":"-0.182 * width"},{"$eval":"-0.018 * height"}]},{"point":[{"$eval":"-0.13 * width"},{"$eval":"-0.031 * height"}]},{"point":[{"$eval":"-0.093 * width"},{"$eval":"-0.012 * height"}]},{"point":[{"$eval":"-0.074 * width"},{"$eval":"-0.016 * height"}]},{"point":[{"$eval":"-0.043 * width"},{"$eval":"-0.004 * height"}]},{"point":[{"$eval":"-0.009 * width"},{"$eval":"-0.014 * height"}]},{"point":[{"$eval":"0.032 * width"},{"$eval":"0.014 * height"}]},{"point":[{"$eval":"0.074 * width"},{"$eval":"0.004 * height"}]},{"point":[{"$eval":"0.104 * width"},{"$eval":"0.028 * height"}]},{"point":[{"$eval":"0.16 * width"},{"$eval":"0.021 * height"}]},{"point":[{"$eval":"0.207 * width"},{"$eval":"0.055 * height"}]},{"point":[{"$eval":"0.247 * width"},{"$eval":"0.043 * height"}]},{"point":[{"$eval":"0.298 * width"},{"$eval":"0.058 * height"}]},{"point":[{"$eval":"0.309 * width"},{"$eval":"0.052 * height"}]},{"point":[{"$eval":"0.366 * width"},{"$eval":"0.077 * height"}]},{"point":[{"$eval":"0.407 * width"},{"$eval":"0.07 * height"}]},{"point":[{"$eval":"0.45 * width"},{"$eval":"0.092 * height"}]},{"point":[{"$eval":"0.493 * width"},{"$eval":"0.08 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"0.111 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"1.65 * height"}]}]},
                {"type":"fill","color":"#FFF4D9"}
              ]
            },
            "duration": {"$eval":"duration"},
            "start": 0,
            "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"1.156 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"-0.184 * height"}]}]}},
            "mask": {
              "invert": true,
              "clip": {
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.64 * width"},{"$eval":"1.65 * height"}]},{"point":[{"$eval":"-0.64 * width"},{"$eval":"-0.135 * height"}]},{"point":[{"$eval":"-0.48 * width"},{"$eval":"-0.11 * height"}]},{"point":[{"$eval":"-0.438 * width"},{"$eval":"-0.077 * height"}]},{"point":[{"$eval":"-0.407 * width"},{"$eval":"-0.081 * height"}]},{"point":[{"$eval":"-0.38 * width"},{"$eval":"-0.063 * height"}]},{"point":[{"$eval":"-0.34 * width"},{"$eval":"-0.071 * height"}]},{"point":[{"$eval":"-0.288 * width"},{"$eval":"-0.05 * height"}]},{"point":[{"$eval":"-0.256 * width"},{"$eval":"-0.055 * height"}]},{"point":[{"$eval":"-0.182 * width"},{"$eval":"-0.018 * height"}]},{"point":[{"$eval":"-0.13 * width"},{"$eval":"-0.031 * height"}]},{"point":[{"$eval":"-0.093 * width"},{"$eval":"-0.012 * height"}]},{"point":[{"$eval":"-0.074 * width"},{"$eval":"-0.016 * height"}]},{"point":[{"$eval":"-0.043 * width"},{"$eval":"-0.004 * height"}]},{"point":[{"$eval":"-0.009 * width"},{"$eval":"-0.014 * height"}]},{"point":[{"$eval":"0.032 * width"},{"$eval":"0.014 * height"}]},{"point":[{"$eval":"0.074 * width"},{"$eval":"0.004 * height"}]},{"point":[{"$eval":"0.104 * width"},{"$eval":"0.028 * height"}]},{"point":[{"$eval":"0.16 * width"},{"$eval":"0.021 * height"}]},{"point":[{"$eval":"0.207 * width"},{"$eval":"0.055 * height"}]},{"point":[{"$eval":"0.247 * width"},{"$eval":"0.043 * height"}]},{"point":[{"$eval":"0.298 * width"},{"$eval":"0.058 * height"}]},{"point":[{"$eval":"0.309 * width"},{"$eval":"0.052 * height"}]},{"point":[{"$eval":"0.366 * width"},{"$eval":"0.077 * height"}]},{"point":[{"$eval":"0.407 * width"},{"$eval":"0.07 * height"}]},{"point":[{"$eval":"0.45 * width"},{"$eval":"0.092 * height"}]},{"point":[{"$eval":"0.493 * width"},{"$eval":"0.08 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"0.111 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"1.18 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"-0.16 * height"}]}]}}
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
                    {"type":"path","closed":true,"vertices":[{"point":[{"$eval":"-0.64 * width"},{"$eval":"1.65 * height"}]},{"point":[{"$eval":"-0.64 * width"},{"$eval":"-0.135 * height"}]},{"point":[{"$eval":"-0.48 * width"},{"$eval":"-0.11 * height"}]},{"point":[{"$eval":"-0.438 * width"},{"$eval":"-0.077 * height"}]},{"point":[{"$eval":"-0.407 * width"},{"$eval":"-0.081 * height"}]},{"point":[{"$eval":"-0.38 * width"},{"$eval":"-0.063 * height"}]},{"point":[{"$eval":"-0.34 * width"},{"$eval":"-0.071 * height"}]},{"point":[{"$eval":"-0.288 * width"},{"$eval":"-0.05 * height"}]},{"point":[{"$eval":"-0.256 * width"},{"$eval":"-0.055 * height"}]},{"point":[{"$eval":"-0.182 * width"},{"$eval":"-0.018 * height"}]},{"point":[{"$eval":"-0.13 * width"},{"$eval":"-0.031 * height"}]},{"point":[{"$eval":"-0.093 * width"},{"$eval":"-0.012 * height"}]},{"point":[{"$eval":"-0.074 * width"},{"$eval":"-0.016 * height"}]},{"point":[{"$eval":"-0.043 * width"},{"$eval":"-0.004 * height"}]},{"point":[{"$eval":"-0.009 * width"},{"$eval":"-0.014 * height"}]},{"point":[{"$eval":"0.032 * width"},{"$eval":"0.014 * height"}]},{"point":[{"$eval":"0.074 * width"},{"$eval":"0.004 * height"}]},{"point":[{"$eval":"0.104 * width"},{"$eval":"0.028 * height"}]},{"point":[{"$eval":"0.16 * width"},{"$eval":"0.021 * height"}]},{"point":[{"$eval":"0.207 * width"},{"$eval":"0.055 * height"}]},{"point":[{"$eval":"0.247 * width"},{"$eval":"0.043 * height"}]},{"point":[{"$eval":"0.298 * width"},{"$eval":"0.058 * height"}]},{"point":[{"$eval":"0.309 * width"},{"$eval":"0.052 * height"}]},{"point":[{"$eval":"0.366 * width"},{"$eval":"0.077 * height"}]},{"point":[{"$eval":"0.407 * width"},{"$eval":"0.07 * height"}]},{"point":[{"$eval":"0.45 * width"},{"$eval":"0.092 * height"}]},{"point":[{"$eval":"0.493 * width"},{"$eval":"0.08 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"0.111 * height"}]},{"point":[{"$eval":"0.64 * width"},{"$eval":"1.65 * height"}]}]},
                    {"type":"fill","color":"#FFFFFF"}
                  ]
                },
                "animations": {"position":{"keyframes":[{"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"1.18 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.94 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"-0.16 * height"}]}]}}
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
