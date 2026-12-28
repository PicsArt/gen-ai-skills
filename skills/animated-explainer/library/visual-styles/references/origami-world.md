# Origami world

The whole screen is folded paper, with no book. Hills open like a fan, then a place folds up out of them one panel at a time. Each panel shows its crease, a light side and a dark side. The place folds away to near-bare hills and the next one folds up. It suits travel, history and how a city grew.

## Colour and motion

| Role | Suggested colour |
|---|---|
| Sky, top to horizon | `#F28F6B`, `#F9BD83`, `#FDE3B4` |
| Hills and ground | `#E9A07C`, `#9FB86A`, `#7FA556` |
| Walls | `#FBE3BD`, `#F7CFA6` |
| Roofs | `#D9573F`, `#3F8B8C` |
| Sun, trees | `#FFC84F`, `#5F9A5B` |

| Track | Rate |
|---|---|
| Camera, light and overlays | 24 fps |
| Subject | Animate on every frame between holds. |

Fold every place in and out: no fades, no pops, no scaling. Let one place finish before the next starts, and hold it for at least 2 seconds. Keep edges straight and faces flat, with no outlines and no crumpling.

For copy use a plain bold sans on the sky. Hold for reading time as in [FRAME.md](FRAME.md).

## Build the film shot

`scripts/origami.py` in the visual-styles skill folds the paper. Run it; never work out the folds yourself. Write the shot as `shot.json`, pieces from back to front, then run `python3 scripts/origami.py shot.json > scene.json`:

```json
{"frame": {"w": 1280, "h": 720}, "fps": 24, "duration": 12,
 "pieces": [
  {"kind": "sun", "at": [905, 215], "r": 118, "in": 0.2},
  {"kind": "cloud", "at": [250, 190], "size": [250, 62], "in": 0.3},
  {"kind": "hills", "y": 520, "height": 150, "color": "#e9a07c", "in": 0},
  {"kind": "hills", "y": 560, "height": 110, "color": "#9fb86a", "in": 0.35, "drift": 14,
   "peaks": [[0.05, 1.1, 0.14], [0.55, 0.25, 0.2], [0.97, 1.2, 0.14]]},
  {"kind": "ground", "y": 520, "color": "#7fa556"},
  {"id": "tower", "kind": "building", "at": [645, 578], "in": 1.7, "out": 9,
   "tiers": [[150, 105, 44], [104, 84, 38], [66, 64, 66]], "wall": "#fbe3bd", "roof": "#d9573f"},
  {"id": "hall", "kind": "building", "at": [455, 592], "in": 3.3, "out": 8.8,
   "tiers": [[92, 66, 34], [50, 40, 44]], "wall": "#f7cfa6", "roof": "#3f8b8c"},
  {"kind": "tree", "at": [215, 640], "h": 170, "in": 5, "out": 8.4, "drift": 34}]}
```

- The script's opening note explains each field. An error names the piece and what to change.
- Suggest a real landmark by its tiers, roof line and colours. Leave `out` off a place that stays.
- Nearer pieces get a larger `drift`: that is the slow camera.
- The scene is megabytes: never read or paste it. Upload the file with `picsart_upload_local_files` (`type: "scene"`) and use its URL.
- Add characters as layers with `picsart_scene_patch`: flat faceted shapes in the same light. They walk in once the place stands.

Keep these layers in the shot for review and export. Validate the shot with `picsart_scene_validate`,
look at each fold halfway with `picsart_scene_contact_sheet`, then check the joined film in
`picsart_scene_editor`.
