# Painted in

The place is painted while you watch. Broad dry brush strokes sweep across cream paper one after another and stack up into a glowing sky. Weather lives only inside the paint, and bare paper stays all round it. In front stands one thing with a story, in brown ink and hatched colour, that reacts when the picture is finished. It suits small, quiet moments: a letter arriving, a season turning, someone waiting.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Paper | `#F3E9D7` |
| Ink | `#33241F` |
| Sky, bottom to top | `#EFC27C`, `#E79A5C`, `#CF6F55`, `#94506A`, `#59426F` |
| Ground | `#8A8A4A`, `#B9964A`, `#6F7A4C`, `#D2A95C` |
| Main thing, its light side | `#357A78`, `#5FA39A` |
| The one accent | `#C8402F` |

Change the sky to the hour and season; keep the main thing a colour the sky does not have.

| Track | Rate |
|---|---|
| Camera | locked |
| Subject | 24 fps, every frame between holds |

- **The painting is the opening.** A few strokes are there on the first frame. Then one lands about every 0.2 s, each taking about 0.35 s, in alternate directions, until the sky is full at about 3 s.
- **The character answers it**: a look as strokes pass, a hop when the paint arrives, one clear action once it is full. Then hold, with only the weather moving.
- **Next place:** cut to clean paper and paint again. Never fade or slide the paint.
- Paint holds still once it lands: no boil.

For copy use one short handwritten line on the bare paper, never over the paint. Hold for reading time as in [FRAME.md](FRAME.md).

## Look at the demo first

Before building, call `picsart_media_video_stills` on the `painted-in` row's `previewUrl` in [the style index](style-index.md), with
`times: [0, 1, 2, 3, 5]` and `labels: true`. Match its stroke edges, colour steps, bare paper, hatching and ink line, and
compare your own frames with it before showing the shot. It shows the look only: build the user's own place, thing and
character, never its letter box and bird, and never place the demo in the film or pass it to a generation.

## Build the film shot

Everything is editable shape layers; generate no pictures. Write the strokes with a short script, from these numbers for a 1080×1920 frame:

- **Sky:** about 17 strokes stacked bottom to top, each 460 to 740 px long, rising a little to the right, with uneven ends. Together they leave paper on every side.
- **One stroke is five thin passes** side by side, about 27 px apart, 34 to 46 px wide, each with its own length, seed and slightly lighter or darker colour. A single wide pass ends in a hard block. One pass, as a shape item:

```json
{"type": "group", "contents": [
  {"type": "path", "closed": false, "vertices": [{"point": [250, 1100]}, {"point": [545, 1010]}, {"point": [850, 890]}]},
  {"type": "trim", "start": 0, "offset": 0, "end": {"keyframes": [
    {"time": 0.36, "value": 0, "easing": "ease_in_out"}, {"time": 0.7, "value": 1, "easing": "ease_in_out"}]}},
  {"type": "stroke", "color": "#d5785a", "width": 40, "lineCap": "butt", "lineJoin": "round",
   "brush": {"tip": "bristle", "coverage": 0.62, "streaks": 0.6, "seed": 11}}]}
```

- **Weather:** some 16 small leaves (or snow, petals, rain) in one group layer. Its mask is the same passes with the same trims, 30 px wide, white and with no brush, so nothing falls on bare paper. Each piece falls 120 to 190 px a second with a slow sideways sway.
- **Ground:** four short loose strokes and one thin ink line. No horizon.
- **Main thing and character:** closed shapes with a 6 to 9 px plain ink outline and a `bristle` brush fill, `angle` between -35 and 35 so the hatching shows. Lean it a few degrees.
- **Never put a brush on an upright line, or use a brush `angle` near 90**: the paint drops out. Outlines take no brush.
- **Finish:** put the scene in a `scene_ref` layer with `analog_film_finish` (`grain` 0.08, `paper` 0.45, `dust` 0, `vignette` 0.05, `tintAmount` 0).

Avoid paint to the frame edge, smooth gradients, a second accent, a moving camera and black outlines. Invent the place and the characters; never copy a named artist's picture.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
look at it empty, half painted and full with `picsart_scene_contact_sheet`, then check the joined film in
`picsart_scene_editor`.

**Proven on** a 7 s vertical shot: a sunset painted behind a leaning letter box, leaves falling inside the paint, a small bird that hops and looks up, a flag that swings up. **Not proven:** people, wide frames, copy, several places in one film.
