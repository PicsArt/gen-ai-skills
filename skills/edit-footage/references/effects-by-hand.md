# The arrow, timeline, chat bubbles and checklist by hand

For a chat where scripts cannot run: the layers `effect_layers.py` prints, to copy and fill in.
Colours, widths and easings stay as they are. Check the result with `picsart_scene_contact_sheet`.

## Arrow

From A, beside the label, to B, its tip just off the face, over a still from 2 s to 4 s. It draws in
0.4 s, then the head shows. Example: A 850,470 and B 705,680.

```json
[
  {
    "id": "arrow-line",
    "start": 2,
    "duration": 2,
    "timeMode": "layer",
    "transform": {"position": [0, 0]},
    "content": {
      "kind": "shape",
      "items": [
        {
          "type": "path",
          "closed": false,
          "vertices": [{"point": [850, 470], "outTangent": [-76.33, 50.7]}, {"point": [705, 680], "inTangent": [20.3, -89.33]}]
        },
        {"type": "trim", "start": 0, "end": {"keyframes": [{"time": 0, "value": 0, "easing": "ease_in_out"}, {"time": 0.4, "value": 1}]}},
        {"type": "stroke", "color": "#FFFFFFFF", "width": 10, "lineCap": "round", "lineJoin": "round"}
      ]
    }
  },
  {
    "id": "arrow-head",
    "start": 2.4,
    "duration": 1.6,
    "timeMode": "layer",
    "transform": {"position": [0, 0]},
    "content": {
      "kind": "shape",
      "items": [
        {"type": "path", "closed": false, "vertices": [{"point": [734.6, 653.1]}, {"point": [705, 680]}, {"point": [689.9, 643]}]},
        {"type": "stroke", "color": "#FFFFFFFF", "width": 10, "lineCap": "round", "lineJoin": "round"}
      ]
    }
  }
]
```

For other points, with `dx, dy` = B - A:

- `outTangent` = `dx/3 - 0.133*dy, dy/3 + 0.133*dx`
- `inTangent` = `-dx/3 - 0.133*dy, -dy/3 + 0.133*dx`
- the head's middle point is B; with `ux, uy` = `inTangent` divided by its length, its ends are
  B + `32.8*ux - 22.9*uy, 32.8*uy + 22.9*ux` and B + `32.8*ux + 22.9*uy, 32.8*uy - 22.9*ux`

The line starts with the still, the head 0.4 s later, and both end with it. A second arrow takes
other ids.

## Timeline

