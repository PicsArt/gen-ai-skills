#!/usr/bin/env python3
"""
Build an Origami world shot: paper places that fold up out of bare hills and fold away again.

    python3 scripts/origami.py input.json > scene.json
    python3 scripts/origami.py < input.json > scene.json

The input is one JSON object. Sizes and positions are frame px, times are shot seconds:

    {"frame": {"w": 1280, "h": 720}, "fps": 24, "duration": 12, "seed": 7,
     "sky": ["#f28f6b", "#f9bd83", "#fde3b4"],
     "pieces": [
       {"kind": "sun", "at": [905, 215], "r": 118, "color": "#ffc84f", "in": 0.2},
       {"kind": "cloud", "at": [250, 190], "size": [250, 62], "in": 0.3},
       {"kind": "hills", "y": 520, "height": 150, "color": "#e9a07c", "in": 0},
       {"kind": "ground", "y": 520, "color": "#7fa556"},
       {"kind": "building", "at": [645, 578], "tiers": [[150, 105, 44], [66, 64, 66]],
        "wall": "#fbe3bd", "roof": "#d9573f", "in": 1.7, "out": 9},
       {"kind": "tree", "at": [335, 548], "h": 120, "color": "#5f9a5b", "in": 4.6, "out": 8.5}]}

- `pieces` run back to front. `at` is the middle of the base for a building or a tree, and the
  centre for the sun or a cloud. `y` is where hills stand, or the top edge of the ground.
- A tier is `[width, wall height, roof height]`; the first tier is the lowest.
- `in` starts a piece's fold. `out`, for a building or a tree, starts it folding away; without it
  the piece stays. `peaks` on hills lists `[place 0-1, height 0-1, width 0-1]`.
- `drift` is how far a piece slides over the shot, for depth. `id` names its layer.

It prints one scene as one JSON line. Input it cannot fold exits 1, with one line on stderr.

Each building or tree is one flat net. The base is hinged on the ground and every other panel on
its parent, folded a full half turn over the front, so a child always draws over its parent.
Corners are worked out in depth, then written as flat shape points. A panel's colour follows its
angle to one light.

Python 3.9 or later, the standard library only, offline.
"""
from __future__ import annotations

import json
import math
import random
import re
import sys
from typing import Any, Callable, Dict, List, Optional, Sequence, Set, Tuple

Vec = List[float]
Fold = Tuple[Callable[[float], float], Set[float]]  # angle at a time, and the times to key

TILT = math.radians(14)  # the camera looks down this much
CAMERA = 1500 / 1280  # how far off the camera is, in long sides of the frame
EDGE_ON = 76  # 90 minus the tilt: the base starts as a line
FOLDED = 180
WING, ROOF, LEAF, TREE = -48, -24, -30, -38  # resting angles
PAPER_BACK = '#f3e6cf'
LIT, SHADOW = (255, 250, 236), (140, 66, 52)
TIER_GAP = 0.84
SKY = 'origami-sky'  # the backdrop's layer id
KEYS_PER_SECOND = 12


class InputError(ValueError):
    pass


class PieceError(InputError):
    """A fault found deep in a fold; the piece's name is put in front of it."""


def dot(a: Vec, b: Vec) -> float:
    return sum(x * y for x, y in zip(a, b))


def add(a: Vec, b: Vec) -> Vec:
    return [x + y for x, y in zip(a, b)]


def mul(a: Vec, k: float) -> Vec:
    return [x * k for x in a]


def sub(a: Vec, b: Vec) -> Vec:
    return [x - y for x, y in zip(a, b)]


def cross(a: Vec, b: Vec) -> Vec:
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def unit(a: Vec) -> Vec:
    return mul(a, 1 / (math.sqrt(dot(a, a)) or 1))


def rotate(v: Vec, axis: Vec, a: float) -> Vec:
    c, s = math.cos(a), math.sin(a)
    return add(add(mul(v, c), mul(cross(axis, v), s)), mul(axis, dot(axis, v) * (1 - c)))


