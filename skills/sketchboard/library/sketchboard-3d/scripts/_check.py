"""The characters a clip is built with: what the builder can not use, and what one should look at."""
from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Tuple

THING = '#f0b41c'  # what people use is drawn in this yellow
SEEN = .114        # darker than this, one does not see any more what a figure does


def rgb(c: str) -> List[int]:
    return [int(c[i:i + 2], 16) for i in (1, 3, 5)]


def light(c: str) -> float:
    parts = (v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in (x / 255 for x in rgb(c)))
    return sum(k * v for k, v in zip((.2126, .7152, .0722), parts))


def number(x: Any) -> bool:
    return isinstance(x, (int, float)) and not isinstance(x, bool) and math.isfinite(x)


def people(cast: Any) -> Tuple[List[str], List[str]]:
    """(what is wrong, what to look at) with the characters: [{key, name?, paint, tall}]."""
    bad: List[str] = []
    look: List[str] = []
    if not isinstance(cast, list) or not all(isinstance(p, dict) for p in cast):
        return ['people is a list: [{"key": "lena", "name": "Lena", "paint": "#3c9a5f", "tall": 168}]'], look
    seen: Dict[str, str] = {}
    for p in cast:
        k = p.get('key')
        if not isinstance(k, str) or not re.fullmatch(r'[a-z][a-z0-9]{0,15}', k) or k == 'new' or re.fullmatch(r'[cs]\d+', k):
            bad.append(f'key {k!r}: one short word in small letters, such as "boss" or "guard2"')
            continue
        if k in seen:
            bad.append(f'key "{k}" is there twice')
        paint = p.get('paint')
        if not isinstance(paint, str) or not re.fullmatch(r'#[0-9a-fA-F]{6}', paint):
            bad.append(f'the color (paint) of "{k}" must look like #e0692a')
            continue
        if not number(p.get('tall')) or not 30 <= p['tall'] <= 250:
            bad.append(f'"tall" of "{k}" is a height in cm, 30 to 250')
        if light(paint) < SEEN:
            look.append(f'the color of {k} ({paint}) is so dark that one does not see what they do')
        for other, c in [*seen.items(), ('the things they use', THING)]:
            if math.dist(rgb(paint), rgb(c)) < 60:
                look.append(f'the colors of {k} and {other} are too much alike ({paint}, {c})')
        seen[k] = paint
    return bad, look
