#!/usr/bin/env python3
"""
Fit a recreated scene to a recast reel's speaking take: build the timing map from the reference's
clock to the scene's, apply it to the scene's layers, and give the checks their mapped times.

    python3 scripts/retime_map.py map anchors.json > map.json
    python3 scripts/retime_map.py apply map.json scene.json --keep take --pair take:take_matte \\
        --soundtrack ref_audio > retimed.json
    python3 scripts/retime_map.py samples map.json --times 0.5,3.2,7.9

`map` reads `{reference: {duration, boundaries?}, take: {duration}, lines: [{ref: [s, e],
take: [s, e]}], cues?: [{id, ref, take, layers?}]}`. `lines` pairs each spoken line of the
reference with the same line in the cut take (pauses already tightened), in script order; a cue is
the moment a graphic lands on a word, read off both transcripts. Take times are the cut take's own.
The scene keeps the reference's silent intro and outro at their own length, so the first line
starts in the scene where it starts in the reference, and the take follows from there. It prints
`{breakpoints: [[ref, scene], ...], direct: [...], sceneDuration, notes}`: the map is piecewise
linear and strictly increasing. A cue that would make it run backwards (a translated line whose
words come in another order) never bends the map: it becomes a `direct` schedule that `apply` moves
its `layers` to rigidly. Every planned scene boundary is a breakpoint, so no piece spans one.

`apply` maps each layer's start and end and takes its duration from the mapped ends. A keyframe
goes to reference time, through the map, and back to the layer's clock (`timeMode: "layer"` counts
from the layer's start; otherwise keys are scene time). A key segment that spans a breakpoint is
split there by a key with the value it reached, its easing split so the curve is unchanged. A media
layer keeps its source window: it is cut at every breakpoint inside it, and each piece plays at the
speed that fits its source span to its mapped span. `--keep` names a layer already on the scene's
clock (the take), which is left as it is; `--pair TAKE:MATTE` gives the matte layer the take's
start, duration, trim and speed. `--soundtrack` names a reference audio layer: it is cut at the
breakpoints in reference time and each piece placed at its mapped start at its own speed, cut short
where the scene's piece is shorter. A layer whose mapped length falls under one frame is kept one
frame long and named in `notes`.

`samples` maps reference times for the motion and appearance checks, grouped by map piece:
`[{piece, ref: [s, e], scene: [s, e], times: [{ref, scene}]}]`. Run each check per piece.

Input it cannot use exits 2 with one line on stderr. Python 3.9 or later, the standard library
only, offline.
"""
from __future__ import annotations

import argparse
import copy
import json
import math
import sys
from typing import Any, Dict, List, Optional, Sequence, Tuple

Json = Dict[str, Any]
EPS = 1e-6
FRAME = 1 / 30
NAMED = {'ease': (0.25, 0.1, 0.25, 1.0), 'ease_in': (0.42, 0.0, 1.0, 1.0),
         'ease_out': (0.0, 0.0, 0.58, 1.0), 'ease_in_out': (0.42, 0.0, 0.58, 1.0)}


def num(v: Any, where: str) -> float:
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        raise ValueError(f'{where} is not a number')
    return float(v)


def r(t: float) -> float:
    return round(t, 4)


# --- The map ---------------------------------------------------------------------------------


