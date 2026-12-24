#!/usr/bin/env python3
"""
Scene layers for effects whose geometry and timing are arithmetic: a label's arrow, an editing
timeline, chat bubbles and a checklist, each part on its own word.

    python3 scripts/effect_layers.py arrow --from 850,470 --to 705,680 --start 16.75 --until 19.5
    python3 scripts/effect_layers.py timeline --start 9 --length 4 --source 0,20 --asset v
    python3 scripts/effect_layers.py bubbles --theirs "6.2:Where are you?" --mine "8:Five minutes" --until 11
    python3 scripts/effect_layers.py checklist --title "Morning" --row "6.2,7.5:Wash" --row 9:Tone --until 14

Points and sizes are frame pixels, times are scene seconds, starts and ends land on whole frames of
`--fps`. Each prints one JSON list of layers to add to the scene as they are, after the video in the
list; `<command> --help` gives every option's unit and default. All but the arrow are one group
layer, so its `transform` moves or scales the whole effect. `--id` starts every layer id, so give
each instance in one scene its own (`arrow2`).

Input it cannot use exits 2 with one line on stderr. Python 3.9 or later, the standard library
only, offline.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
import unicodedata
from typing import Any, Dict, List, Sequence, Tuple

Point = Tuple[float, float]
Line = Tuple[float, str, bool]  # when it appears, its text, whether the user sent it
Row = Tuple[float, float, str]  # when it appears, when it is ticked, its text
EDGE = 0.3  # seconds a group takes to come in, and to leave
FLARE = 0.3  # seconds from a tile's orange flare to its charred hold
GLOW = 24  # the playhead's glow radius
OPENING = '（「『【《〈“‘([{'
CLOSING = '、。，．！？：；・）」』】》〉”’…ー～,.!?:;)]}%'  # never first on a line


def r(v: float) -> float:
    return round(v, 3)


def key(t: float, v: Any, easing: str = '') -> Dict[str, Any]:
    k: Dict[str, Any] = {'time': r(t), 'value': v}
    if easing:
        k['easing'] = easing
    return k


def group(ident: str, start: float, end: float, size: Point, at: Point, layers: List[Dict[str, Any]], **extra: Any) -> Dict[str, Any]:
    length = r(end - start)
    return {'id': ident, 'start': r(start), 'duration': length, 'timeMode': 'layer', 'transform': {'position': [r(at[0]), r(at[1])]},
            'content': {'kind': 'composition', 'fit': 'none', 'layers': layers,
                        'composition': {'width': math.ceil(size[0]), 'height': math.ceil(size[1]), 'duration': length}}, **extra}


def part(ident: str, start: float, end: float, at: Point, content: Dict[str, Any], **extra: Any) -> Dict[str, Any]:
    return {'id': ident, 'start': r(start), 'duration': r(end - start), 'timeMode': 'layer',
            'transform': {'position': [r(at[0]), r(at[1])]}, 'content': content, **extra}


def box(size: Point, color: str, roundness: float = 0) -> Dict[str, Any]:
    return {'kind': 'shape', 'items': [{'type': 'rect', 'size': [r(size[0]), r(size[1])], 'roundness': r(roundness)}, {'type': 'fill', 'color': color}]}


def words(text: str, size: float, color: str) -> Dict[str, Any]:
    return {'kind': 'text', 'text': text, 'font': {'family': 'default', 'size': r(size)}, 'color': color, 'alignment': 'left', 'lineHeight': r(size * 1.3)}


def text_width(text: str, size: float) -> float:
    def em(c: str) -> float:
        if unicodedata.east_asian_width(c) in 'WF':
            return 1.0
        return 0.3 if c in " .,:;!'|ijlt" else 0.7 if c.isupper() or c in 'mw@%' else 0.56
    return sum(em(c) for c in text) * size


def pieces(word: str) -> List[str]:
    """A word cut where a line may break: beside a wide character (Chinese, Japanese), its punctuation kept with it."""
    out: List[str] = []
    for c in word:
        last = out[-1][-1] if out else ''
        joins = c in CLOSING or unicodedata.category(c) in ('Mn', 'Cf', 'Sk') or (last and last in OPENING)
        if last and (joins or not any(unicodedata.east_asian_width(v) in 'WF' for v in (last, c))):
            out[-1] += c
        else:
            out.append(c)
    return out


def wrap(text: str, size: float, width: float) -> List[str]:
    lines: List[str] = []
    for word in text.split():
        for n, piece in enumerate([word] if text_width(word, size) <= width else pieces(word)):
            joined = (lines[-1] + ('' if n else ' ') if lines else '') + piece
            if lines and text_width(joined, size) <= width:
                lines[-1] = joined
            else:
                lines.append(piece)
    if not lines:
        raise ValueError('every line needs text')
    if max(text_width(line, size) for line in lines) > width:
        raise ValueError(f'a word in "{text}" is wider than its line; shorten it')
    return lines


def fade(length: float) -> Dict[str, Any]:
    return {'keyframes': [key(0, 1), key(length - EDGE, 1), key(length, 0)]}


def on_frames(layers: List[Dict[str, Any]], fps: float, origin: float = 0, base: float = 0) -> List[Dict[str, Any]]:
    """Every start and end on a whole frame of the scene, those inside a group included.

    origin is the group's start as asked for, base that start on its frame."""
    if fps <= 0:
        raise ValueError('--fps must be above 0')
    for layer in layers:
        asked = origin + layer['start']
        start, end = (round((asked + d) * fps) / fps for d in (0, layer['duration']))
        layer['start'], layer['duration'] = round(start - base, 6), round(end - start, 6)
        inner = layer['content'].get('composition')
        if inner:
            inner['duration'] = layer['duration']
            on_frames(layer['content']['layers'], fps, asked, start)
    return layers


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
             tiles: int = 0, color: str = '#FF6A00FF', ident: str = 'timeline', arrive: float = 0) -> List[Dict[str, Any]]:
    w, h = frame
    tiles = tiles or (6 if w <= h else 10)
    if r(length) <= 2 * EDGE + 0.5:
        raise ValueError(f'the timeline needs more than {2 * EDGE + 0.5} s')
    sweep = (arrive - start if arrive else length - EDGE) - EDGE
    if not 0.5 <= r(sweep) <= r(length - 2 * EDGE):
        raise ValueError(f'--arrive must be {EDGE + 0.5} s or more after the start and {EDGE} s or more before the end')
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
    rise = r(h - (y - panel_h / 2))  # how far below its place the strip starts and ends
    bar_y = top + 20 + tile_h + 34

    def passes(x: float) -> float:
        return EDGE + sweep * (x - x0) / (x1 - x0)

    def layer(i: str, content: Dict[str, Any], at: Point, **extra: Any) -> Dict[str, Any]:
        return part(f'{ident}-{i}', 0, length, at, content, **extra)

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
        animations={'position': {'keyframes': [key(0, [r(x0), r(mid)]), key(EDGE, [r(x0), r(mid)], 'linear'), key(EDGE + sweep, [r(x1), r(mid)])]}},
        effects=[{'id': 'glow', 'params': {'threshold': 10, 'radius': GLOW, 'intensity': 2}}]))
    home, below = [r(w / 2), r(h / 2)], [r(w / 2), r(h / 2 + rise)]
    slide = {'keyframes': [key(0, below, 'ease_out'), key(EDGE, home), key(length - EDGE, home, 'ease_in'), key(length, below)]}
    strip = group(f'{ident}-strip', 0, length, frame, (w / 2, h / 2), out, animations={'position': slide})
    return [group(ident, start, start + length, frame, (w / 2, h / 2), [strip])]


