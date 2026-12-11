#!/usr/bin/env python3
"""
Scene layers for two effects whose geometry is arithmetic: an arrow that draws on from a label to
what it names, and an editing timeline whose playhead burns through it.

    python3 scripts/effect_layers.py arrow --from 850,470 --to 705,680 --start 16.75 --until 19.5
    python3 scripts/effect_layers.py timeline --start 9 --length 4 --source 0,20 --asset v

Points and sizes are frame pixels, times are scene seconds. Each prints one JSON list of layers to
add to the scene as they are; every layer keeps its keys on its own clock (`timeMode: "layer"`).
`--id` starts every layer id, so give each instance in one scene its own (`arrow2`, `timeline2`).

`arrow` draws a curved line on over `--draw` seconds (bent `--bend` of its length to the right of
its direction; negative bends left), its head appears as the line arrives, and both end at
`--until` (default: `--hold` seconds after the line arrives).

`timeline` lays a dark panel across the frame, centred at `--y` (default: its bottom at 75% of a tall
frame, clear of the app's caption and buttons, and 5% above a wide frame's), `--tiles` still frames of the footage taken evenly over the `--source` span (the clip's
own seconds; 6 tiles on a tall frame, 10 on a wide one), an audio bar, and a playhead. The whole
strip slides up from below the frame in 0.3 s, then the playhead crosses in the layer's length less
0.3 s at each end. Each frame flares orange as the playhead passes its centre, then burns down to a
faint ember, and the played part glows behind the playhead.

Input it cannot use exits 2 with one line on stderr. Python 3.9 or later, the standard library
only, offline.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any, Dict, List, Sequence, Tuple

Point = Tuple[float, float]
EDGE = 0.3  # seconds the strip slides in, and the playhead waits at the end
FLARE = 0.3  # seconds from a tile's orange flare to its charred hold
GLOW = 24  # the playhead's glow radius


def r(v: float) -> float:
    return round(v, 3)


def key(t: float, v: Any, easing: str = '') -> Dict[str, Any]:
    k: Dict[str, Any] = {'time': r(t), 'value': v}
    if easing:
        k['easing'] = easing
    return k


def arrow(start: float, a: Point, b: Point, draw: float = 0.4, hold: float = 2.5, bend: float = 0.2,
          color: str = '#FFFFFFFF', width: float = 10, until: float = 0, ident: str = 'arrow') -> List[Dict[str, Any]]:
    if until:
        hold = until - start - draw
    if hold <= 0:
        raise ValueError('the arrow must end after it has drawn on')
    dx, dy = b[0] - a[0], b[1] - a[1]
    length = math.hypot(dx, dy)
    if length < 1:
        raise ValueError('the arrow needs two different points')
    # One control point off the middle, to the right of the direction for a positive bend.
    nx, ny = -dy / length, dx / length
    c = ((a[0] + b[0]) / 2 + nx * bend * length, (a[1] + b[1]) / 2 + ny * bend * length)
    out_t = ((c[0] - a[0]) * 2 / 3, (c[1] - a[1]) * 2 / 3)
    in_t = ((c[0] - b[0]) * 2 / 3, (c[1] - b[1]) * 2 / 3)
    back = math.hypot(*in_t) or 1.0
    ux, uy = in_t[0] / back, in_t[1] / back  # from the tip back along the curve
    size = max(28.0, width * 4)
    wings = []
    for turn in (math.radians(35), -math.radians(35)):
        cos, sin = math.cos(turn), math.sin(turn)
        wings.append([r(b[0] + size * (ux * cos - uy * sin)), r(b[1] + size * (ux * sin + uy * cos))])
    stroke = {'type': 'stroke', 'color': color, 'width': width, 'lineCap': 'round', 'lineJoin': 'round'}
    line = {
        'id': f'{ident}-line', 'start': r(start), 'duration': r(draw + hold), 'timeMode': 'layer',
        'transform': {'position': [0, 0]},
        'content': {'kind': 'shape', 'items': [
            {'type': 'path', 'closed': False, 'vertices': [
                {'point': [r(a[0]), r(a[1])], 'outTangent': [r(out_t[0]), r(out_t[1])]},
                {'point': [r(b[0]), r(b[1])], 'inTangent': [r(in_t[0]), r(in_t[1])]}]},
            {'type': 'trim', 'start': 0, 'end': {'keyframes': [key(0, 0, 'ease_in_out'), key(draw, 1)]}},
            stroke]},
    }
    head = {
        'id': f'{ident}-head', 'start': r(start + draw), 'duration': r(hold), 'timeMode': 'layer',
        'transform': {'position': [0, 0]},
        'content': {'kind': 'shape', 'items': [
            {'type': 'path', 'closed': False, 'vertices': [{'point': wings[0]}, {'point': [r(b[0]), r(b[1])]}, {'point': wings[1]}]},
            dict(stroke)]},
    }
    return [line, head]


def timeline(start: float, length: float, source: Point, asset: str, frame: Point = (1080, 1920), y: float = 0,
             tiles: int = 0, color: str = '#FF6A00FF', ident: str = 'timeline') -> List[Dict[str, Any]]:
    w, h = frame
    tiles = tiles or (6 if w <= h else 10)
    if length <= 2 * EDGE + 0.5:
        raise ValueError(f'the timeline needs more than {2 * EDGE + 0.5} s')
    if tiles < 2:
        raise ValueError('the timeline needs at least 2 tiles')
    if source[1] <= source[0]:
        raise ValueError('--source must be in,out with out after in')
    gap = 10.0
    # A tall reel's right sixth holds the app's buttons, so the tiles and the playhead's glow stop before it.
    x0, x1 = (w * 0.06, w * 0.85 - GLOW - 3) if h > w else (w * 0.035, w * 0.965)
    tile_w = (x1 - x0 - gap * (tiles - 1)) / tiles
    tile_h = tile_w * 0.75
    panel_h = tile_h + 120  # the panel holds the tiles, the audio bar and the playhead's ends
    # A tall reel's bottom quarter sits under the app's caption and buttons, so the strip ends above it.
    y = y or h * (0.75 if h > w else 0.95) - panel_h / 2
    if y - panel_h / 2 < 0 or y + panel_h / 2 > h:
        raise ValueError(f'the {r(panel_h)} px strip does not fit the frame at --y {r(y)}')
    top = y - panel_h / 2 + 20  # the burn's top edge; the tiles sit 20 px under it
    rise = r(h - (y - panel_h / 2))  # how far below its place the strip starts
    bar_y = top + 20 + tile_h + 34
    sweep = length - 2 * EDGE

    def passes(x: float) -> float:
        return EDGE + sweep * (x - x0) / (x1 - x0)

    def layer(i: str, content: Dict[str, Any], at: Point, **extra: Any) -> Dict[str, Any]:
        # Every part rises the same distance over the same keys, so the strip enters in one piece.
        slide = {'position': {'keyframes': [key(0, [r(at[0]), r(r(at[1]) + rise)], 'ease_out'), key(EDGE, [r(at[0]), r(at[1])])]}}
        return {'id': f'{ident}-{i}', 'start': r(start), 'duration': r(length), 'timeMode': 'layer', 'content': content,
                **extra, 'animations': {**slide, **extra.get('animations', {})}}

    out = [layer('panel', {'kind': 'shape', 'items': [
        {'type': 'rect', 'size': [r(w), r(panel_h)]}, {'type': 'fill', 'color': '#0E0E12FF', 'opacity': 0.88}]}, (w / 2, y))]
    span = source[1] - source[0]
    for n in range(tiles):
        cx = x0 + tile_w / 2 + n * (tile_w + gap)
        t = passes(cx)
        at = source[0] + span * (n + 0.5) / tiles
        out.append(layer(f'frame{n}', {'kind': 'media', 'assetId': asset, 'fit': 'cover', 'bounds': [r(tile_w), r(tile_h)],
                                        'trim': {'in': r(at), 'out': r(source[1])}, 'speed': 0, 'muted': True},
                         (cx, top + 20 + tile_h / 2),
                         effects=[{'id': 'fill', 'params': {'color': color, 'opacity': {'keyframes': [
                             key(t - 0.05, 0), key(t, 0.8, 'ease_out'), key(t + FLARE, 0.25)]}}}],
                         animations={'opacity': {'keyframes': [key(t, 1, 'ease_out'), key(t + FLARE, 0.3)]}}))
    out.append(layer('audio', {'kind': 'shape', 'items': [
        {'type': 'rect', 'size': [r(x1 - x0), 40], 'roundness': 8}, {'type': 'fill', 'color': '#2FBF71FF', 'opacity': 0.85}]},
        ((x0 + x1) / 2, bar_y)))
    mid = (top + bar_y + 20) / 2
    reach = bar_y + 20 - top
    out.append(layer('burn', {'kind': 'shape', 'items': [
        {'type': 'path', 'closed': False, 'vertices': [{'point': [r(x0), r(mid)]}, {'point': [r(x1), r(mid)]}]},
        {'type': 'trim', 'start': 0, 'end': {'keyframes': [key(0, 0), key(EDGE, 0, 'linear'), key(EDGE + sweep, 1)]}},
        {'type': 'stroke', 'color': color, 'width': r(reach), 'opacity': 0.35, 'lineCap': 'butt'}]},
        (0, 0)))
    out.append(layer('playhead', {'kind': 'shape', 'items': [
        {'type': 'rect', 'size': [6, r(reach + 30)]}, {'type': 'fill', 'color': '#FF3B30FF'}]},
        (x0, mid),
        animations={'position': {'keyframes': [key(0, [r(x0), r(r(mid) + rise)], 'ease_out'), key(EDGE, [r(x0), r(mid)], 'linear'),
                                               key(EDGE + sweep, [r(x1), r(mid)])]}},
        effects=[{'id': 'glow', 'params': {'threshold': 0.1, 'radius': GLOW, 'intensity': 2}}]))
    return out


def pair(text: str, name: str) -> Point:
    try:
        a, b = (float(v) for v in text.split(','))
    except ValueError:
        raise ValueError(f'{name} must be two numbers, x,y') from None
    return a, b


def main(argv: Sequence[str] = ()) -> int:
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0].strip())
    sub = p.add_subparsers(dest='what', required=True)
    a = sub.add_parser('arrow')
    a.add_argument('--from', dest='a', required=True)
    a.add_argument('--to', dest='b', required=True)
    a.add_argument('--start', type=float, required=True)
    a.add_argument('--draw', type=float, default=0.4)
    a.add_argument('--hold', type=float, default=2.5)
    a.add_argument('--bend', type=float, default=0.2)
    a.add_argument('--color', default='#FFFFFFFF')
    a.add_argument('--width', type=float, default=10)
    a.add_argument('--until', type=float, default=0)
    a.add_argument('--id', default='arrow')
    t = sub.add_parser('timeline')
    t.add_argument('--start', type=float, required=True)
    t.add_argument('--length', type=float, required=True)
    t.add_argument('--source', required=True)
    t.add_argument('--asset', required=True)
    t.add_argument('--frame', default='1080,1920')
    t.add_argument('--y', type=float, default=0)
    t.add_argument('--tiles', type=int, default=0)
    t.add_argument('--color', default='#FF6A00FF')
    t.add_argument('--id', default='timeline')
    args = p.parse_args(list(argv) or None)
    try:
        if args.what == 'arrow':
            layers = arrow(args.start, pair(args.a, '--from'), pair(args.b, '--to'), args.draw, args.hold, args.bend, args.color, args.width,
                           args.until, args.id)
        else:
            layers = timeline(args.start, args.length, pair(args.source, '--source'), args.asset, pair(args.frame, '--frame'),
                              args.y, args.tiles, args.color, args.id)
    except ValueError as err:
        print(f'effect_layers: {err}', file=sys.stderr)
        return 2
    print(json.dumps(layers))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