def build(spec: Json) -> Json:
    fps = num(spec.get('fps', 30), 'fps')
    if fps <= 0:
        raise ValueError('fps must be positive')
    frame = 1 / fps
    ref = spec.get('reference') or {}
    ref_dur = num(ref.get('duration'), 'reference duration')
    take_dur = num((spec.get('take') or {}).get('duration'), 'take duration')
    lines = spec.get('lines') or []
    if not lines:
        raise ValueError('lines is empty: the map needs the spoken lines of both clocks')
    pairs = []
    for i, line in enumerate(lines):
        (rs, re), (ts, te) = ([num(x, f'lines[{i}] {k}') for x in line.get(k) or [None, None]] for k in ('ref', 'take'))
        if re <= rs or te <= ts:
            raise ValueError(f'lines[{i}] ends before it starts')
        if pairs and (rs < pairs[-1][0] - EPS or ts < pairs[-1][1] - EPS):
            raise ValueError('the lines are not in the same order on both clocks')
        pairs += [(rs, ts), (re, te)]
    intro, outro = pairs[0][0], ref_dur - pairs[-1][0]
    if intro < 0 or outro < 0 or pairs[-1][1] > take_dur + EPS:
        raise ValueError('a line falls outside its clip')
    shift = intro - pairs[0][1]
    scene_dur = pairs[-1][1] + shift + outro
    points = [(0.0, 0.0)] + [(a, b + shift) for a, b in pairs] + [(ref_dur, scene_dur)]
    points = sorted(set(points))
    if any(b1 < b0 for (_, b0), (_, b1) in zip(points, points[1:])):
        raise ValueError('the lines are not in the same order on both clocks')
    notes = []
    kept: List[Tuple[float, float]] = [points[0]]
    for a, b in points[1:]:
        da, db = a - kept[-1][0], b - kept[-1][1]
        if da < EPS and db < EPS:
            continue
        if db < frame and da > db and da > 0:
            # A pause cut out of the take: it keeps one frame, so the map still runs forwards.
            notes.append(f'the pause at {r(kept[-1][0])}-{r(a)} s of the reference has no time in the take: '
                         'a layer inside it is kept one frame long')
            b = kept[-1][1] + frame
        elif da < EPS:
            # One reference instant opens a pause in the take: what is on screen then holds through it.
            a = kept[-1][0] + 0.001
        if b <= kept[-1][1]:
            b = math.nextafter(kept[-1][1], math.inf)
        kept.append((a, b))
    if kept[-1][0] != ref_dur:
        raise ValueError('the lines run past the reference')
    if len(kept) < 2 or kept[-2][1] >= kept[-1][1]:
        raise ValueError('the take leaves the scene no length')
    direct = []
    accepted = []
    for i, cue in enumerate(spec.get('cues') or []):
        a, b = num(cue.get('ref'), f'cues[{i}] ref'), num(cue.get('take'), f'cues[{i}] take') + shift
        j = next((k for k, p in enumerate(kept) if p[0] >= a - EPS), len(kept))
        if j < len(kept) and abs(kept[j][0] - a) < EPS:
            if abs(kept[j][1] - b) > EPS:
                direct.append(dict(cue, ref=a, scene=b))
            elif cue.get('layers'):
                accepted.append({'ref': a, 'scene': b, 'layers': cue['layers']})
            continue
        lo, hi = kept[j - 1] if j else None, kept[j] if j < len(kept) else None
        if lo and hi and lo[1] + EPS < b < hi[1] - EPS:
            kept.insert(j, (a, b))
            if cue.get('layers'):
                accepted.append({'ref': a, 'scene': b, 'layers': cue['layers']})
        else:
            direct.append(dict(cue, ref=a, scene=b))
    for i, raw in enumerate(ref.get('boundaries') or []):
        a = num(raw, f'reference boundaries[{i}]')
        if 0 < a < ref_dur and all(abs(a - p[0]) > EPS for p in kept):
            kept.append((a, forward(kept, a)))
            kept.sort()
    out = [[a, b] for a, b in kept]
    return {'breakpoints': out, 'direct': direct, 'accepted': accepted, 'sceneDuration': out[-1][1], 'fps': fps, 'notes': notes}


def points_of(m: Json) -> List[Tuple[float, float]]:
    pts = [(num(p[0], 'breakpoint'), num(p[1], 'breakpoint')) for p in m.get('breakpoints') or []]
    if len(pts) < 2 or any(b[0] <= a[0] or b[1] <= a[1] for a, b in zip(pts, pts[1:])):
        raise ValueError('the map needs two or more strictly increasing breakpoints')
    return pts


def forward(pts: Sequence[Tuple[float, float]], t: float) -> float:
    """Scene time of reference time `t`; slope 1 past either end."""
    if t <= pts[0][0]:
        return pts[0][1] + t - pts[0][0]
    for (a0, b0), (a1, b1) in zip(pts, pts[1:]):
        if t <= a1:
            return b0 + (t - a0) * (b1 - b0) / (a1 - a0)
    return pts[-1][1] + t - pts[-1][0]


# --- Keyframes -------------------------------------------------------------------------------