LIGHT = unit([-0.62, 0.42, 0.66])
VIEW = [0, math.sin(TILT), math.cos(TILT)]


def project(p: Vec, at: Vec, camera: float) -> Vec:
    x, y, z = p
    away = camera - (z * math.cos(TILT) + y * math.sin(TILT))
    if away < camera / 10:
        raise PieceError('is too big for the frame: make it smaller')
    s = camera / away
    return [round(at[0] + x * s, 1), round(at[1] - (y * math.cos(TILT) - z * math.sin(TILT)) * s, 1)]


def shade(color: str, k: float) -> str:
    """Mix toward cream or a warm shadow; changing the saturation makes harsh stripes."""
    to = LIT if k > 1 else SHADOW
    a = min(1, (k - 1) * 1.5 if k > 1 else (1 - k) * 1.05)
    rgb = [int(color[i:i + 2], 16) for i in (1, 3, 5)]
    return '#%02x%02x%02x' % tuple(round(x + (y - x) * a) for x, y in zip(rgb, to))


def lit(normal: Vec) -> float:
    return 0.76 + 0.34 * max(0, dot(normal, LIGHT))


def ease(u: float) -> float:
    """A soft start, and a small settle past the end."""
    if u <= 0:
        return 0
    if u >= 1:
        return 1
    settle = 0.11 * math.sin(math.pi * u) * u * u * (u - 0.5) * 2 if u > 0.5 else 0
    return u * u * (3 - 2 * u) + settle


def quads(xs: Sequence[Vec]) -> Tuple[List[Vec], List[Vec]]:
    a, b, c, d = xs
    return [a, b, c], [a, c, d]


class Shot:
    def __init__(self, spec: Dict[str, Any]):
        frame = spec.get('frame', {'w': 1280, 'h': 720})
        self.w, self.h = number(frame, 'w', 'frame'), number(frame, 'h', 'frame')
        self.fps = number(spec, 'fps', 'input', 24)
        self.duration = number(spec, 'duration', 'input')
        if min(self.w, self.h, self.fps, self.duration) <= 0:
            raise InputError('frame, fps and duration must be above 0')
        self.camera = CAMERA * max(self.w, self.h)
        self.random = random.Random(spec.get('seed', 7))
        self.layers: List[Dict[str, Any]] = []

    def snap(self, t: float) -> float:
        return round(t * self.fps) / self.fps

    def fold(self, a0: float, a1: float, moves: Sequence[Tuple[float, float, int]]) -> Fold:
        """An angle that opens from a0 to a1 (direction 1) and closes back (direction -1)."""
        moves = [(self.snap(t0), self.snap(t1), way) for t0, t1, way in moves]  # ends land on a frame
        if any(t1 <= t0 for t0, t1, _ in moves):
            raise PieceError('has a fold shorter than a frame: raise `fps`')

        def at(t: float) -> float:
            v = a0
            for t0, t1, way in moves:
                if t < t0:
                    break
                u = ease((t - t0) / (t1 - t0))
                v = a0 + (a1 - a0) * u if way > 0 else a1 + (a0 - a1) * u
            return v
        times: Set[float] = set()
        for t0, t1, _ in moves:
            n = max(4, math.ceil((t1 - t0) * KEYS_PER_SECOND))
            times |= {self.snap(t0 + (t1 - t0) * i / n) for i in range(n + 1)}
        return at, times

    def fit(self, name: str, times: Set[float]) -> float:
        """The time of the last fold, refused when it is past the shot."""
        last = max(times, default=0)
        if last > self.duration + 1e-4:  # key times are written to four places
            raise InputError('%s ends at %.2f s, past the shot\'s %s s' % (name, last, self.duration))
        return last

    def layer(self, name: str, items: List[Any], drift: float = 0,
              show: Optional[Tuple[float, Optional[float]]] = None) -> None:
        """`items` are back to front; a shape layer draws its first item on top."""
        if name == SKY or any(x['id'] == name for x in self.layers):
            raise InputError('two pieces share the id "%s"' % name)
        out: Dict[str, Any] = {
            'id': name, 'start': 0, 'duration': self.duration,
            'content': {'kind': 'shape', 'items': items[::-1]},
            'transform': {'position': [0, 0], 'anchor': [0, 0]},
            'effects': [{'id': 'drop_shadow', 'params': {'offset': [5, 6], 'blur': 9, 'color': '#5a2f3a55'}}],
        }
        tracks: Dict[str, Any] = {}
        if drift:
            tracks['position'] = track([(0, [drift, 0]), (self.duration, [-drift, 0])])
        if show:
            # A folded pack is hidden: before it opens, and once it has closed.
            a, one = self.snap(show[0]), 1 / self.fps
            keys = [(a, 0), (a + one, 1)] if a > 0 else [(0, 0), (one, 1)]
            if a > 0:
                keys.insert(0, (0, 0))
            if show[1] is not None and show[1] < self.duration:
                keys += [(show[1] - one, 1), (show[1], 0)]
            tracks['opacity'] = track(keys)
        if tracks:
            out['animations'] = tracks
        self.layers.append(out)


