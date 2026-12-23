# Pivot drop

## Placement

Use the horizon or an upright subject to show the turn. A short lift precedes the fall.

Use `design_pivot_drop` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. If the key is taken, give the entry, its `meta.id` and
the transition the same fresh id. Add `{"between": 0, "id": "pivot_drop", "duration": 0.8}` to the
track's `transitions` for its first cut. Adjust the index and time to fit the two adjacent clips.
Their boundary frames hold during the transition. Put overrides in the cut's `params` object.

Set `tilt` in degrees from −65 to 65. Negative values tip left. The default is 48. Keep the mount slightly larger than the shot. Check the last departing corner on wide formats.

## Asset

```json
{
  "pivot_drop": {
    "type": "transition",
    "transition": {
      "meta": {"id":"pivot_drop","displayName":"Pivot drop","description":"The outgoing shot lifts slightly, turns on a paper mount and falls off the lower edge."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "layers": [
          {"id":"destination","start":0,"duration":{"$eval":"duration"},"content":{"kind":"slot","role":"destination"},"animations":{"opacity":{"keyframes":[{"time":0,"value":0},{"time":{"$eval":"0.11 * duration"},"value":1}]}}},
          {
            "id": "mount",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"color","color":"#FFF7D9","size":[{"$eval":"width + min(width,height) * 0.042"},{"$eval":"height + min(width,height) * 0.042"}]},
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.21 * duration"},"value":[{"$eval":"0.48 * width"},{"$eval":"0.46 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.4 * duration"},"value":[{"$eval":"0.53 * width"},{"$eval":"0.58 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.93 * duration"},"value":[{"$eval":"0.73 * width"},{"$eval":"height + max(width, height)"}]}
                ]
              },
              "rotation": {"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":{"$eval":"0.22 * duration"},"value":{"$eval":"-0.1 * tilt"},"easing":"ease_in_out"},{"time":{"$eval":"0.87 * duration"},"value":{"$eval":"tilt"}}]},
              "scale": {"keyframes":[{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":{"$eval":"0.25 * duration"},"value":[0.9,0.9],"easing":"ease_in_out"},{"time":{"$eval":"0.92 * duration"},"value":[0.78,0.78]}]},
              "opacity": {"keyframes":[{"time":0,"value":0},{"time":{"$eval":"0.11 * duration"},"value":1}]}
            }
          },
          {
            "id": "source",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"slot","role":"source"},
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.21 * duration"},"value":[{"$eval":"0.48 * width"},{"$eval":"0.46 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.4 * duration"},"value":[{"$eval":"0.53 * width"},{"$eval":"0.58 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.93 * duration"},"value":[{"$eval":"0.73 * width"},{"$eval":"height + max(width, height)"}]}
                ]
              },
              "rotation": {"keyframes":[{"time":0,"value":0,"easing":"ease_in_out"},{"time":{"$eval":"0.22 * duration"},"value":{"$eval":"-0.1 * tilt"},"easing":"ease_in_out"},{"time":{"$eval":"0.87 * duration"},"value":{"$eval":"tilt"}}]},
              "scale": {"keyframes":[{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":{"$eval":"0.25 * duration"},"value":[0.9,0.9],"easing":"ease_in_out"},{"time":{"$eval":"0.92 * duration"},"value":[0.78,0.78]}]}
            }
          }
        ],
        "parameters": {"tilt":{"type":"number","default":48,"min":-65,"max":65,"description":"Rotation in degrees as the print drops. Negative values turn left."}}
      }
    }
  }
}
```