def bubbles(lines: Sequence[Line], until: float, side: str = 'left', name: str = '', frame: Point = (1080, 1920), bottom: float = 0,
            keep: int = 3, ident: str = 'bubbles') -> List[Dict[str, Any]]:
    w, h = frame
    unit = min(w, h) / 1080
    size, pad, gap = 42 * unit, 38 * unit, 22 * unit
    lines = sorted(lines, key=lambda line: line[0])
    if not lines or r(until - lines[-1][0]) < 2 * EDGE:
        raise ValueError(f'--until must be {2 * EDGE} s or more after the last message')
    if keep < 1:
        raise ValueError('--keep must be 1 or more')
    if any(r(b[0] - a[0]) < EDGE for a, b in zip(lines, lines[1:])):
        raise ValueError(f'two messages need {EDGE} s or more between them')
    start = lines[0][0]
    # A tall reel's bottom quarter and right sixth sit under the app's caption and buttons.
    left, right = w * 0.06, w * (0.83 if h > w else 0.94)
    bottom = bottom or h * (0.74 if h > w else 0.92)
    named = next((i for i, line in enumerate(lines) if name and not line[2]), -1)
    built = []
    for i, (_, text, mine) in enumerate(lines):
        rows = wrap(text, size, w * (0.56 if h > w else 0.36) - 2 * pad)
        wide = max([text_width(row, size) for row in rows] + ([text_width(name, size * 0.72)] if i == named else []))
        head = 40 * unit if i == named else 0
        built.append((rows, wide + 2 * pad, len(rows) * size * 1.3 + 48 * unit + head, head))
    out = []
    for i, ((at, _, mine), (rows, bw, bh, head)) in enumerate(zip(lines, built)):
        gone = lines[i + keep][0] + EDGE if i + keep < len(lines) else until
        x = left + bw / 2 if side == 'left' else right - bw / 2
        y = bottom - bh / 2
        path = [key(0, [r(x), r(y + 34 * unit)], 'ease_out'), key(0.28, [r(x), r(y)])]
        highest = y
        for n, ((later, _, _), (_, _, step, _)) in enumerate(list(zip(lines, built))[i + 1:i + 1 + keep], 1):
            path.append(key(later - at, [r(x), r(y)], 'ease_out'))
            y -= step + gap
            path.append(key(later - at + 0.24, [r(x), r(y)]))
            highest = y if n < keep else highest  # the last push only carries it out, fading
        if highest - bh / 2 < 0:
            raise ValueError('the messages do not fit the frame; keep fewer or shorten them')
        ink = '#FFFFFFFF' if mine else '#111114FF'
        length = gone - at
        inside = [part(f'{ident}-{i}-back', 0, length, (bw / 2, bh / 2), box((bw, bh), '#0A84FFFF' if mine else '#F1F1F4FF', min(size, bh / 2)))]
        if head:
            inside.append(part(f'{ident}-{i}-name', 0, length, (pad, 24 * unit + size * 0.4), words(name, size * 0.72, '#C2410CFF')))
        for n, row in enumerate(rows):
            inside.append(part(f'{ident}-{i}-line{n}', 0, length, (pad, 24 * unit + head + size * 1.3 * (n + 0.5)), words(row, size, ink)))
        pop = {'keyframes': [key(0, [0.94, 0.94], 'ease_out'), key(0.28, [1, 1])]}
        out.append(group(f'{ident}-{i}', at - start, gone - start, (bw, bh), (x, bottom - bh / 2), inside,
                         animations={'position': {'keyframes': path}, 'scale': pop, 'opacity': fade(length)},
                         effects=[{'id': 'drop_shadow', 'params': {'offset': [0, r(6 * unit)], 'blur': r(18 * unit), 'color': '#00000059'}}]))
    return [group(ident, start, until, frame, (w / 2, h / 2), out)]


