#!/usr/bin/env python3
"""
Draw a clip's 3D as one picture, to check it by eye.

    python3 scripts/draw_scene.py c2-1.json sheet.png [--wide 240]

`c2-1.json` is the bundle clip_scene.py wrote. The sheet has rows of six. Upper row: the clip's
own camera at the start, at 20, 40, 60 and 80 % and at the end; of a clip over 10 seconds two rows, twelve moments. Last
row: the middle of the clip from the left, from the right, from above, from the back, from near and from far. It prints
one JSON line with the times.

Python 3.9 or later, the standard library only, offline.
"""
from __future__ import annotations

import json
import math
import os
import struct
import sys
import zlib
from typing import Any, Dict, List, Sequence, Tuple

from _input import InputError, bundle
from _lift import V, turned

Point = Tuple[float, float, float]
NEAR = 4.0
LIGHT = V(0.35, 0.8, 0.5) * (1 / V(0.35, 0.8, 0.5).long())


def solid(p: Dict[str, Any]) -> Tuple[List[Any], List[List[int]]]:
    """Corners and faces of a block, before it is turned and put."""
    if 'box' in p:
        w, h, d = (x / 2 for x in p['box'])
        return [V(x, y, z) for x in (-w, w) for y in (-h, h) for z in (-d, d)], [[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]]
    if 'can' in p:
        a, b, h = p['can']
        n = 14
        ring = [(math.sin(2 * math.pi * i / n), math.cos(2 * math.pi * i / n)) for i in range(n)]
        return [V(s * r, y, c * r) for r, y in ((a, h / 2), (b, -h / 2)) for s, c in ring], [[i, n + i, n + (i + 1) % n, (i + 1) % n] for i in range(n)] + [list(range(n)), list(range(2 * n - 1, n - 1, -1))]
    r, n, m = p['ball'], 12, 7
    points = [V(r * math.sin(math.pi * j / m) * math.sin(2 * math.pi * i / n), r * math.cos(math.pi * j / m), r * math.sin(math.pi * j / m) * math.cos(2 * math.pi * i / n)) for j in range(m + 1) for i in range(n)]
    return points, [[j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n] for j in range(m) for i in range(n)]


def euler(x: float, y: float, z: float) -> Any:
    """Columns of three.js' Euler(x, y, z, 'XYZ'), which turns a block inside its thing."""
    a, b, c = (math.radians(v) for v in (x, y, z))
    ca, sa, cb, sb, cc, sc = math.cos(a), math.sin(a), math.cos(b), math.sin(b), math.cos(c), math.sin(c)
    return V(cb * cc, ca * sc + sa * sb * cc, sa * sc - ca * sb * cc), V(-cb * sc, ca * cc - sa * sb * sc, sa * cc + ca * sb * sc), V(sb, -sa * cb, ca * cb)


def faces(parts: Sequence[Dict[str, Any]]) -> List[Tuple[List[Any], Tuple[int, int, int], bool]]:
    out = []
    for p in parts:
        points, sides = solid(p)
        k, at, m = p.get('scale', [1, 1, 1]), V(p.get('at', [0, 0, 0])), euler(*p.get('turn', [0, 0, 0]))
        points = [m[0] * (q[0] * k[0]) + m[1] * (q[1] * k[1]) + m[2] * (q[2] * k[2]) + at for q in points]
        color = tuple(int(p['color'][i:i + 2], 16) for i in (1, 3, 5))
        out += [([points[i] for i in s], color, bool(p.get('glow'))) for s in sides]
    return out


def sample(a: Sequence[float], f: float, turn: bool = False) -> Any:
    n = len(a) // 3
    i = min(int(f), n - 1)
    j, k = min(i + 1, n - 1), max(0.0, min(1.0, f - i))
    return V(*(p + ((q - p + 180) % 360 - 180 if turn else q - p) * k for p, q in zip(a[3 * i:3 * i + 3], a[3 * j:3 * j + 3])))