4 s long, for a 1080x1920 frame. The playhead lands 3.7 s after the start, so `start` is the second of
its word minus 3.7. With less than 3.7 s before that word, start at 0 and land at the word's second `c`, 0.8 at the earliest:
write `c` for the 3.7 of the playhead and the burn (not the strip's), and `0.3 + (t - 0.3) * (c - 0.3) / 3.4`
for each frame's `t`. `assetId` is the user's video.

```json
[
  {
    "id": "timeline",
    "start": 2,
    "duration": 4,
    "timeMode": "layer",
    "transform": {"position": [540, 960]},
    "content": {
      "kind": "composition",
      "fit": "none",
      "layers": [
        {
          "id": "timeline-strip",
          "start": 0,
          "duration": 4,
          "timeMode": "layer",
          "transform": {"position": [540, 960]},
          "content": {
            "kind": "composition",
            "fit": "none",
            "layers": [
              {
                "id": "timeline-panel",
                "start": 0,
                "duration": 4,
                "timeMode": "layer",
                "transform": {"position": [540, 1331.5]},
                "content": {"kind": "shape", "items": [{"type": "rect", "size": [1080, 217]}, {"type": "fill", "color": "#0E0E12FF", "opacity": 0.88}]}
              },
              {
                "id": "timeline-frame0",
                "start": 0,
                "duration": 4,
                "timeMode": "layer",
                "transform": {"position": [129.5, 1311.5]},
                "content": {"kind": "media", "assetId": "v", "fit": "cover", "bounds": [129.4, 97], "trim": {"in": 1, "out": 12}, "speed": 0, "muted": true},
                "effects": [
                  {
                    "id": "fill",
                    "params": {
                      "color": "#FF6A00FF",
                      "opacity": {"keyframes": [{"time": 0.52, "value": 0}, {"time": 0.57, "value": 0.8, "easing": "ease_out"}, {"time": 0.87, "value": 0.25}]}
                    }
                  }
                ],
                "animations": {"opacity": {"keyframes": [{"time": 0.57, "value": 1, "easing": "ease_out"}, {"time": 0.87, "value": 0.3}]}}
              },
              {
                "id": "timeline-audio",
                "start": 0,
                "duration": 4,
                "timeMode": "layer",
                "transform": {"position": [477.9, 1394]},
                "content": {
                  "kind": "shape",
                  "items": [{"type": "rect", "size": [826.2, 40], "roundness": 8}, {"type": "fill", "color": "#2FBF71FF", "opacity": 0.85}]
                }
              },
              {
                "id": "timeline-burn",
                "start": 0,
                "duration": 4,
                "timeMode": "layer",
                "transform": {"position": [0, 0]},
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type": "path", "closed": false, "vertices": [{"point": [64.8, 1328.5]}, {"point": [891, 1328.5]}]},
                    {
                      "type": "trim",
                      "start": 0,
                      "end": {"keyframes": [{"time": 0, "value": 0}, {"time": 0.3, "value": 0, "easing": "linear"}, {"time": 3.7, "value": 1}]}
                    },
                    {"type": "stroke", "color": "#FF6A00FF", "width": 171, "opacity": 0.35, "lineCap": "butt"}
                  ]
                }
              },
              {
                "id": "timeline-playhead",
                "start": 0,
                "duration": 4,
                "timeMode": "layer",
                "transform": {"position": [64.8, 1328.5]},
                "content": {"kind": "shape", "items": [{"type": "rect", "size": [6, 201]}, {"type": "fill", "color": "#FF3B30FF"}]},
                "animations": {
                  "position": {
                    "keyframes": [
                      {"time": 0, "value": [64.8, 1328.5]},
                      {"time": 0.3, "value": [64.8, 1328.5], "easing": "linear"},
                      {"time": 3.7, "value": [891, 1328.5]}
                    ]
                  }
                },
                "effects": [{"id": "glow", "params": {"threshold": 10, "radius": 24, "intensity": 2}}]
              }
            ],
            "composition": {"width": 1080, "height": 1920, "duration": 4}
          },
          "animations": {
            "position": {
              "keyframes": [
                {"time": 0, "value": [540, 1657], "easing": "ease_out"},
                {"time": 0.3, "value": [540, 960]},
                {"time": 3.7, "value": [540, 960], "easing": "ease_in"},
                {"time": 4, "value": [540, 1657]}
              ]
            }
          }
        }
      ],
      "composition": {"width": 1080, "height": 1920, "duration": 4}
    }
  }
]
```

Only the first of the frames is written out. Add `timeline-frame1` and on, right after it, from this
table, `n` counting from 0. A frame shows the video at `in + (out - in) * (n + 0.5) / frames` of the
stretch it covers: that is its `trim.in`, and `trim.out` is the stretch's end (the example covers 0 to
12 s). Its three times are `t - 0.05`, `t` and `t + 0.3`.

| | 1080x1920 | 1920x1080 |
|---|---|---|
| frames | 6 | 10 |
| frame `n`: x | 129.5 + 139.4n | 152 + 179.6n |
| frame `n`: `t` | 0.57 + 0.573n | 0.46 + 0.342n |
| frame: y, `bounds` | 1311.5, 129.4x97 | 882.4, 169.6x127.2 |
| panel: y, height | 1331.5, 217 | 902.4, 247.2 |
| audio: x, y, width | 477.9, 1394, 826.2 | 960, 980, 1785.6 |
| burn and playhead: x from, x to, y | 64.8, 891, 1328.5 | 67.2, 1852.8, 899.4 |
| burn width, playhead height | 171, 201 | 201.2, 231.2 |
| strip: y when below the frame | 1657 | 841.2 |

At 1920x1080 both groups measure 1920x1080 and sit at 960,540, and the panel is 1920 wide at x 960.
For any other frame, take the column nearer in shape, scale the outer group by the frame's width over
the column's, and move it so the panel stays low and off the face.

## Chat bubbles