def bezier(easing: Any) -> Optional[Tuple[float, float, float, float]]:
    if isinstance(easing, str):
        return NAMED.get(easing)
    if isinstance(easing, dict) and easing.get('kind') == 'cubic_bezier':
        c = easing.get('control') or []
        if len(c) == 4:
            return tuple(num(x, 'easing control') for x in c)  # type: ignore[return-value]
    return None


def split_easing(easing: Any, f: float) -> Tuple[float, Any, Any]:
    """Progress at time fraction `f`, and the easings of the two halves, so the curve is unchanged."""
    if easing is None or easing == 'linear':
        return f, easing, easing
    if easing == 'step':
        return 0.0, 'step', 'step'
    c = bezier(easing)
    if c is None:
        raise ValueError(f'unknown easing {json.dumps(easing)} on a key segment the map splits')
    p = [(0.0, 0.0), (c[0], c[1]), (c[2], c[3]), (1.0, 1.0)]

    def at(s: float, k: int) -> float:
        u = 1 - s
        return u ** 3 * p[0][k] + 3 * u * u * s * p[1][k] + 3 * u * s * s * p[2][k] + s ** 3 * p[3][k]

    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if at(mid, 0) < f else (lo, mid)
    s = (lo + hi) / 2
    lerp = lambda a, b: (a[0] + (b[0] - a[0]) * s, a[1] + (b[1] - a[1]) * s)  # noqa: E731
    p01, p12, p23 = lerp(p[0], p[1]), lerp(p[1], p[2]), lerp(p[2], p[3])
    q0, q1 = lerp(p01, p12), lerp(p12, p23)
    m = lerp(q0, q1)

    def unit(a, b, c0, c1) -> Any:
        dx, dy = c1[0] - a[0], c1[1] - a[1]
        if dx < EPS or abs(dy) < EPS:
            return 'linear'
        return {'kind': 'cubic_bezier', 'control': [round((b[0] - a[0]) / dx, 6), round((b[1] - a[1]) / dy, 6),
                                                   round((c0[0] - a[0]) / dx, 6), round((c0[1] - a[1]) / dy, 6)]}

    return m[1], unit(p[0], p01, q0, m), unit(m, q1, p23, p[3])


def mix(v0: Any, v1: Any, y: float) -> Any:
    if isinstance(v0, (int, float)) and isinstance(v1, (int, float)) and not isinstance(v0, bool):
        return round(v0 + (v1 - v0) * y, 6)
    if isinstance(v0, list) and isinstance(v1, list) and len(v0) == len(v1):
        return [mix(a, b, y) for a, b in zip(v0, v1)]
    return copy.deepcopy(v0 if y < 1 else v1)


def split_track(keys: List[Json], cuts: Sequence[float]) -> List[Json]:
    """`keys` (times on one clock) with a key added at each cut a segment spans."""
    out = [copy.deepcopy(keys[0])]
    for a, b in zip(keys, keys[1:]):
        t0, t1 = num(a.get('time'), 'key time'), num(b.get('time'), 'key time')
        inner = [c for c in cuts if t0 + EPS < c < t1 - EPS]
        ease, start, v0 = a.get('easing'), t0, a.get('value')
        for c in inner:
            if 'outTangent' in a or 'inTangent' in b:
                raise ValueError('spatial tangents on a split key segment')
            fraction = (c - start) / (t1 - start)
            if isinstance(ease, list):
                if not isinstance(v0, list) or len(ease) != len(v0):
                    raise ValueError('per-component easing does not match value')
                splits = [split_easing(e, fraction) for e in ease]
                v = [mix(x, z, part[0]) for x, z, part in zip(v0, b['value'], splits)]
                left, right = [part[1] for part in splits], [part[2] for part in splits]
            else:
                y, left, right = split_easing(ease, fraction)
                v = mix(v0, b.get('value'), y)
            if left is not None:
                out[-1]['easing'] = left
            elif 'easing' in out[-1]:
                del out[-1]['easing']
            out.append({'time': c, 'value': v, **({'easing': right} if right is not None else {})})
            ease, start, v0 = right, c, v
        out.append(copy.deepcopy(b))
    return out


def tracks(node: Any):
    """Every keyframe list under a layer, its own content layers left out."""
    if isinstance(node, dict):
        for k, v in node.items():
            if k == 'keyframes' and isinstance(v, list) and v and all(isinstance(x, dict) for x in v):
                yield node
            elif k != 'layers':
                yield from tracks(v)
    elif isinstance(node, list):
        for v in node:
            yield from tracks(v)


