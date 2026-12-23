# Gallery lift

Use to introduce the next full-frame photograph as a print from the lower right. It pauses at a tilt, then
straightens as it grows. For a cell already visible in a grid, animate that cell in place instead.

Use `design_gallery_lift` when the catalogue and target player support it.
Otherwise merge this entry into the scene's `assets`. Keep the other assets. If the id is already taken, give the
entry, its `meta.id` and the transition the same fresh id. Add `{"between": 0, "id": "gallery_lift", "duration": 1}`
to the track's `transitions` for the first cut. Adjust the cut index and time to fit both neighbours.

The two boundary frames hold during the move. Keep continuous action outside the transition.
Check the first corner to enter, the pause and the last edge to clear. The paper rim should leave with the crop.

```json
{
  "gallery_lift": {
    "type": "transition",
    "transition": {
      "meta": {"id":"gallery_lift","displayName":"Gallery lift","description":"The next photo slides in from the right, pauses as a tilted print and straightens to fill the frame. Allow about a second for the pause."},
      "scene": {
        "version": "1.0",
        "composition": {"width":{"$eval":"width"},"height":{"$eval":"height"},"duration":{"$eval":"duration"}},
        "layers": [
          {"id":"source","start":0,"duration":{"$eval":"duration"},"content":{"kind":"slot","role":"source"},"animations":{"opacity":{"keyframes":[{"time":{"$eval":"0.74 * duration"},"value":1},{"time":{"$eval":"0.91 * duration"},"value":0}]}}},
          {
            "id": "paper",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"color","color":"#FFF8E7","size":[{"$eval":"width + min(width,height) * 0.075"},{"$eval":"height + min(width,height) * 0.075"}]},
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"1.34 * width"},{"$eval":"0.78 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.36 * duration"},"value":[{"$eval":"0.7 * width"},{"$eval":"0.68 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.49 * duration"},"value":[{"$eval":"0.7 * width"},{"$eval":"0.68 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.9 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}]}
                ]
              },
              "scale": {"keyframes":[{"time":0,"value":[0.42,0.42],"easing":"ease_in_out"},{"time":{"$eval":"0.49 * duration"},"value":[0.42,0.42],"easing":"ease_in_out"},{"time":{"$eval":"0.9 * duration"},"value":[1,1]}]},
              "rotation": {"keyframes":[{"time":0,"value":10,"easing":"ease_in_out"},{"time":{"$eval":"0.36 * duration"},"value":-5,"easing":"ease_in_out"},{"time":{"$eval":"0.49 * duration"},"value":-5,"easing":"ease_in_out"},{"time":{"$eval":"0.9 * duration"},"value":0}]},
              "opacity": {"keyframes":[{"time":0,"value":0},{"time":{"$eval":"0.12 * duration"},"value":1},{"time":{"$eval":"0.74 * duration"},"value":1},{"time":{"$eval":"0.91 * duration"},"value":0}]}
            }
          },
          {
            "id": "destination",
            "start": 0,
            "duration": {"$eval":"duration"},
            "content": {"kind":"slot","role":"destination"},
            "animations": {
              "position": {
                "keyframes": [
                  {"time":0,"value":[{"$eval":"1.34 * width"},{"$eval":"0.78 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.36 * duration"},"value":[{"$eval":"0.7 * width"},{"$eval":"0.68 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.49 * duration"},"value":[{"$eval":"0.7 * width"},{"$eval":"0.68 * height"}],"easing":"ease_in_out"},
                  {"time":{"$eval":"0.9 * duration"},"value":[{"$eval":"0.5 * width"},{"$eval":"0.5 * height"}]}
                ]
              },
              "scale": {"keyframes":[{"time":0,"value":[0.42,0.42],"easing":"ease_in_out"},{"time":{"$eval":"0.49 * duration"},"value":[0.42,0.42],"easing":"ease_in_out"},{"time":{"$eval":"0.9 * duration"},"value":[1,1]}]},
              "rotation": {"keyframes":[{"time":0,"value":10,"easing":"ease_in_out"},{"time":{"$eval":"0.36 * duration"},"value":-5,"easing":"ease_in_out"},{"time":{"$eval":"0.49 * duration"},"value":-5,"easing":"ease_in_out"},{"time":{"$eval":"0.9 * duration"},"value":0}]}
            }
          }
        ]
      }
    }
  }
}
```