The group runs from the first message to the second they are all gone. Example: a message at 1 s, the
next at 3 s, gone at 6 s; only the first bubble is written out.

```json
[
  {
    "id": "bubbles",
    "start": 1,
    "duration": 5,
    "timeMode": "layer",
    "transform": {"position": [540, 960]},
    "content": {
      "kind": "composition",
      "fit": "none",
      "layers": [
        {
          "id": "bubbles-0",
          "start": 0,
          "duration": 5,
          "timeMode": "layer",
          "transform": {"position": [268.7, 1369.5]},
          "content": {
            "kind": "composition",
            "fit": "none",
            "layers": [
              {
                "id": "bubbles-0-back",
                "start": 0,
                "duration": 5,
                "timeMode": "layer",
                "transform": {"position": [203.9, 51.3]},
                "content": {"kind": "shape", "items": [{"type": "rect", "size": [407.8, 102.6], "roundness": 42}, {"type": "fill", "color": "#F1F1F4FF"}]}
              },
              {
                "id": "bubbles-0-line0",
                "start": 0,
                "duration": 5,
                "timeMode": "layer",
                "transform": {"position": [38, 51.3]},
                "content": {
                  "kind": "text",
                  "text": "Are you coming?",
                  "font": {"family": "default", "size": 42},
                  "color": "#111114FF",
                  "alignment": "left",
                  "lineHeight": 54.6
                }
              }
            ],
            "composition": {"width": 408, "height": 103, "duration": 5}
          },
          "animations": {
            "position": {
              "keyframes": [
                {"time": 0, "value": [268.7, 1403.5], "easing": "ease_out"},
                {"time": 0.28, "value": [268.7, 1369.5]},
                {"time": 2, "value": [268.7, 1369.5], "easing": "ease_out"},
                {"time": 2.24, "value": [268.7, 1244.9]}
              ]
            },
            "scale": {"keyframes": [{"time": 0, "value": [0.94, 0.94], "easing": "ease_out"}, {"time": 0.28, "value": [1, 1]}]},
            "opacity": {"keyframes": [{"time": 0, "value": 1}, {"time": 4.7, "value": 1}, {"time": 5, "value": 0}]}
          },
          "effects": [{"id": "drop_shadow", "params": {"offset": [0, 6], "blur": 18, "color": "#00000059"}}]
        }
      ],
      "composition": {"width": 1080, "height": 1920, "duration": 5}
    }
  }
]
```

A bubble per message, its `start` the message's second minus the group's, all ending with the group:

- Lines of at most 24 characters, a Chinese, Japanese or Korean one counting as two, one text layer each: line `n` at x 38, y `51.3 + 54.6n`. With `L`
  lines the bubble is `h = 48 + 54.6L` high and `w` = 76 + 22 a character (30 in capitals, 42 for those) of its longest line wide; its
  back sits at its middle.
- It rests at y `1420.8 - h/2`, coming from 34 lower; x is `64.8 + w/2` on the left, `896.4 - w/2` on
  the right. Keep one side for all, the one away from the person.
- At each later message it moves up by that message's `h + 22` in 0.24 s, from the resting place it has
  then. The third later message ends it, 0.3 s after that one starts.
- A message the user sent is `#0A84FFFF` with `#FFFFFFFF` text.

At 1920x1080 the group measures 1920x1080 at 960,540; the resting y is `993.6 - h/2`, x `115.2 + w/2` or
`1804.8 - w/2`.

## Checklist

The card comes in 0.3 s before its first row. Example: a step named at 1.3 s, done at 2.5 s, the card
gone at 6 s.