def layer_tracks(layer: Json):
    body = {k: v for k, v in layer.items() if k != 'mask'}
    for holder in tracks(body):
        yield holder, layer.get('timeMode')
    mask = layer.get('mask') or {}
    for key, value in mask.items():
        for holder in tracks(value):
            yield holder, 'layer' if key == 'clip' else layer.get('timeMode')


# --- Layers ----------------------------------------------------------------------------------


def window(layer: Json, where: str, comp_end: Optional[float] = None) -> Tuple[float, float]:
    start = num(layer.get('start', 0), f'{where} start')
    duration = layer.get('duration')
    if duration is None:
        content = layer.get('content') or {}
        trim = content.get('trim') or {}
        if 'out' in trim:
            speed = abs(num(content.get('speed', 1), 'speed'))
            if not speed:
                raise ValueError(f'{where} frozen media needs a duration')
            duration = (num(trim['out'], 'trim out') - num(trim.get('in', 0), 'trim in')) / speed
        elif comp_end is not None:
            duration = comp_end - start
    return start, start + num(duration, f'{where} duration')


def retime_keys(layer: Json, pts, s0: float, s1: float, cuts: Sequence[float]) -> None:
    for holder, default_mode in layer_tracks(layer):
        own = holder.get('timeMode', default_mode) == 'layer'
        if holder.get('by'):
            continue
        keys = sorted(holder['keyframes'], key=lambda k: num(k.get('time'), 'key time'))
        on_ref = [dict(k, time=k['time'] + s0 if own else k['time']) for k in keys]
        split = split_track(on_ref, cuts)
        holder['keyframes'] = [dict(k, time=r(forward(pts, k['time']) - (s1 if own else 0))) for k in split]


def is_media(layer: Json, assets: Any = None) -> bool:
    c = layer.get('content') or {}
    if c.get('kind') == 'audio':
        return True
    if c.get('kind') != 'media':
        return False
    asset = (assets or {}).get(c.get('assetId'), {}) if isinstance(assets, dict) else {}
    return asset.get('type') not in ('image', 'svg') and c.get('assetType') not in ('image', 'svg')