def track(keys: Sequence[Tuple[float, Any]]) -> Dict[str, Any]:
    out = [{'time': round(t, 4), 'value': v, 'easing': 'linear'} for t, v in keys]
    del out[-1]['easing']
    return {'keyframes': out}


def keyed(times: List[float], values: List[Any]) -> Any:
    """A plain value when nothing moves, else keys without the ones inside a hold."""
    if all(v == values[0] for v in values):
        return values[0]
    last = len(times) - 1
    return track([(t, v) for i, (t, v) in enumerate(zip(times, values))
                  if i in (0, last) or not values[i - 1] == v == values[i + 1]])


def facet(points: Callable[[float], List[Vec]], color: Callable[[float], str], times: Set[float],
          edge: bool = True) -> Dict[str, Any]:
    ts = sorted(times | {0.0})
    corners = [points(t) for t in ts]
    fill = keyed(ts, [color(t) for t in ts])
    contents: List[Dict[str, Any]] = [{
        'type': 'path', 'closed': True,
        'vertices': [{'point': keyed(ts, [c[i] for c in corners])} for i in range(len(corners[0]))],
    }]
    if edge:  # a hairline of the same colour closes the gap between neighbours
        contents.append({'type': 'stroke', 'color': fill, 'width': 1.2, 'lineJoin': 'round'})
    contents.append({'type': 'fill', 'color': fill})
    return {'type': 'group', 'contents': contents}


class Panel:
    """One face of a net. It turns about `hinge`, away from direction `out`, on top of its parent."""

    def __init__(self, poly: Sequence[Sequence[float]], color: str, parent: Optional['Panel'] = None,
                 hinge: Sequence[float] = (), out: Sequence[float] = (), fold: Optional[Fold] = None,
                 tone: float = 1, flat: bool = False):
        self.poly = [[*p, 0] for p in poly]
        self.color, self.parent, self.fold, self.tone, self.flat = color, parent, fold, tone, flat
        self.hinge = [*hinge, 0]
        self.axis = unit(cross([*out, 0], [0, 0, 1])) if fold else [0, 0, 0]
        self.tab = False

    def times(self) -> Set[float]:
        return (self.fold[1] if self.fold else set()) | (self.parent.times() if self.parent else set())

    def place(self, v: Vec, t: float, direction: bool = False) -> Vec:
        if self.fold:
            a = math.radians(self.fold[0](t))
            v = rotate(v, self.axis, a) if direction else \
                add(rotate(sub(v, self.hinge), self.axis, a), self.hinge)
        return self.parent.place(v, t, direction) if self.parent else v

    def corners(self, t: float) -> List[Vec]:
        if not self.tab or not self.fold:
            return self.poly
        # A roof corner is a small tab while folded, or it would stick up like a horn.
        a, b, c = self.poly
        k = 0.12 + 0.88 * max(0, min(1, (FOLDED - self.fold[0](t)) / 150))
        return [a, add(a, mul(sub(b, a), k)), c]

    def shown(self, t: float) -> str:
        n = self.place([0, 0, 1], t, True)
        if dot(n, VIEW) >= 0:
            return shade(self.color, self.tone * lit(n))
        return shade(PAPER_BACK, max(0.9, self.tone * lit(mul(n, -1))))

    def draw(self, at: Vec, camera: float) -> Dict[str, Any]:
        return facet(lambda t: [project(self.place(v, t), at, camera) for v in self.corners(t)],
                     self.shown, self.times(), not self.flat)