def checklist(rows: Sequence[Row], until: float, title: str = '', start: float = -1, frame: Point = (1080, 1920), bottom: float = 0,
              width: float = 0, ident: str = 'checklist') -> List[Dict[str, Any]]:
    w, h = frame
    unit = min(w, h) / 1080
    if not rows:
        raise ValueError('the checklist needs at least one --row')
    start = min(row[0] for row in rows) - EDGE if start < 0 else start
    start = max(0, start)
    if any(row[0] < start or row[1] < row[0] for row in rows) or r(until - max(row[1] for row in rows)) < 2 * EDGE:
        raise ValueError(f'each row appears after the card and before its tick, and --until is {2 * EDGE} s or more after the last tick')
    size, pitch, pad = 42 * unit, 84 * unit, 48 * unit
    cw = width or 760 * unit
    top = pad + (90 * unit if title else 0)
    ch = top + pitch * len(rows) + pad * 0.6
    bottom = bottom or h * (0.76 if h > w else 0.94)
    if bottom - ch < 0:
        raise ValueError('the rows do not fit the frame; use fewer')
    if any(text_width(t, s) > room for t, s, room in [(title, 48 * unit, cw - 2 * pad)] + [(row[2], size, cw - 2 * pad - 76 * unit) for row in rows]):
        raise ValueError('a title or a row is wider than the card; shorten it or raise --width')
    length = until - start
    out = [part(f'{ident}-card', 0, length, (cw / 2, ch / 2), box((cw, ch), '#FFFFFFFF', 36 * unit))]
    if title:
        out.append(part(f'{ident}-title', 0, length, (pad, pad + 30 * unit), words(title, 48 * unit, '#111114FF')))
    for i, (at, tick, text) in enumerate(rows):
        y = top + pitch * (i + 0.5)
        mark = pad + 24 * unit
        show = {'opacity': {'keyframes': [key(0, 0, 'ease_out'), key(0.25, 1)]}}
        ring = {'kind': 'shape', 'items': [{'type': 'ellipse', 'size': [r(44 * unit)] * 2}, {'type': 'stroke', 'color': '#B8B8C0FF', 'width': r(4 * unit)}]}
        out.append(part(f'{ident}-{i}-ring', at - start, length, (mark, y), ring, animations=show))
        out.append(part(f'{ident}-{i}-text', at - start, length, (pad + 76 * unit, y), words(text, size, '#111114FF'), animations=show))
        pop = {'scale': {'keyframes': [key(0, [0, 0], 'ease_out'), key(0.14, [1.15, 1.15]), key(0.22, [1, 1])]}}
        disc = {'kind': 'shape', 'items': [{'type': 'ellipse', 'size': [r(50 * unit)] * 2}, {'type': 'fill', 'color': '#22C55EFF'}]}
        out.append(part(f'{ident}-{i}-disc', tick - start, length, (mark, y), disc, animations=pop))
        check = {'kind': 'shape', 'items': [
            {'type': 'path', 'closed': False, 'vertices': [{'point': [r(a * unit), r(b * unit)]} for a, b in ((-12, 1), (-4, 9), (12, -8))]},
            {'type': 'trim', 'start': 0, 'end': {'keyframes': [key(0, 0), key(0.1, 0, 'ease_out'), key(0.3, 1)]}},
            {'type': 'stroke', 'color': '#FFFFFFFF', 'width': r(6 * unit), 'lineCap': 'round', 'lineJoin': 'round'}]}
        out.append(part(f'{ident}-{i}-check', tick - start, length, (mark, y), check))
    at = (w / 2, bottom - ch / 2)
    rise = {'keyframes': [key(0, [r(at[0]), r(at[1] + 60 * unit)], 'ease_out'), key(EDGE, [r(at[0]), r(at[1])])]}
    seen = {'keyframes': [key(0, 0), key(0.2, 1), key(length - EDGE, 1), key(length, 0)]}
    body = group(f'{ident}-body', 0, length, (cw, ch), at, out, animations={'position': rise, 'opacity': seen},
                 effects=[{'id': 'drop_shadow', 'params': {'offset': [0, r(10 * unit)], 'blur': r(36 * unit), 'color': '#00000066'}}])
    return [group(ident, start, until, frame, (w / 2, h / 2), [body])]