def apply(m: Json, scene: Json, keep: Sequence[str], pairs: Sequence[Tuple[str, str]], soundtrack: Sequence[str]) -> Json:
    pts = points_of(m)
    cuts = [a for a, _ in pts[1:-1]]
    direct = {}
    for d in m.get('direct') or []:
        for lid in d.get('layers') or []:
            direct.setdefault(lid, []).append(d)
    notes: List[str] = list(m.get('notes') or [])
    out = copy.deepcopy(scene)
    composition = out.get('composition') or {}
    fps = num(composition.get('fps', m.get('fps', 30)), 'composition fps')
    if fps <= 0:
        raise ValueError('composition fps must be positive')
    frame = 1 / fps
    comp_end = composition.get('duration', out.get('duration'))
    if comp_end is not None:
        comp_end = num(comp_end, 'composition duration')
    layers = out.get('layers')
    if not isinstance(layers, list):
        raise ValueError('the scene has no layers list')
    ids = {l.get('id') for l in layers}
    inline = {}
    for layer in layers:
        clip = (layer.get('mask') or {}).get('clip') or {}
        if clip.get('id'):
            inline[clip['id']] = clip
    for name in [*keep, *soundtrack, *(x for p in pairs for x in p)]:
        if name not in ids and name not in inline:
            raise ValueError(f'no layer "{name}" in the scene')
    assets = out.get('assets') or {}
    placed: List[Json] = []
    placed_by_original: Dict[str, List[Json]] = {}
    for i, layer in enumerate(layers):
        lid, where = layer.get('id'), f'layers[{i}]'
        if lid in keep or lid in {mt for _, mt in pairs}:
            if lid in keep:
                a, b = window(layer, f'layer "{lid}"', comp_end)
                if b <= a:
                    raise ValueError(f'layer "{lid}" has non-positive duration')
            placed.append(layer)
            placed_by_original[lid] = [layer]
            continue
        s0, e0 = window(layer, where, comp_end)
        if e0 <= s0:
            raise ValueError(f'layer "{lid}" has non-positive duration')
        content = layer.get('content') or {}
        nested = content.get('kind') in ('track', 'composition', 'scene_ref')
        if lid in direct:
            local = direct[lid] + [d for d in m.get('accepted', []) if lid in d.get('layers', [])]
            if len(local) > 1:
                cues = sorted((num(d['ref'], 'direct ref'), num(d['scene'], 'direct scene')) for d in local)
                if any(b[0] <= a[0] or b[1] <= a[1] for a, b in zip(cues, cues[1:])):
                    raise ValueError(f'layer "{lid}" has conflicting direct cues')
                if is_media(layer, assets):
                    raise ValueError(f'layer "{lid}" has multiple direct cues on media')
                if nested and any(abs(forward(cues, t) - forward(cues, s0) - (t - s0)) > EPS
                                  for t in [*(a for a, _ in cues if s0 < a < e0), e0]):
                    raise ValueError(f'layer "{lid}" has nested timing in {content.get("kind")}')
                placed.append(fit(layer, cues, s0, e0, [a for a, _ in cues if s0 < a < e0], notes, frame))
                placed_by_original[lid] = [placed[-1]]
                continue
            d = direct[lid][0]
            shift = num(d['scene'], 'direct scene') - num(d['ref'], 'direct ref')
            layer['start'] = s0 + shift
            for holder, default_mode in layer_tracks(layer):
                if holder.get('timeMode', default_mode) != 'layer' and not holder.get('by'):
                    holder['keyframes'] = [dict(k, time=k['time'] + shift) for k in holder['keyframes']]
            placed.append(layer)
            placed_by_original[lid] = [layer]
            continue
        inner = [c for c in cuts if s0 + EPS < c < e0 - EPS]
        if nested and any(
                abs(forward(pts, t) - forward(pts, s0) - (t - s0)) > EPS
                for t in [*inner, e0]):
            raise ValueError(f'layer "{lid}" has nested timing in {content.get("kind")}')
        if inner and is_media(layer, assets) and any(x.get('parentId') == lid for x in layers):
            raise ValueError(f'layer "{lid}" has children with parentId and split media')
        if lid in soundtrack:
            made = soundtrack_pieces(layer, pts, [s0, *inner, e0], notes)
        elif is_media(layer, assets):
            made = media_pieces(layer, pts, [s0, *inner, e0], notes, frame)
        else:
            made = [fit(layer, pts, s0, e0, inner, notes, frame)]
        placed += made
        placed_by_original[lid] = made
    by_id = {l.get('id'): l for l in placed}
    for take, matte in pairs:
        take_pieces = placed_by_original.get(take, [by_id[take]])
        targets = [(t, (t.get('mask') or {}).get('clip')) for t in take_pieces
                   if ((t.get('mask') or {}).get('clip') or {}).get('id') == matte]
        if matte not in inline:
            if len(take_pieces) != 1:
                raise ValueError(f'layer "{take}" has split media with a separate matte')
            targets = [(take_pieces[0], by_id[matte])]
        elif len(targets) != len(take_pieces):
            raise ValueError(f'layer "{take}" does not own mask clip "{matte}"')
        for t, mt in targets:
            pair_matte(t, mt, take, matte not in inline, comp_end)
    out['layers'] = placed
    if 'composition' in out:
        out['composition']['duration'] = num(m.get('sceneDuration'), 'sceneDuration')
    if 'duration' in out:
        out['duration'] = num(m.get('sceneDuration'), 'sceneDuration')
    return {'scene': out, 'notes': notes}


def pair_matte(t: Json, mt: Json, take: str, separate: bool, comp_end: Optional[float]) -> None:
    if separate:
        mt['start'], mt['duration'] = window(t, take, comp_end)[0], window(t, take, comp_end)[1] - window(t, take, comp_end)[0]
    tc = t.get('content') or {}
    mc = mt.setdefault('content', {})
    if mc.get('kind') == 'composition':
        def mask_media(node):
            if isinstance(node, dict):
                if node.get('kind') == 'media':
                    yield node
                for value in node.values():
                    yield from mask_media(value)
            elif isinstance(node, list):
                for value in node:
                    yield from mask_media(value)
        candidates = list(mask_media(mc))
        if len(candidates) != 1:
            raise ValueError(f'layer "{take}" has ambiguous mask clip media')
        duration = window(t, take, comp_end)[1] - window(t, take, comp_end)[0]
        mc['duration'] = duration
        for child in mc.get('layers', []):
            if child.get('content') is candidates[0]:
                child['start'], child['duration'] = 0, duration
        mc = candidates[0]
    for k in ('trim', 'speed'):
        if k in tc:
            mc[k] = copy.deepcopy(tc[k])
        else:
            mc.pop(k, None)