```json
[
  {
    "id": "checklist",
    "start": 1,
    "duration": 5,
    "timeMode": "layer",
    "transform": {"position": [540, 960]},
    "content": {
      "kind": "composition",
      "fit": "none",
      "layers": [
        {
          "id": "checklist-body",
          "start": 0,
          "duration": 5,
          "timeMode": "layer",
          "transform": {"position": [540, 1333.8]},
          "content": {
            "kind": "composition",
            "fit": "none",
            "layers": [
              {
                "id": "checklist-card",
                "start": 0,
                "duration": 5,
                "timeMode": "layer",
                "transform": {"position": [380, 125.4]},
                "content": {"kind": "shape", "items": [{"type": "rect", "size": [760, 250.8], "roundness": 36}, {"type": "fill", "color": "#FFFFFFFF"}]}
              },
              {
                "id": "checklist-title",
                "start": 0,
                "duration": 5,
                "timeMode": "layer",
                "transform": {"position": [48, 78]},
                "content": {
                  "kind": "text",
                  "text": "Before I leave",
                  "font": {"family": "default", "size": 48},
                  "color": "#111114FF",
                  "alignment": "left",
                  "lineHeight": 62.4
                }
              },
              {
                "id": "checklist-0-ring",
                "start": 0.3,
                "duration": 4.7,
                "timeMode": "layer",
                "transform": {"position": [72, 180]},
                "content": {"kind": "shape", "items": [{"type": "ellipse", "size": [44, 44]}, {"type": "stroke", "color": "#B8B8C0FF", "width": 4}]},
                "animations": {"opacity": {"keyframes": [{"time": 0, "value": 0, "easing": "ease_out"}, {"time": 0.25, "value": 1}]}}
              },
              {
                "id": "checklist-0-text",
                "start": 0.3,
                "duration": 4.7,
                "timeMode": "layer",
                "transform": {"position": [124, 180]},
                "content": {
                  "kind": "text",
                  "text": "Pack the bag",
                  "font": {"family": "default", "size": 42},
                  "color": "#111114FF",
                  "alignment": "left",
                  "lineHeight": 54.6
                },
                "animations": {"opacity": {"keyframes": [{"time": 0, "value": 0, "easing": "ease_out"}, {"time": 0.25, "value": 1}]}}
              },
              {
                "id": "checklist-0-disc",
                "start": 1.5,
                "duration": 3.5,
                "timeMode": "layer",
                "transform": {"position": [72, 180]},
                "content": {"kind": "shape", "items": [{"type": "ellipse", "size": [50, 50]}, {"type": "fill", "color": "#22C55EFF"}]},
                "animations": {
                  "scale": {
                    "keyframes": [{"time": 0, "value": [0, 0], "easing": "ease_out"}, {"time": 0.14, "value": [1.15, 1.15]}, {"time": 0.22, "value": [1, 1]}]
                  }
                }
              },
              {
                "id": "checklist-0-check",
                "start": 1.5,
                "duration": 3.5,
                "timeMode": "layer",
                "transform": {"position": [72, 180]},
                "content": {
                  "kind": "shape",
                  "items": [
                    {"type": "path", "closed": false, "vertices": [{"point": [-12, 1]}, {"point": [-4, 9]}, {"point": [12, -8]}]},
                    {
                      "type": "trim",
                      "start": 0,
                      "end": {"keyframes": [{"time": 0, "value": 0}, {"time": 0.1, "value": 0, "easing": "ease_out"}, {"time": 0.3, "value": 1}]}
                    },
                    {"type": "stroke", "color": "#FFFFFFFF", "width": 6, "lineCap": "round", "lineJoin": "round"}
                  ]
                }
              }
            ],
            "composition": {"width": 760, "height": 251, "duration": 5}
          },
          "animations": {
            "position": {"keyframes": [{"time": 0, "value": [540, 1393.8], "easing": "ease_out"}, {"time": 0.3, "value": [540, 1333.8]}]},
            "opacity": {"keyframes": [{"time": 0, "value": 0}, {"time": 0.2, "value": 1}, {"time": 4.7, "value": 1}, {"time": 5, "value": 0}]}
          },
          "effects": [{"id": "drop_shadow", "params": {"offset": [0, 10], "blur": 36, "color": "#00000066"}}]
        }
      ],
      "composition": {"width": 1080, "height": 1920, "duration": 5}
    }
  }
]
```

- Row `i`, from 0, is the four row layers at y `180 + 84i`; its ring and text start when the step is
  named, its disc and check when it is done, all ending with the card. A row holds 24 characters, counted as in the bubbles.
- With `N` rows the card is `H = 166.8 + 84N` high: its shape and the body's `composition` take `H`, the
  shape sits at `H/2`, the body at y `1459.2 - H/2`, coming from 60 lower.

At 1920x1080 the outer group measures 1920x1080 at 960,540 and the body sits at x 960, y `1015.2 - H/2`.
