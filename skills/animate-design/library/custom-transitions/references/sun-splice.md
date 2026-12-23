# Sun splice

## Contents

- [Placement](#placement)
- [Asset](#asset)

## Placement

Use this to mark a jump in time with two diagonal streaks crossing from left to right at different speeds.
For a single soft glow use the built-in `light_leak_burst`. For low-flash work choose a clean cut.

Use `design_sun_splice` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "sun_splice", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition.

Keep the change of picture under the brightest part of the streaks. The amber clears before the next action.
If the gesture must continue through the light, place the bands over moving layers and cut at their peak.

## Asset

```json
{
  "sun_splice": {
    "type": "transition",
    "transition": {
      "meta": {"id":"sun_splice","displayName":"Sun splice","description":"Two amber streaks cross the gate, changing shots at the crest of the light."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "layers": [
          {"id":"source","start":0,"duration":{"$eval":"duration"},"content":{"kind":"slot","role":"source"},"animations":{"opacity":{"keyframes":[{"time":{"$eval":"0.45 * duration"},"value":1},{"time":{"$eval":"0.5 * duration"},"value":0}]}}},
          {"id":"destination","start":0,"duration":{"$eval":"duration"},"content":{"kind":"slot","role":"destination"},"animations":{"opacity":{"keyframes":[{"time":{"$eval":"0.45 * duration"},"value":0,"easing":"linear"},{"time":{"$eval":"0.5 * duration"},"value":1}]}}},
          {
            "id": "light-0",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {
              "kind": "shape",
              "items": [
                {"type":"rect","position":[0,0],"size":[{"$eval":"2.4 * width"},{"$eval":"2 * height"}],"roundness":0},
                {
                  "type": "gradientFill",
                  "startPoint": [{"$eval":"-1.2 * width"},{"$eval":"0 * height"}],
                  "endPoint": [{"$eval":"1.2 * width"},{"$eval":"0 * height"}],
                  "colorStops": [
                    {"offset":0.0,"color":"#000000"},
                    {"offset":0.16666666666666666,"color":"#94150B"},
                    {"offset":0.3333333333333333,"color":"#FF4312"},
                    {"offset":0.5,"color":"#FFC65B"},
                    {"offset":0.6666666666666666,"color":"#B22409"},
                    {"offset":0.8333333333333334,"color":"#3E0B0D"},
                    {"offset":1.0,"color":"#000000"}
                  ]
                }
              ]
            },
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"-1 * width"},{"$eval":"0.5 * height"}],"easing":"linear"},
                  {"time":{"$eval":"0.49 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"linear"},
                  {"time":{"$eval":"1 * duration"},"value":[{"$eval":"2 * width"},{"$eval":"0.5 * height"}]}
                ]
              },
              "opacity": {"keyframes":[{"time":0,"value":0,"easing":"linear"},{"time":{"$eval":"0.38 * duration"},"value":1,"easing":"linear"},{"time":{"$eval":"0.55 * duration"},"value":1,"easing":"linear"},{"time":{"$eval":"1 * duration"},"value":0}]}
            },
            "blendMode": "add",
            "transform": {"rotation":-9}
          },
          {
            "id": "light-1",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {
              "kind": "shape",
              "items": [
                {"type":"rect","position":[0,0],"size":[{"$eval":"1.35 * width"},{"$eval":"2 * height"}],"roundness":0},
                {
                  "type": "gradientFill",
                  "startPoint": [{"$eval":"-0.675 * width"},{"$eval":"0 * height"}],
                  "endPoint": [{"$eval":"0.675 * width"},{"$eval":"0 * height"}],
                  "colorStops": [{"offset":0.0,"color":"#000000"},{"offset":0.25,"color":"#732208"},{"offset":0.5,"color":"#FFF6B8"},{"offset":0.75,"color":"#D94904"},{"offset":1.0,"color":"#000000"}]
                }
              ]
            },
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"-1 * width"},{"$eval":"0.5 * height"}],"easing":"linear"},
                  {"time":{"$eval":"0.55 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"linear"},
                  {"time":{"$eval":"1 * duration"},"value":[{"$eval":"2 * width"},{"$eval":"0.5 * height"}]}
                ]
              },
              "opacity": {"keyframes":[{"time":0,"value":0,"easing":"linear"},{"time":{"$eval":"0.38 * duration"},"value":1,"easing":"linear"},{"time":{"$eval":"0.55 * duration"},"value":1,"easing":"linear"},{"time":{"$eval":"1 * duration"},"value":0}]}
            },
            "blendMode": "add",
            "transform": {"rotation":-3}
          },
          {
            "id": "peak",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"color","color":"#FFE8AC","size":[{"$eval":"1 * width"},{"$eval":"1 * height"}]},
            "animations": {"opacity":{"keyframes":[{"time":{"$eval":"0.28 * duration"},"value":0,"easing":"linear"},{"time":{"$eval":"0.48 * duration"},"value":0.84,"easing":"linear"},{"time":{"$eval":"0.69 * duration"},"value":0}]}},
            "blendMode": "screen"
          }
        ]
      }
    }
  }
}
```
