# Film advance

Use between two full-frame shots when the film needs to appear, advance left by one exposure and disappear.
For a strip that stays visible across several stops, move the whole strip as one piece instead.

Use `design_film_advance` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. Keep the other assets. If the id is already taken, give the
entry, its `meta.id` and the transition the same fresh id. Add `{"between": 0, "id": "film_advance", "duration": 1}`
to the track's `transitions` for the first cut. Adjust the cut index and time to fit both neighbours.

The two boundary frames hold during the move. Keep continuous action outside the transition.
Look for two rows of holes travelling with the film. The dark gap between frames should close before playback resumes.

```json
{
  "film_advance": {
    "type": "transition",
    "transition": {
      "meta": {"id":"film_advance","displayName":"Film advance","description":"The view pulls back into perforated film, steps one frame to the left and pushes into the next shot. Use a window near one second."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "layers": [
          {
            "id": "base",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"color","color":"#161412","size":[{"$eval":"1 * width"},{"$eval":"1 * height"}]},
            "animations": {"opacity":{"keyframes":[{"time":0,"value":0},{"time":{"$eval":"0.14 * duration"},"value":1},{"time":{"$eval":"0.8 * duration"},"value":1},{"time":{"$eval":"0.92 * duration"},"value":0}]}}
          },
          {
            "id": "perforations",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {
              "kind": "shape",
              "items": [
                {"$each":"holes","as":"i","body":{"type":"rect","size":[{"$eval":"0.043 * width"},{"$eval":"0.036 * height"}],"position":[{"$eval":"(i + 0.5 - holes / 2) * 1.89 / holes * width"},{"$eval":"-0.45 * height"}]}},
                {"$each":"holes","as":"i","body":{"type":"rect","size":[{"$eval":"0.043 * width"},{"$eval":"0.036 * height"}],"position":[{"$eval":"(i + 0.5 - holes / 2) * 1.89 / holes * width"},{"$eval":"0.45 * height"}]}},
                {"type":"fill","color":"#FFF8E7"}
              ]
            },
            "animations": {
              "position": {"keyframes":[{"time":{"$eval":"0.23 * duration"},"value":[{"$eval":"0.92 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.68 * duration"},"value":[{"$eval":"0.08 * width"},{"$eval":"0.5 * height"}]}]},
              "opacity": {"keyframes":[{"time":0,"value":0},{"time":{"$eval":"0.14 * duration"},"value":1},{"time":{"$eval":"0.8 * duration"},"value":1},{"time":{"$eval":"0.92 * duration"},"value":0}]}
            }
          },
          {
            "id": "source",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"slot","role":"source"},
            "animations": {
              "scale": {
                "keyframes": [{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":{"$eval":"0.23 * duration"},"value":[0.8,0.8],"easing":"ease_in_out"},{"time":{"$eval":"0.68 * duration"},"value":[0.8,0.8],"easing":"ease_in_out"},{"time":{"$eval":"0.92 * duration"},"value":[1,1]}]
              },
              "position": {"keyframes":[{"time":{"$eval":"0.23 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},{"time":{"$eval":"0.68 * duration"},"value":[{"$eval":"-0.34 * width"},{"$eval":"0.5 * height"}]}]}
            }
          },
          {
            "id": "destination",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"slot","role":"destination"},
            "animations": {
              "scale": {
                "keyframes": [{"time":0,"value":[1,1],"easing":"ease_in_out"},{"time":{"$eval":"0.23 * duration"},"value":[0.8,0.8],"easing":"ease_in_out"},{"time":{"$eval":"0.68 * duration"},"value":[0.8,0.8],"easing":"ease_in_out"},{"time":{"$eval":"0.92 * duration"},"value":[1,1]}]
              },
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"1.5 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.23 * duration"},"value":[{"$eval":"1.34 * width"},{"$eval":"0.5 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.68 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}]}
                ]
              }
            }
          }
        ],
        "parameters": {"holes":{"type":"number","default":18,"min":18,"max":24,"enum":[18,20,22,24],"description":"Perforations along each edge of the film."}}
      }
    }
  }
}
```