def fit(layer: Json, pts, s0: float, e0: float, inner: Sequence[float], notes: List[str], frame: float = FRAME) -> Json:
    s1, e1 = forward(pts, s0), forward(pts, e0)
    if e0 - s0 > EPS and e1 - s1 < frame:
        notes.append(f'layer "{layer.get("id")}" maps to {r(e1 - s1)} s: kept one frame long')
        e1 = math.nextafter(s1 + frame, math.inf)
    try:
        retime_keys(layer, pts, s0, s1, inner)
    except ValueError as err:
        raise ValueError(f'layer "{layer.get("id")}": {err}') from None
    layer['start'], layer['duration'] = s1, e1 - s1
    return layer


def media_pieces(layer: Json, pts, edges: Sequence[float], notes: List[str], frame: float) -> List[Json]:
    c = layer['content']
    speed = num(c.get('speed', 1), 'speed')
    if speed == 0:
        raise ValueError(f'layer "{layer.get("id")}" has frozen media')
    trim = c.get('trim') or {}
    low = num(trim.get('in', 0), 'trim in')
    high = num(trim.get('out', low + (edges[-1] - edges[0]) * abs(speed)), 'trim out')
    if c.get('loop') or (edges[-1] - edges[0]) * abs(speed) > high - low + EPS:
        raise ValueError(f'layer "{layer.get("id")}" has loop or hold beyond trim')
    src = high if speed < 0 else low
    edges = list(edges)
    for j in range(len(edges) - 2, 0, -1):
        left = (forward(pts, edges[j]) - forward(pts, edges[j - 1])) / (edges[j] - edges[j - 1])
        right = (forward(pts, edges[j + 1]) - forward(pts, edges[j])) / (edges[j + 1] - edges[j])
        if abs(left - right) < EPS and (forward(pts, edges[j + 1]) - forward(pts, edges[j]) < frame - EPS or forward(pts, edges[j]) - forward(pts, edges[j - 1]) < frame - EPS):
            edges.pop(j)
    s0, pieces = edges[0], []
    for k, (a, b) in enumerate(zip(edges, edges[1:])):
        piece = copy.deepcopy(layer)
        piece['id'] = layer.get('id') if k == 0 else f'{layer.get("id")}~{k}'
        piece['start'], piece['duration'] = a, b - a
        for holder, default_mode in layer_tracks(piece):
            own = holder.get('timeMode', default_mode) == 'layer'
            keys = holder['keyframes']
            if holder.get('by'):
                continue
            t0, t1 = (a - s0, b - s0) if own else (a, b)
            try:
                holder['keyframes'] = window_keys(keys, t0, t1)
            except ValueError as err:
                raise ValueError(f'layer "{layer.get("id")}": {err}') from None
            if not own:
                for key in holder['keyframes']:
                    key['time'] += a
        x, y = src + (a - s0) * speed, src + (b - s0) * speed
        piece['content']['trim'] = {'in': min(x, y), 'out': max(x, y)}
        piece = fit(piece, pts, a, b, [], notes, 0)
        piece['content']['speed'] = speed * (b - a) / piece['duration']
        pieces.append(piece)
    return pieces


def window_keys(keys: List[Json], t0: float, t1: float) -> List[Json]:
    """Layer-clock keys cut to [t0, t1] and counted from t0; the ends carry the values reached."""
    keys = split_track(sorted(keys, key=lambda k: k['time']), [t0, t1])
    inside = [dict(k, time=k['time'] - t0) for k in keys if t0 - EPS <= k['time'] <= t1 + EPS]
    return inside or [dict(keys[-1] if keys[-1]['time'] < t0 else keys[0], time=0.0)]