def creased(poly: Sequence[Vec], parent: Panel, color: str, tones: Tuple[float, float]) -> List[Panel]:
    return [Panel(tri, color, parent, tone=k) for tri, k in zip(quads(poly), tones)]


def number(d: Any, key: str, where: str, default: Optional[float] = None) -> float:
    v = d.get(key, default) if isinstance(d, dict) else None
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        raise InputError('%s needs a number `%s`' % (where, key))
    return v


def numbers(d: Dict[str, Any], key: str, count: int, where: str) -> List[float]:
    v = d.get(key)
    if not isinstance(v, list) or len(v) != count:
        raise InputError('%s needs `%s` as %d numbers' % (where, key, count))
    return [number({key: x}, key, where) for x in v]


def color(d: Dict[str, Any], key: str, default: str, where: str) -> str:
    v = d.get(key, default)
    if not isinstance(v, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', v):
        raise InputError('%s needs `%s` as #rrggbb' % (where, key))
    return v


def moves(opens: Tuple[float, float], closes: Optional[Tuple[float, float]]) -> List[Tuple[float, float, int]]:
    return [(*opens, 1)] + ([(*closes, -1)] if closes else [])


def finish(shot: Shot, name: str, panels: List[Panel], at: Vec, drift: float, start: float,
           out: Optional[float], ends: float) -> None:
    """Refuse a fold the shot has no room for, then draw the net."""
    if out is not None and out < ends:
        raise InputError('%s is still opening at %.2f s: set `out` to %.2f or later' % (name, out, ends))
    last = shot.fit(name, set().union(*(p.times() for p in panels)))
    shot.layer(name, [p.draw(at, shot.camera) for p in panels], drift, (start, last if out is not None else None))


def building(shot: Shot, name: str, d: Dict[str, Any]) -> None:
    at, t0 = numbers(d, 'at', 2, name), number(d, 'in', name)
    out = number(d, 'out', name) if 'out' in d else None
    wall, roof = color(d, 'wall', '#fbe3bd', name), color(d, 'roof', '#d9573f', name)
    door = color(d, 'door', '#8d4a48', name)
    if not isinstance(d.get('tiers'), list) or not d['tiers']:
        raise InputError('%s needs `tiers`, each [width, wall height, roof height]' % name)
    tiers = [numbers({'tiers': x}, 'tiers', 3, name) for x in d['tiers']]
    panels: List[Panel] = []
    parent: Optional[Panel] = None
    y = 0.0
    for q, (w, h, rh) in enumerate(tiers):
        t = t0 + q * TIER_GAP

        def closing(step: int, early: float = 0) -> Optional[Tuple[float, float]]:
            if out is None:
                return None
            a = out + (len(tiers) - 1 - q) * .36 + step * .16 - early
            return a, a + .42

        quad = [(-w / 2, y), (w / 2, y), (w / 2, y + h), (-w / 2, y + h)]
        body = Panel(quad, wall, parent, (0, y), (0, 1),
                     shot.fold(FOLDED if parent else EDGE_ON, 0, moves((t, t + .7), closing(2))))
        panels += [body, *creased(quad, body, wall, (1.0, 1.045))]
        dw, dh, foot = w * .3, h * .62, y + h * .02
        panels.append(Panel([(-dw / 2, foot), (dw / 2, foot), (dw / 2, y + dh * .7), (0, y + dh),
                             (-dw / 2, y + dh * .7)], door, body, flat=True))
        panels.append(Panel([(0, foot), (dw / 2, foot), (dw / 2, y + dh * .7), (0, y + dh)],
                            shade(door, .82), body, flat=True))
        ww = w * .62
        for side in (-1, 1):
            tw, x = t + (.34 if side < 0 else .44), side * w / 2
            quad = [(x, y), (x + side * ww, y), (x + side * ww, y + h), (x, y + h)]
            wing = Panel(quad, wall, body, (x, y), (side, 0),
                         shot.fold(FOLDED, WING, moves((tw, tw + .62), closing(1))))
            xm, half = x + side * ww / 2, ww * .16
            panels += [wing, *creased(quad, wing, wall, (.97, 1.03)),
                       Panel([(xm - half, y + h * .25), (xm + half, y + h * .25), (xm + half, y + h * .6),
                              (xm, y + h * .75), (xm - half, y + h * .6)], shade(door, .93), wing, flat=True)]
        tr, eave, lip = t + .62, y + h, w * .62
        top = tiers[q + 1][0] / 2 if q + 1 < len(tiers) else 0
        quad = [(-lip, eave - rh * .18), (lip, eave - rh * .18), (top, eave + rh), (-top, eave + rh)]
        cap = Panel(quad, roof, body, (0, eave), (0, 1),
                    shot.fold(FOLDED, ROOF, moves((tr, tr + .6), closing(0))))
        for side in (-1, 1):
            x = side * lip
            leaf = Panel([(x, eave - rh * .18), (x + side * ww * .95, eave - rh * .02), (side * top, eave + rh)],
                         roof, cap, (x, eave - rh * .18), unit([side * rh * 1.18, lip - top, 0])[:2],
                         shot.fold(FOLDED, LEAF, moves((tr + .08, tr + .6), closing(0, .04))))
            leaf.tab = True
            panels.append(leaf)
        panels += [cap, *creased(quad, cap, roof, (1.0, 1.07))]
        parent, y = body, eave + rh * .8
    finish(shot, name, panels, at, number(d, 'drift', name, 22), t0, out,
           t0 + (len(tiers) - 1) * TIER_GAP + 1.22)


def tree(shot: Shot, name: str, d: Dict[str, Any]) -> None:
    at, h, t0 = numbers(d, 'at', 2, name), number(d, 'h', name), number(d, 'in', name)
    out = number(d, 'out', name) if 'out' in d else None
    leafy = color(d, 'color', '#5f9a5b', name)
    trunk = Panel([(-h * .03, 0), (h * .03, 0), (h * .03, h * .2), (-h * .03, h * .2)], '#8a5a45', None,
                  (0, 0), (0, 1), shot.fold(EDGE_ON, 0, moves(
                      (t0, t0 + .6), None if out is None else (out + .3, out + .75))))
    panels = [trunk]
    for i in range(3):
        y, w = h * (.14 + .26 * i), h * .3 * (1 - .25 * i)
        shut = None if out is None else (out + .05 * (2 - i), out + .4 + .05 * (2 - i))
        for side in (-1, 1):
            a = t0 + .3 + .1 * i + (.08 if side > 0 else 0)
            panels.append(Panel([(0, y), (side * w, y), (0, y + h * .36)], leafy, trunk, (0, y), (side, 0),
                                shot.fold(FOLDED, TREE, moves((a, a + .5), shut)), 1 if side < 0 else .93))
    finish(shot, name, panels, at, number(d, 'drift', name, 26), t0, out, t0 + 1.08)


def pleats(shot: Shot, at: Vec, widths: List[float], top: List[float], bottom: List[float],
           paint: str, fold: Fold, jitter: float) -> List[Any]:
    """An accordion strip: folds alternate, so the facets catch the light in turn."""
    n = len(widths)
    waist = [shot.random.uniform(.35, .62) for _ in range(n + 1)]
    tones = [[1 + shot.random.uniform(-jitter, jitter) for _ in range(4)] for _ in range(n)]
    angle, times = fold

    def corner(t: float, j: int, level: int) -> Vec:
        a = math.radians(angle(t))
        x = (sum(widths[:j]) - sum(widths) / 2) * math.cos(a)
        z = widths[min(j, n - 1)] * math.sin(a) if j % 2 else 0
        return project([x, [bottom[j], bottom[j] + (top[j] - bottom[j]) * waist[j], top[j]][level], z], at, shot.camera)

    def tint(t: float, i: int, k: float) -> str:
        a = math.radians(angle(t))
        return shade(paint, k * lit(unit([math.sin(a) * (1 if i % 2 else -1), .15, math.cos(a)])))

    items = []
    for i in range(n):
        triangles = [((i, 0), (i + 1, 0), (i + 1, 1)), ((i, 0), (i + 1, 1), (i, 1)),
                     ((i, 1), (i + 1, 1), (i, 2)), ((i + 1, 1), (i + 1, 2), (i, 2))]
        for tri, k in zip(triangles, tones[i]):
            items.append(facet(lambda t, tri=tri: [corner(t, j, level) for j, level in tri],
                               lambda t, i=i, k=k: tint(t, i, k), times))
    return items


def hills(shot: Shot, name: str, d: Dict[str, Any]) -> None:
    height, t0, n = number(d, 'height', name), number(d, 'in', name, 0), 18
    peaks = d.get('peaks', [[.12, 1, .13], [.42, .55, .1], [.8, 1.1, .15]])
    if not isinstance(peaks, list):
        raise InputError('%s needs `peaks` as a list of [place, height, width]' % name)
    peaks = [numbers({'peaks': p}, 'peaks', 3, name) for p in peaks]
    if any(p[2] <= 0 for p in peaks):
        raise InputError('%s has a peak with no width' % name)
    top = [height * (.47 + sum(h * math.exp(-((i / n - c) / w) ** 2) for c, h, w in peaks))
           + shot.random.uniform(-10, 10) + (10 if i % 2 else 0) for i in range(n + 1)]
    fold = shot.fold(84, 28, [(t0, t0 + 1.5, 1)])
    shot.fit(name, fold[1])
    shot.layer(name, pleats(shot, [shot.w / 2, number(d, 'y', name)], [shot.w * 1.35 / n] * n, top,
                            [0] * (n + 1), color(d, 'color', '#e9a07c', name),
                            fold, .07), number(d, 'drift', name, 10))


def cloud(shot: Shot, name: str, d: Dict[str, Any]) -> None:
    at, (w, h), t0, n = numbers(d, 'at', 2, name), numbers(d, 'size', 2, name), number(d, 'in', name, 0), 8
    top = [h * math.sin(math.pi * (i + .35) / (n + .7)) ** .7 * (1 if i % 2 else .82) for i in range(n + 1)]
    bottom = [-h * .22 * math.sin(math.pi * i / n) for i in range(n + 1)]
    fold = shot.fold(80, 28, [(t0, t0 + 1.1, 1)])
    shot.fit(name, fold[1])
    shot.layer(name, pleats(shot, at, [w / n] * n, top, bottom, color(d, 'color', '#fff1df', name),
                            fold, .03), number(d, 'drift', name, -22))


def sun(shot: Shot, name: str, d: Dict[str, Any]) -> None:
    at, r, t0, n = numbers(d, 'at', 2, name), number(d, 'r', name), number(d, 'in', name, 0), 32
    paint = color(d, 'color', '#ffc84f', name)
    opened, times = shot.fold(.03, 1, [(t0, t0 + 1.5, 1)])
    shot.fit(name, times)

    def wedge(t: float, i: int) -> List[Vec]:
        rim = []
        for j in (i, i + 1):
            a = -math.pi / 2 + 2 * math.pi * j / n * opened(t)
            k = r * (.93 if j % 2 else 1)
            rim.append([round(at[0] + k * math.cos(a), 1), round(at[1] + k * math.sin(a), 1)])
        return [at, *rim]

    items = []
    for i in range(n):
        tint = shade(paint, (1.1 if i % 2 else .93) + .04 * math.cos(2 * math.pi * (i + .5) / n))
        items.append(facet(lambda t, i=i: wedge(t, i), lambda t, tint=tint: tint, times))
    shot.layer(name, items, number(d, 'drift', name, 4))


def ground(shot: Shot, name: str, d: Dict[str, Any]) -> None:
    """A creased sheet, there from the first frame."""
    y, paint, n = number(d, 'y', name), color(d, 'color', '#7fa556', name), 12
    if y >= shot.h:
        raise InputError('%s starts below the frame' % name)
    deep = shot.h + 15 - y
    rows = []
    for j, k in enumerate((0, .21, .49, 1)):
        rows.append([[round(-40 + (shot.w + 80) * i / n + (shot.random.uniform(-.35, .35) * shot.w / n * (0 < i < n)), 1),
                      round(y + deep * k + (shot.random.uniform(-9, 9) if j < 3 else 0), 1)] for i in range(n + 1)])
    items = []
    for j in range(3):
        for i in range(n):
            for tri in quads([rows[j][i], rows[j][i + 1], rows[j + 1][i + 1], rows[j + 1][i]]):
                tint = shade(paint, (1.12 - .09 * j) * shot.random.uniform(.92, 1.07))
                items.append(facet(lambda t, tri=tri: tri, lambda t, tint=tint: tint, set()))
    shot.layer(name, items)


KINDS = {'building': building, 'tree': tree, 'hills': hills, 'cloud': cloud, 'sun': sun, 'ground': ground}


def origami(spec: Any) -> Dict[str, Any]:
    if not isinstance(spec, dict) or not isinstance(spec.get('pieces'), list) or not spec['pieces']:
        raise InputError('the input needs `pieces`, listed back to front')
    shot = Shot(spec)
    sky = spec.get('sky', ['#f28f6b', '#f9bd83', '#fde3b4'])
    if not isinstance(sky, list) or len(sky) != 3:
        raise InputError('`sky` needs three colours, top to horizon')
    sky = [color({'sky': c}, 'sky', '', 'the input') for c in sky]
    for i, piece in enumerate(spec['pieces']):
        kind = piece.get('kind') if isinstance(piece, dict) else None
        if not isinstance(kind, str) or kind not in KINDS:
            raise InputError('piece %d needs a `kind`: %s' % (i + 1, ', '.join(KINDS)))
        name = str(piece.get('id', '%s-%d' % (kind, i + 1)))
        if number(piece, 'in', name, 0) < 0:
            raise InputError('%s starts before the shot' % name)
        try:
            KINDS[kind](shot, name, piece)
        except PieceError as e:
            raise InputError('%s %s' % (name, e)) from None
    backdrop = {
        'id': SKY, 'start': 0, 'duration': shot.duration,
        'transform': {'position': [0, 0], 'anchor': [0, 0]},
        'content': {'kind': 'shape', 'items': [
            {'type': 'rect', 'position': [shot.w / 2, shot.h / 2], 'size': [shot.w + 120, shot.h + 40]},
            {'type': 'gradientFill', 'gradientType': 'linear', 'startPoint': [shot.w / 2, 0],
             'endPoint': [shot.w / 2, shot.h * .72],
             'colorStops': [{'offset': o, 'color': c} for o, c in zip((0, .55, 1), sky)]}]},
    }
    return {'version': '1.0', 'composition': {'width': shot.w, 'height': shot.h, 'fps': shot.fps,
                                              'duration': shot.duration, 'background': sky[1]},
            'assets': [], 'layers': [backdrop, *shot.layers]}


def main() -> int:
    try:
        if len(sys.argv) > 1:
            with open(sys.argv[1], encoding='utf-8') as f:
                spec = json.load(f)
        else:
            spec = json.load(sys.stdin)
        print(json.dumps(origami(spec), separators=(',', ':')))
    except (InputError, OSError, ValueError) as e:
        print('origami: %s' % e, file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