class Drawer:
    def __init__(self, scene: Dict[str, Any], wide: int) -> None:
        size = scene.get('size') or [9, 16]
        self.d, self.w, self.h = scene, wide, round(wide * size[1] / size[0])
        self.room = [f for x in scene['room'] for f in faces(x['parts'])]
        self.moving = [(m, faces(m['parts'])) for m in scene['moving']]
        self.back = bytes(int(scene['back'][i:i + 2], 16) for i in (1, 3, 5))

    def most(self, middle: Any, out: Any) -> float:
        """How far a camera can go on this side before a wall, as the builder and the board have it."""
        w = (self.d.get('limits') or {}).get('walls')
        ways = ((0, 'left', 'right'), (2, 'back', 'front'), (1, None, 'top')) if w else ()
        far = [((w[hi] if out[i] > 0 else w[lo] if lo else 20) - middle[i]) / out[i] for i, lo, hi in ways if abs(out[i]) > 1e-3]
        return min([x for x in far if x > 0], default=math.inf)

    def picture(self, t: float, turn: float = 0, rise: float = 0, far: float = 1) -> bytearray:
        """The 3D at a time. turn, rise, far: walked around from the clip's camera."""
        c = self.d['camera']

        def away(yaw: float, down: float) -> Any:
            a, b = math.radians(yaw), math.radians(down)
            return V(math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b))
        middle = V(c['at'][0], c['high'], c['at'][1]) - away(c['yaw'], c['down']) * c['dist']
        out = away(c['yaw'] + turn, c['down'] + rise)
        eye = middle + out * min(c['dist'] * far, self.most(middle, out))
        right = V(math.cos(math.radians(c['yaw'] + turn)), 0, -math.sin(math.radians(c['yaw'] + turn)))
        up = V(out[1] * right[2] - out[2] * right[1], out[2] * right[0] - out[0] * right[2], out[0] * right[1] - out[1] * right[0])
        zoom = self.h / 2 / math.tan(math.radians(c['fov']) / 2)
        w, h = self.w, self.h
        ink, deep = bytearray(self.back * (w * h)), [0.0] * (w * h)
        every = [(f, None) for f in self.room]
        for m, own in self.moving:
            a, r = sample(m['at'], t * self.d['hz']), turned(*sample(m['turn'], t * self.d['hz'], True))
            every += [(([r[0] * q[0] + r[1] * q[1] + r[2] * q[2] + a for q in f[0]], f[1], f[2]), m) for f in own]
        for (points, color, glow), _ in every:
            flat = [(lambda q: ((q[0] * right[0] + q[2] * right[2]), (q[0] * up[0] + q[1] * up[1] + q[2] * up[2]), -(q[0] * out[0] + q[1] * out[1] + q[2] * out[2])))(p - eye) for p in points]
            flat = self.before(flat)
            if len(flat) < 3:
                continue
            u, v = points[1] - points[0], points[2] - points[0]
            n = V(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            if n.long() < 1e-9:
                u, v = points[2] - points[0], points[3 % len(points)] - points[0]
                n = V(u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
            if sum(a * b for a, b in zip(eye - points[0], n)) < 0:
                n = n * -1
            lit = 1.0 if glow else 0.62 + 0.38 * max(0.0, sum(a * b for a, b in zip(n, LIGHT)) / (n.long() or 1))
            shade = bytes(int(x * lit) for x in color)
            spots = [(w / 2 + x * zoom / z, h / 2 - y * zoom / z, 1 / z) for x, y, z in flat]
            for i in range(1, len(spots) - 1):
                self.fill(ink, deep, spots[0], spots[i], spots[i + 1], shade)
        return ink

    @staticmethod
    def before(points: List[Point]) -> List[Point]:
        """What of a face lies before the eye."""
        out: List[Point] = []
        for i, b in enumerate(points):
            a = points[i - 1]
            if (a[2] < NEAR) != (b[2] < NEAR):
                k = (NEAR - a[2]) / (b[2] - a[2])
                out.append((a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k, NEAR))
            if b[2] >= NEAR:
                out.append(b)
        return out

    def fill(self, ink: bytearray, deep: List[float], a: Point, b: Point, c: Point, shade: bytes) -> None:
        w = self.w
        area = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(area) < 1e-9:
            return
        dx = ((b[2] - a[2]) * (c[1] - a[1]) - (c[2] - a[2]) * (b[1] - a[1])) / area
        dy = ((c[2] - a[2]) * (b[0] - a[0]) - (b[2] - a[2]) * (c[0] - a[0])) / area
        for y in range(max(0, math.ceil(min(a[1], b[1], c[1]) - 0.5)), min(self.h, math.ceil(max(a[1], b[1], c[1]) - 0.5))):
            m, ends = y + 0.5, []
            for p, q in ((a, b), (b, c), (c, a)):
                if (p[1] <= m) != (q[1] <= m):
                    ends.append(p[0] + (q[0] - p[0]) * (m - p[1]) / (q[1] - p[1]))
            if len(ends) < 2:
                continue
            x0, x1 = max(0, math.ceil(min(ends) - 0.5)), min(w, math.ceil(max(ends) - 0.5))
            z, i = a[2] + (x0 + 0.5 - a[0]) * dx + (m - a[1]) * dy, y * w + x0
            for i in range(i, i + x1 - x0):
                if z > deep[i]:
                    deep[i] = z
                    ink[3 * i:3 * i + 3] = shade
                z += dx


def png(w: int, h: int, rows: bytes) -> bytes:
    def part(kind: bytes, data: bytes) -> bytes:
        return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data))
    return b'\x89PNG\r\n\x1a\n' + part(b'IHDR', struct.pack('>IIBBBBB', w, h, 8, 2, 0, 0, 0)) + part(b'IDAT', zlib.compress(rows, 6)) + part(b'IEND', b'')