def soundtrack_pieces(layer: Json, pts, edges: Sequence[float], notes: List[str]) -> List[Json]:
    c = layer.get('content') or {}
    speed, src = num(c.get('speed', 1), 'speed'), num((c.get('trim') or {}).get('in', 0), 'trim in')
    s0, pieces = edges[0], []
    trim = c.get('trim') or {}
    if speed <= 0 or (trim.get('out') is not None and src + (edges[-1] - s0) * speed > num(trim['out'], 'trim out') + EPS):
        raise ValueError(f'layer "{layer.get("id")}" has unsupported soundtrack speed or hold beyond trim')
    for k, (a, b) in enumerate(zip(edges, edges[1:])):
        s1, e1 = forward(pts, a), forward(pts, b)
        length = min(b - a, e1 - s1)
        if length < EPS:
            continue
        if e1 - s1 > b - a + EPS:
            notes.append(f'soundtrack "{layer.get("id")}" leaves {r(e1 - s1 - (b - a))} s of silence after {r(s1 + length)} s')
        piece = copy.deepcopy(layer)
        piece['id'] = layer.get('id') if k == 0 else f'{layer.get("id")}~{k}'
        piece['start'], piece['duration'] = s1, length
        for holder, default_mode in layer_tracks(piece):
            if not holder.get('by'):
                own = holder.get('timeMode', default_mode) == 'layer'
                t0 = a - s0 if own else a
                holder['keyframes'] = window_keys(holder['keyframes'], t0, t0 + length)
                if not own:
                    for key in holder['keyframes']:
                        key['time'] += s1
        piece.setdefault('content', {})['trim'] = {'in': src + (a - s0) * speed, 'out': src + (a - s0 + length) * speed}
        pieces.append(piece)
    return pieces


# --- Samples ---------------------------------------------------------------------------------


def samples(m: Json, times: Sequence[float]) -> List[Json]:
    pts = points_of(m)
    out = [{'piece': k, 'ref': [r(a[0]), r(b[0])], 'scene': [r(a[1]), r(b[1])], 'times': []}
           for k, (a, b) in enumerate(zip(pts, pts[1:]))]
    for t in sorted(times):
        k = next((k for k, (a, b) in enumerate(zip(pts, pts[1:])) if t < b[0]), len(out) - 1)
        entry = {'ref': r(t), 'scene': r(forward(pts, t))}
        # A direct cue moves only its own layers: name them with their scene time, apart from the
        # frame's time on the global map.
        moved = [{'layers': d.get('layers') or [], 'scene': r(d['scene'])} for d in m.get('direct') or []
                 if abs(d['ref'] - t) < EPS]
        if moved:
            entry['direct'] = moved
        out[k]['times'].append(entry)
    return [p for p in out if p['times']]


# --- CLI -------------------------------------------------------------------------------------


def load(path: str) -> Json:
    try:
        with open(path, encoding='utf-8') as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as err:
        raise ValueError(f'cannot read {path}: {err}') from None
    if not isinstance(data, dict):
        raise ValueError(f'{path} is not a JSON object')
    return data


def main(argv: Sequence[str]) -> int:
    p = argparse.ArgumentParser(prog='retime_map.py')
    sub = p.add_subparsers(dest='what', required=True)
    sub.add_parser('map').add_argument('anchors')
    a = sub.add_parser('apply')
    a.add_argument('map')
    a.add_argument('scene')
    a.add_argument('--keep', action='append', default=[])
    a.add_argument('--pair', action='append', default=[])
    a.add_argument('--soundtrack', action='append', default=[])
    s = sub.add_parser('samples')
    s.add_argument('map')
    s.add_argument('--times', required=True)
    args = p.parse_args(list(argv))
    try:
        if args.what == 'map':
            result: Any = build(load(args.anchors))
        elif args.what == 'apply':
            pairs = [tuple(x.split(':', 1)) for x in args.pair]
            if any(len(x) != 2 or not all(x) for x in pairs):
                raise ValueError('--pair takes TAKE:MATTE')
            result = apply(load(args.map), load(args.scene), args.keep, pairs, args.soundtrack)  # type: ignore[arg-type]
        else:
            try:
                times = [float(x) for x in args.times.split(',') if x.strip()]
            except ValueError:
                raise ValueError('--times takes seconds separated by commas') from None
            result = samples(load(args.map), times)
    except (ValueError, KeyError, TypeError) as err:
        print(f'retime_map: {err}', file=sys.stderr)
        return 2
    print(json.dumps(result))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
