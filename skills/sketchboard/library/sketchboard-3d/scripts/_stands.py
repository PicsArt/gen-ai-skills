"""Who or what rests at a height with nothing under it. A hint only: where it may be meant (held, on a wall, flying) nothing is said."""
from __future__ import annotations

import math
import re
from typing import Any, Dict, Iterator, List, NamedTuple, Optional, Tuple

import _clip as E
from _lift import V, put, turned

LOW, UNDER, BESIDE = 15, 12, 10   # cm: lower than this nobody sees it; how far a top may be from the foot, and a side from its side
REST = 0.5   # seconds in one spot
HAND, NEAR = 60, 200   # cm: what somebody may be carrying beside them; how far away a top is still named
FLIES = re.compile(r'\b(?:\w*(?:bird|fly|copter|plane)|(?:owl|crow|raven|parrot|pigeon|dove|gull|seagull|sparrow|eagle|bee|wasp|moth|bat|dragon|drone|balloon|kite|cloud|moon|sun|star|ghost|fairy|angel|rocket|ufo|bubble|leaf|feather|snowflake|spark|flame|smoke)s?)\b', re.I)
HANGS = re.compile(r'\b(?:lamp|light|lantern|bulb|chandelier|window|picture|painting|photo|poster|mirror|shelf|sign|banner|flag|curtain|rope|cable|wire|hook|swing|screen)s?\b', re.I)
IN_AIR = re.compile(r'\b(?:fl(?:y|ies|ying|ew)|float|hover|levitat|hang|hung|dangl|swing|climb|fall|fell|drop|throw|thrown|jump|leap)', re.I)
NO_TOP = re.compile(r'\b(?:room|ground|floor|wall|window|door|doorway|curtain|picture|glass|blanket|crowd|lamp|plant|tree|bushe)s?$', re.I)   # its last word: a "window seat" is one


class Block(NamedTuple):
    name: str
    low: float
    top: float
    base: Any   # what it covers of the floor
    points: List[Any]


def boxed(name: str, lo: Any, hi: Any) -> Block:
    P = [V(x, 0, z) for x in (lo[0], hi[0]) for z in (lo[2], hi[2])]
    return Block(name, lo[1], hi[1], E.Print(name, P, (V(1, 0, 0), V(0, 0, 1))), [*P, (P[0] + P[3]) * 0.5])