def main(argv: List[str]) -> int:
    wide = 240
    if '--wide' in argv:
        i = argv.index('--wide')
        said, argv = ''.join(argv[i + 1:i + 2]), argv[:i] + argv[i + 2:]
        wide = int(said) if said.isdigit() else 0
    if len(argv) != 2 or not 40 <= wide <= 480:
        sys.stderr.write('usage: draw_scene.py bundle.json sheet.png [--wide 240]; one picture is 40 to 480 points wide\n')
        return 2
    if os.path.realpath(argv[0]) == os.path.realpath(argv[1]):
        sys.stderr.write('draw_scene.py: the sheet needs a file of its own\n')
        return 2
    try:
        d = bundle(argv[0])['scene']
    except InputError as err:
        sys.stderr.write(f'draw_scene.py: {err}\n')
        return 1
    long = d['part']['to'] - d['part']['from']
    one = Drawer(d, wide)
    count = 6 if long <= 10 else 12   # of a long clip, or what happens falls between two pictures
    times = [round(long * i / (count - 1), 2) for i in range(count)]
    half = long / 2
    cells = [one.picture(t) for t in times] + [one.picture(half, *v) for v in ((-60, 8), (60, 8), (0, 60, 1.4), (180, 10, 1.2), (0, 0, 0.6), (0, 15, 2))]
    gap, w, h = 4, one.w, one.h
    line = b'\x22' * (3 * (6 * w + 5 * gap))
    rows = b''
    rowed = [cells[i:i + 6] for i in range(0, len(cells), 6)]
    for r in rowed:
        for y in range(h):
            rows += b'\0' + (b'\x22' * 3 * gap).join(bytes(c[3 * w * y:3 * w * (y + 1)]) for c in r)
        rows += (b'\0' + line) * gap
    with open(argv[1], 'wb') as f:
        f.write(png(6 * w + 5 * gap, len(rowed) * (h + gap), rows))
    print(json.dumps({'sheet': argv[1], 'upper': times, 'lower': ['from the left', 'from the right', 'from above', 'from the back', 'near', 'far'], 'lowerAt': half}))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