def pair(text: str, name: str) -> Point:
    try:
        a, b = (float(v) for v in text.split(','))
    except ValueError:
        raise ValueError(f'{name} must be two numbers, x,y') from None
    return a, b


def timed(text: str, name: str, most: int = 1) -> Tuple[List[float], str]:
    times, _, label = text.partition(':')
    try:
        seconds = [float(v) for v in times.split(',')]
    except ValueError:
        seconds = []
    if not 1 <= len(seconds) <= most or not all(math.isfinite(v) and v >= 0 for v in seconds) or not label.strip():
        raise ValueError(f'{name} must be {"seconds[,seconds]" if most > 1 else "seconds"}:text')
    return seconds, label.strip()


def main(argv: Sequence[str] = ()) -> int:
    p = argparse.ArgumentParser(description=__doc__.split('\n\n')[0].strip())
    sub = p.add_subparsers(dest='what', required=True)

    def command(name: str, about: str) -> argparse.ArgumentParser:
        c = sub.add_parser(name, help=about, description=about, formatter_class=argparse.ArgumentDefaultsHelpFormatter)
        c.add_argument('--fps', type=float, default=30, help="the scene's frames per second")
        c.add_argument('--id', default=name, help='what every layer id starts with')
        if name != 'arrow':
            c.add_argument('--frame', default='1080,1920', help="the scene's width,height in px")
        return c

    a = command('arrow', 'a curved line that draws on, then its head')
    a.add_argument('--from', dest='a', required=True, help='x,y in px where it starts, at the label')
    a.add_argument('--to', dest='b', required=True, help='x,y in px of the tip')
    a.add_argument('--start', type=float, required=True, help='scene seconds')
    a.add_argument('--draw', type=float, default=0.4, help='seconds the line takes to draw')
    a.add_argument('--hold', type=float, default=2.5, help='seconds it stays once drawn')
    a.add_argument('--until', type=float, default=0, help='scene second it ends, instead of --hold; 0 is unset')
    a.add_argument('--bend', type=float, default=0.2, help='bow to the right of its direction, as a share of its length; negative is left')
    a.add_argument('--color', default='#FFFFFFFF', help='RRGGBBAA')
    a.add_argument('--width', type=float, default=10, help='line width in px')
    t = command('timeline', "an editing timeline that slides in, plays through the video's frames and slides out")
    t.add_argument('--start', type=float, required=True, help='scene seconds')
    t.add_argument('--length', type=float, required=True, help='seconds on screen, slides included')
    t.add_argument('--arrive', type=float, default=0, help='scene second the playhead reaches the end; 0 is 0.3 s before the exit ends')
    t.add_argument('--source', required=True, help="in,out: the span the frames come from, in the clip's own seconds")
    t.add_argument('--asset', required=True, help="the video's asset id in the scene")
    t.add_argument('--y', type=float, default=0, help="the strip's centre in px; 0 is low in the frame, clear of app controls")
    t.add_argument('--tiles', type=int, default=0, help='frames shown; 0 is 6 on a tall frame, 10 on a wide one')
    t.add_argument('--color', default='#FF6A00FF', help='the burn, RRGGBBAA')
    b = command('bubbles', 'chat bubbles on one side, each popping in at its own time and pushing the others up')
    b.add_argument('--theirs', action='append', default=[], help='seconds:text of a message received; repeat')
    b.add_argument('--mine', action='append', default=[], help='seconds:text of a message sent, in blue; repeat')
    b.add_argument('--until', type=float, required=True, help='scene second they are gone')
    b.add_argument('--side', choices=['left', 'right'], default='left', help='the side away from the person')
    b.add_argument('--name', default='', help="the sender's name, inside their first bubble")
    b.add_argument('--bottom', type=float, default=0, help="y in px of the newest bubble's bottom; 0 is clear of app controls")
    b.add_argument('--keep', type=int, default=3, help='bubbles on screen at once; older ones fade')
    c = command('checklist', 'a rounded card whose rows appear and are ticked at their own times')
    c.add_argument('--row', action='append', default=[], help='appears[,ticked]:text in scene seconds, ticked 0.4 s after it appears when unset; repeat')
    c.add_argument('--until', type=float, required=True, help='scene second it is gone')
    c.add_argument('--title', default='', help='the heading')
    c.add_argument('--start', type=float, default=-1, help='scene second the card comes in; -1 is 0.3 s before its first row')
    c.add_argument('--bottom', type=float, default=0, help="y in px of the card's bottom; 0 is clear of app controls")
    c.add_argument('--width', type=float, default=0, help="the card's width in px; 0 is 760 on a 1080 frame")
    args = p.parse_args(list(argv) or None)
    try:
        if args.what == 'arrow':
            layers = arrow(args.start, pair(args.a, '--from'), pair(args.b, '--to'), args.draw, args.hold, args.bend, args.color, args.width,
                           args.until, args.id)
        elif args.what == 'timeline':
            layers = timeline(args.start, args.length, pair(args.source, '--source'), args.asset, pair(args.frame, '--frame'),
                              args.y, args.tiles, args.color, args.id, args.arrive)
        elif args.what == 'bubbles':
            said = [(*timed(text, name), mine) for name, texts, mine in (('--theirs', args.theirs, False), ('--mine', args.mine, True)) for text in texts]
            layers = bubbles([(at[0], text, mine) for at, text, mine in said], args.until, args.side, args.name,
                             pair(args.frame, '--frame'), args.bottom, args.keep, args.id)
        else:
            rows = [timed(text, '--row', 2) for text in args.row]
            layers = checklist([(at[0], at[1] if len(at) > 1 else at[0] + 0.4, text) for at, text in rows], args.until, args.title,
                               args.start, pair(args.frame, '--frame'), args.bottom, args.width, args.id)
        layers = on_frames(layers, args.fps)
    except ValueError as err:
        print(f'effect_layers: {err}', file=sys.stderr)
        return 2
    print(json.dumps(layers))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