def blocks(name: str, parts: List[Dict[str, Any]], at: Any = V(0, 0, 0), rot: Any = (0, 0, 0)) -> Iterator[Block]:
    """The blocks of a thing where it stands."""
    M = turned(*rot)
    for p in parts:
        w, h, d = p.get('box') or ([2 * max(p['can'][:2]), p['can'][2], 2 * max(p['can'][:2])] if 'can' in p else [2 * p['ball']] * 3)
        own = p.get('turn') or (0, 0, 0)
        if own[0] or own[2]:   # a ramp: as big as it may be, whichever way it leans
            w = h = d = V(w, h, d).long()
        r, u, f = (put(M, x) for x in (E.side_of(own[1]), E.UP, E.way(own[1])))
        P = [at + put(M, V(p['at'])) + r * (i * w / 2) + u * (j * h / 2) + f * (k * d / 2) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
        base = E.Print(name, P, (r, u, f))
        yield Block(name, min(q[1] for q in P), max(q[1] for q in P), base, [*P, base.mid])


def around(B: List[Block]) -> Block:
    P = [q for b in B for q in b.points]
    return boxed(B[0].name, V(min(q[0] for q in P), min(b.low for b in B), min(q[2] for q in P)), V(max(q[0] for q in P), max(b.top for b in B), max(q[2] for q in P)))


def body(p: Any, t: float) -> Block:
    q = p.frame(t)
    if isinstance(p, E.Character):
        return around(list(blocks(p.name, [{'box': (p.wide, p.high, p.deep), 'at': (0, 0, 0)}], q['mid'], q.get('bend') or (q['yaw'], q['pitch'], 0))))
    P, r = p.line(q)
    lo, hi = (V(*(f(q[k] for q in P) for k in range(3))) for f in (min, max))
    y = p.pos(t)[1]
    return boxed(p.name, V(lo[0] - r, y, lo[2] - r), V(hi[0] + r, max(hi[1], y + 1), hi[2] + r))


def touch(a: Block, b: Block) -> bool:
    return b.low - UNDER < a.top and a.low < b.top + UNDER and (any(b.base.off(q) < BESIDE for q in a.points) or any(a.base.off(q) < BESIDE for q in b.points))


def rests(clip: Any, x: Any) -> List[Tuple[float, float]]:
    """From when to when it stays in one spot, in nobody's hand, on nothing that moves and not in a jump."""
    def free(t: float) -> bool:
        if isinstance(x, E.Thing):
            return not x.then(t)
        return not (x.on and t >= x.on[1] or x.rides_at(t) or any(a < t < b for a, b, _ in clip.lift.get(x, [])))
    out: List[Tuple[float, float]] = []
    start: Optional[float] = None
    last = 0.0
    for t in [*clip.times, None]:
        ok = t is not None and free(t)
        if start is not None and not (ok and (x.pos(t) - x.pos(start)).long() < 1):
            if last - start >= REST - 0.01:
                out.append((start, last))
            start = None
        if ok:
            start = t if start is None else start
            last = t
    return out


def in_hand(clip: Any, x: Any, me: Block, t: float) -> bool:
    """Is somebody so near that they may have it with them? A small character is carried beside the hand of a person; a thing also lies before the head of an animal."""
    size = max(me.base.hu * 2, me.base.hv * 2, me.top - me.low)
    for p in clip.people:
        beast = isinstance(p, E.Animal)
        if p is x or size > 80 or beast and not isinstance(x, E.Thing):
            continue
        reach = max(HAND, 30 + 0.6 * p.tall) if beast else HAND
        high = (me.low + me.top) / 2 - p.pos(t)[1]
        if body(p, t).base.off(me.base.mid) < reach and 0 < high < 1.2 * p.tall:
            return True
    return False


def nearest(me: Block, B: List[Block], yaw: float) -> str:
    """The nearest top it could stand on, and where that is as the camera sees it."""
    best = None
    for b in B:
        far = b.base.off(me.base.mid)
        d = math.hypot(far, b.top - me.low)
        if NO_TOP.search(b.name) or b.top < 3 or min(b.base.hu, b.base.hv) < 4 or d > NEAR or best and d >= best[0]:
            continue
        q = b.base.nearest(me.base.mid)
        if not any(o is not b and o.low < b.top + 3 < o.top and o.base.off(q) < 1 for o in B):   # not a top with something on it
            best = d, far, q - me.base.mid, b
    if not best:
        return ''
    _, far, way, b = best
    x, z = way.dot(E.side_of(yaw)), way.dot(E.way(yaw))
    side = ('in front' if z > 0 else 'behind') if abs(z) >= abs(x) else 'to the right' if x > 0 else 'to the left'
    return f'; nearest: {b.name}, {b.top:.0f} cm high, ' + (f'{far:.0f} cm {side}' if far > 3 else 'straight below' if b.top < me.low else 'straight above')


def in_air(w: Dict[str, Any], x: Any) -> bool:
    """Does its name or the words of the clip say that it flies, hangs or falls?"""
    doc = next((p for p in w.get('people') or [] if p.get('key') == x.name), {})
    names = [str(n) for n in (x.name, doc.get('name')) if n]
    said = ' '.join([*names, str((doc.get('being') or {}).get('words') or '')])
    if FLIES.search(said) or isinstance(x, E.Thing) and HANGS.search(said):
        return True
    parts = re.split(r'[.!?;\n]+', str((w.get('ask') or {}).get('words') or ''))
    return any(IN_AIR.search(s) and any(re.search(rf'(?<!\w){re.escape(n)}(?!\w)', s, re.I) for n in names) for s in parts)


def hints(w: Dict[str, Any], clip: Any, yaw: float) -> List[str]:
    """One line for each character and thing that rests in the air. `yaw`: of the camera."""
    room: Optional[List[Block]] = None
    out: Dict[str, str] = {}
    for x in [*clip.people, *clip.things]:
        thing = isinstance(x, E.Thing)
        if thing and min(map(E.low, x.parts)) > LOW:
            continue   # made to be up there: a lamp or a picture of the room
        spots: List[Tuple[int, str, str]] = []
        for a, b in rests(clip, x):
            t = clip.times[round((a + b) / 2 * clip.hz)]
            if x.pos(t)[1] < 0 or not thing and x.pos(t)[1] <= LOW:
                continue
            me = around(list(blocks(x.name, x.parts, x.pos(t), x.rot(t)))) if thing else body(x, t)
            if me.low <= LOW or in_air(w, x) or in_hand(clip, x, me, t):
                continue
            if room is None:
                room = [b for r in clip.place.room for b in blocks(r['name'], r['parts'])]
            others = [*room, *(b for y in clip.things if y is not x and y.pos(t)[1] > -100 for b in blocks(y.name, y.parts, y.pos(t), y.rot(t)))]
            ceiling = max((b.top for b in room if b.name == 'room'), default=1e9)
            if me.top > ceiling - LOW or thing and me.low > 200 or any(touch(me, b) for b in [*others, *(body(p, t) for p in clip.people if p is not x)]):
                continue   # it stands on something, hangs on a wall or from the ceiling, or is a sign high up
            when = '' if a <= 0 and b >= clip.times[-1] else f' from {a:.1f} to {b:.1f} s'
            if not any(high == round(me.low) for high, *_ in spots):
                spots.append((round(me.low), when, nearest(me, others, yaw)))
        if spots and not (thing and len(spots) > 1):   # a thing that stops in the air twice is on its way: a bird, a ball
            out.setdefault(x.name, f'{x.name} stands ' + ', and '.join(f'at {high} cm{when}, nothing is under it{near}' for high, when, near in spots) + '. Unless it is meant to be in the air: put it on something')
    return list(out.values())
