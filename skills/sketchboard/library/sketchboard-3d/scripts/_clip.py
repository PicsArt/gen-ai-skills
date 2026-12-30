"""The engine: people, things and rooms in blocks, and how they move. It reads and writes no file.
Ported from another source: change it there and port it again, not here. Fixed here since, keep both in the next port: a held thing that comes from the room, and a line that goes past the end of the clip.
Centimetres. x right, y up from the floor, z toward the viewer. Someone with face 0 looks along z, with face 90 along x."""
import re
from types import SimpleNamespace
from _lift import *
from _motion import apart, steady, look as moves
HZ, UP = 12, V(0, 1, 0)
WORLD = {}   # what is known besides the list, see set_world()
NOTES = []   # what the builder says while it builds
def note(*a): NOTES.append(' '.join(map(str, a)))
def set_world(w):
    """clip: its name, c2. people: [{key, paint, tall}]. size: of the video. rooms: {key: a kept room}. built: {'c1': {name, start, end, place}}, 's5' too. cameras: {'c1-1': …}. colors: {key: '#…'} people have in other 3Ds."""
    WORLD.clear(); WORLD.update({'clip': 'c1', 'video': 1, 'people': [], 'places': [], 'rooms': {}, 'built': {}, 'cameras': {}, 'colors': {}, 'size': None, **w}); NOTES.clear(); Cam.wide = points(WORLD['size'])
def script(): return WORLD['clip']
def painted(video, but): return {k: x for k, x in WORLD['colors'].items() if not any(like(x, c) for c in but)}
def joint(video, x):
    """The 3D of clip 'c1' or shot 's5': its name, and where everybody and everything is at its `start` and `end`."""
    d = WORLD['built'].get(x) or next((d for d in WORLD['built'].values() if d['name'] == x), None); return (d['name'], d) if d else (None, None)
def ease(a, b, t):
    if b <= a: return float(t >= b)
    k = max(0.0, min(1.0, (t - a) / (b - a))); return k * k * (3 - 2 * k)
def way(yaw): a = math.radians(yaw); return V(math.sin(a), 0, math.cos(a))
def side_of(yaw): a = math.radians(yaw); return V(math.cos(a), 0, -math.sin(a))  # the left hand of someone who faces that way
FINE, TURN = 48, 35   # steps a second for the plan of the feet; somebody who stands moves them only when the body has turned more than this, in degrees
def soft(a, sigma):
    """A smoothed list, the ends stay."""
    k = [math.exp(-(j / sigma) ** 2 / 2) for j in range(-int(3 * sigma), int(3 * sigma) + 1)]; m = len(k) // 2; n = len(a) - 1; w = sum(k)
    out = [a[0] * 0] * len(a); at = lambda i: a[0] * 2 - a[min(n, -i)] if i < 0 else a[n] * 2 - a[max(0, 2 * n - i)] if i > n else a[i] # beyond an end the list goes on mirrored
    for i in range(len(a)):
        for j, q in enumerate(k): out[i] = out[i] + at(i + j - m) * (q / w)
    return out
def near_way(a): return (a + 180) % 360 - 180
def gap(P, Q):
    """How near two lines of points come to each other, in cm."""
    def off(p, a, b): d = b - a; return (p - a - d * max(0, min(1, (p - a).dot(d) / (d.dot(d) or 1)))).long()
    return min(off(a + (b - a) * (i / 30), c, d) for a, b in zip(P, P[1:]) for i in range(31) for c, d in zip(Q, Q[1:]))
def long_of(path): return sum((b - a).long() for a, b in zip(path, path[1:]))
def on_path(path, k):
    for a, b in zip(path, path[1:]):
        d = (b - a).long()
        if k <= d and d > 0: return a + (b - a) * (k / d), yaw_to(a, b)
        k -= d
    return path[-1], (yaw_to(path[-2], path[-1]) if len(path) > 1 else None)
def rounded(path, sigma=4):
    """The way in steps of 5 cm, its corners round."""
    n = max(1, round(long_of(path) / 5)); return soft([on_path(path, long_of(path) * k / n)[0] for k in range(n + 1)], sigma) if len(path) > 1 else path

def spot2(x): return x.here if isinstance(x, Person) else x.pos if isinstance(x, Thing) else (lambda t: V(x[0], 0, x[-1]))
def yaw_to(a, b): return math.degrees(math.atan2(b[0] - a[0], b[2] - a[2]))

class Line:
    """A value over time. It starts as `v`, and to(t0, t1, w) brings it to w. Both can be functions of time."""
    whole = False   # a thing in a hand, an animal somebody rides: 370 degrees are not 10, so every turn of it counts
    def __init__(s, v, yaw=False): s.v, s.c, s.yaw = v, [], yaw
    def to(s, t0, t1, w): s.c.append((t0, t1, w)); return s
    def over(s, t): return 0 if s.whole or t <= 0 else next((i for i in range(len(s.c), 0, -1) if t >= max(s.c[i - 1][:2])), 0)   # how many changes nothing is left of but the end of the last one. At the first moment all count: how often they went round goes on from there
    def __call__(s, t):
        val = lambda x: x(t) if callable(x) else x
        i = s.over(t); v = val(s.c[i - 1][2] if i else s.v)   # what came before is not asked for: every turn to a thing they carry later would ask for all the others again
        for t0, t1, w in s.c[i:]:
            if t < t0: continue
            d = val(w) - v
            if s.yaw: d = V((d[0] + 180) % 360 - 180, d[1], d[2]) if isinstance(d, V) else (d + 180) % 360 - 180
            v = v + d * ease(t0, t1, t)
        return v

class Hand(Line):
    """Where a hand is. A way that would lead through the shoulder goes round it in front, else the arm would turn over in one picture."""
    def __init__(s, who, side): super().__init__(lambda t: who.reach(side, 'rest', t)); s.who, s.side = who, side
    def __call__(s, t):
        val = lambda x: x(t) if callable(x) else x; v = val(s.v)
        for t0, t1, w in s.c:
            if t < t0: continue
            k = ease(t0, t1, t); b = val(w); d = b - v; go = v + d * k
            if 0 < k < 1:
                q = s.who.frame(t); a = s.who.shoulder(s.side, q); near = max(0, min(1, (a - v).dot(d) / (d.dot(d) or 1))); free = min(34, (v - a).long(), (b - a).long()) - (v + d * near - a).long()
                if free > 0: go += (q['f'] * 0.8 + q['r'] * (s.side * 0.6)) * (free * 1.3 * math.sin(math.pi * k))
            v = go
        return v

def swing_to(a, b, k, by):
    """From one direction to another, evenly. Two that are opposite go round by the way of `by`."""
    c = max(-1, min(1, a.dot(b))); far = math.acos(c)
    if far < 1e-3: return b
    side = b - a * c; side = side if side.long() > 0.05 else by - a * by.dot(a); side = side.unit(); return a * math.cos(far * k) + side * math.sin(far * k)
def halfturn(A, B, k):
    """From one (up, front) to another, evenly, as one turn: left, up and front."""
    def quat(y, z):
        y = y.unit(); z = (z - y * z.dot(y)).unit(); x = y.cross(z); a, b, c = x[0], y[1], z[2]; q = [1 + a + b + c, 1 + a - b - c, 1 - a + b - c, 1 - a - b + c]; m = q.index(max(q)); r = math.sqrt(q[m]) * 2
        return [(r / 4, (y[2] - z[1]) / r, (z[0] - x[2]) / r, (x[1] - y[0]) / r), ((y[2] - z[1]) / r, r / 4, (y[0] + x[1]) / r, (z[0] + x[2]) / r), ((z[0] - x[2]) / r, (y[0] + x[1]) / r, r / 4, (z[1] + y[2]) / r), ((x[1] - y[0]) / r, (z[0] + x[2]) / r, (z[1] + y[2]) / r, r / 4)][m]
    p, q = quat(*A), quat(*B); d = sum(a * b for a, b in zip(p, q)); q = [-x for x in q] if d < 0 else q; far = math.acos(min(1, abs(d))); u, v = (math.sin(far * (1 - k)) / math.sin(far), math.sin(far * k) / math.sin(far)) if far > 1e-4 else (1 - k, k)
    w, x, y, z = (a * u + b * v for a, b in zip(p, q)); return V(1 - 2*(y*y + z*z), 2*(x*y + w*z), 2*(x*z - w*y)), V(2*(x*y - w*z), 1 - 2*(x*x + z*z), 2*(y*z + w*x)), V(2*(x*z + w*y), 2*(y*z - w*x), 1 - 2*(x*x + y*y))
def neck_turn(d):
    """How far a head turns toward something d degrees to the side: at most 75, and for what is behind them it comes back to the front, so it never whips round."""
    d = (d + 180) % 360 - 180; return math.copysign(min(abs(d), 75, (180 - abs(d)) * 1.5), d)

def blend(p, q, k):
    """Somebody between two postures, each as frame() gives it: standing, sitting, kneeling, lying."""
    if k <= 0 or k >= 1: return q if k > 0 else p
    mid = lambda a, b: a + (b - a) * k; top, f = halfturn((p['top'], p['f']), (q['top'], q['f']), k)[1:]; A, B = turned(*p['face']), turned(*q['face']); x, y, z = halfturn((A[1], A[2]), (B[1], B[2]), k); r = top.cross(f); near = q if k > 0.5 else p; hip = mid(p['hip'], q['hip']); neck = hip + top * (p['neck'] - p['hip']).long()
    out = {**{n: v for n, v in near.items() if n not in ('side', 'up')}, 'yaw': p['yaw'] + ((q['yaw'] - p['yaw'] + 180) % 360 - 180) * k, 'f': f, 'r': r, 'feet': mid(p['feet'], q['feet']), 'hip': hip, 'neck': neck, 'top': top, 'thigh': mid(p['thigh'], q['thigh']), 'bend': angles(r, top, f), 'head': neck + y * 15, 'face': angles(x, y, z)}
    if 'legs' in p and 'legs' in q: out['legs'] = {i: tuple(mid(a, b) for a, b in zip(p['legs'][i], q['legs'][i])) for i in (1, -1)}
    return {**out, 'up': top} if 'up' in near else out
def low_legs(kind, hip, f, r, wide, thigh, shin, y):
    """Hip, knee and foot of each leg of somebody who kneels, crouches, sits on the floor or cross-legged, y above the floor."""
    out = {}
    for j in (1, -1):
        a = hip + r * (j * wide / 4)
        if kind == 'kneel': b = V(a[0], y + 5, a[2]); c = b - f * shin
        elif kind == 'floor': b = a + f * thigh; c = V(b[0], y + 6, b[2]) + f * shin
        elif kind == 'cross': b = a + f * (thigh * 0.6) + r * (j * thigh * 0.75); c = V(hip[0], y + 6, hip[2]) + f * (thigh * 0.65) - r * (j * 9)
        else: c = V(a[0], y, a[2]) + f * 10; d = c - a; L = max(20, d.long()); u = d.unit(); x = (thigh ** 2 - shin ** 2 + L * L) / 2 / L; b = a + u * x + (f - u * f.dot(u)).unit() * math.sqrt(max(0, thigh ** 2 - x * x))
        out[j] = (a, b, c)
    return out
def free_color(clip, name, there):
    """For somebody who is not in the film's list: the colour they have in another 3D of the video, else the first one that nobody has."""
    but = [p['paint'] for p in WORLD['people']]; old = painted(clip.video, but); but += [p.color for p in there]; free = lambda C, no: next((c for c in C if not any(like(c, x) for x in no)), None)
    return free([old[name]] if name in old else [], but) or free(PAINT, but + [c for k, c in old.items() if k != name]) or free(PAINT, but) or '#888888'
HIGH = {'crouch': 32, 'floor': 12, 'cross': 12}   # of the hips; who kneels: the thigh and 5

class Person:
    """One person in blocks. The same colour and shape as in the shots. Arms are drawn only when a hand has something to do.
    Everyone looks at the first other person until told otherwise."""
    OPEN = []   # the turns and looks that are being worked out: who asks for one from inside of it gets a simpler answer, so it never goes round in a circle
    HAND = {'rest': (9, -61, 4), 'chest': (-9, -27, 31), 'front': (-6, -24, 50), 'ear': (-4, 12, 5), 'mouth': (-13, 4, 19), 'up': (17, 36, 8), 'lap': (-10, -44, 26), 'hips': (6, -48, 4)}
    def __init__(s, clip, name, at, face=0, sit=0, y=0, color=None, can=False, tall=None):
        p = next((p for p in WORLD['people'] if p['key'] == name), None)
        s.given = {k for k, v in (('color', color), ('can', can), ('tall', tall)) if v}
        if not p:   # not in the film's list: as in the other shots of this 3D
            there = [o for x in getattr(getattr(clip, 'scene', None), 'shots', [clip]) for o in x.people]; o = next((o for o in there if o.name == name), None)
            color, can, tall = color or (o.color if o else free_color(clip, name, there)), can or bool(o and o.can), tall or (o.tall if o else 170)
        s.color, s.can, s.tall = (p['paint'], (clip.video, name) == (1, 'him'), p['tall']) if p else (color, can, tall); k = (s.tall - 29.5) / 147.5
        s.clip, s.name, s.y = clip, name, y
        s.shin, s.thigh, s.body = 47 * k, 44 * k, 56.5 * k
        s.wide, s.deep, s.upper, s.fore = *((42, 25) if s.can else (40 * k, 23 * k)), 29 * k, 35 * k
        s.pos, s.yaw, s.sits, s.high = Line(V(at[0], y, at[1])), Line(face, True), Line(sit), None   # high: of the seat, else a chair that fits them
        s.pitch, s.nods, s.look = Line(0), Line(3), Line(s.at_other, True)
        s.arms, s.walks, s.extra, s.beds = {}, [], [], []; s.tilts = []; s.turns, s.paths, s.key_, s.busy_, s.memo_, s.rest_ = [], [], None, 0, {}, {k: Hand(s, k) for k in (1, -1)}
    posed, held, release, lows, tops, left = False, None, None, (), None, None; bent = False   # bent: c.ends has them leaning. left: where they were on a bed, before which change
    on, out = None, None   # what they ride in; where they get up to from a table
    riders = ()   # the animals they ride: (animal, up from, up at, [down from, down at])
    def rides(s, thing, t0=0, sit=True):
        """In or on something that moves, from t0 on: they go where it goes. c.loose('car') is the car of the room, and its put() drives it away. sit=False: they stand, as on a skateboard.
        An animal: they sit on its back from t0 on and go where it goes, until gets_off(t0, t1)."""
        if isinstance(thing, Animal) and s.clip.filmed: raise SystemExit(f'{s.name}.rides({thing.name}) is for clips only. In a filmed shot {s.name} is where the video has them: leave it out, and give {thing.name} the same way')
        if isinstance(thing, Animal): u = (max(0, t0 - 0.6), t0) if t0 > 0.1 else (0, 0); s.riders = (*s.riders, (thing, *u, [])); s.pos.to(u[1], u[1], thing.pos); s.yaw.to(*u, thing.yaw); thing.yaw.whole = True; return s.gaze(*u, 0)
        s.on = (thing, t0); thing.parts = [y for x in thing.parts for y in (windows(x) if x.get('color') == CABIN and min(x.get('box', [0])) > 6 else [x])]   # a roof and posts are open already
        if sit and s.sits(t0) < 0.5: s.sit(t0 - 0.5, t0) if t0 > 0.6 else setattr(s.sits, 'v', 1)
        return s
    def gets_off(s, t0, t1, to=None):
        """Down from the animal, beside it at t1 or at `to` (x, z). Then they can walk on."""
        if not s.rides_at(t0): raise SystemExit(f'{s.name} rides no animal at {t0} s, so there is nothing to get off from. First {s.name}.rides(horse, {max(0, t0 - 2):.1f})')
        a = s.rides_at(t0); s.riders[-1][3].extend((t0, t1)); s.pos.to(t0, t0, lambda t, y=s.y: (lambda p: V(p[0], y, p[1]))(to or a.beside(t1))); s.yaw.to(t0, t0, lambda t: a.yaw(t0)); return s
    def rides_at(s, t): return next((a for a, _, u, off in s.riders if u <= t and not (off and t > off[0])), None)
    def mounted(s, q, t):
        """The same frame up on the back of the animal. Up and down is one straight move."""
        for a, u0, u1, off in s.riders:
            k = ease(u0, u1, t) * (1 - ease(*off, t) if off else 1)
            if k <= 0: continue
            h = a.frame(t); f, r = h['f'], h['r']; hip = h['mid'] + h['bu'] * (a.thick / 2 + s.deep * 0.33); top = turned(h['yaw'], s.pitch(t), 0)[1]; neck = hip + top * s.body; legs = {j: (p, p + f * s.thigh, p + f * s.thigh - UP * s.shin) for j in (1, -1) for p in [hip + r * (j * s.wide / 4)]}
            q = blend(q, dict(q, yaw=h['yaw'], f=f, r=r, hip=hip, neck=neck, top=top, bend=angles(r, top, r.cross(top)), thigh=90, legs=legs, head=neck + put(turned(*q['face']), V(0, 15, 0))), k)
        return q
    def rode(s, p, t):
        if not s.on or t <= s.on[1]: return p
        x, t0 = s.on; return x.pos(t) + put(turned((x.rot(t) - x.rot(t0))[0], 0, 0), p - x.pos(t0))
    def here(s, t): return s.rode(s.pos(t), t)
    def riding(s, q, t):
        if not s.on or t <= s.on[1]: return q
        x, t0 = s.on; d = (x.rot(t) - x.rot(t0))[0]; M = turned(d, 0, 0); go = lambda p: s.rode(p, t)
        return dict(q, **{k: go(q[k]) for k in ('feet', 'hip', 'mid', 'neck', 'head') if k in q}, **{k: put(M, q[k]) for k in ('f', 'r', 'top', 'up') if k in q}, yaw=q['yaw'] + d, face=q['face'] + V(d, 0, 0), **({'legs': {k: tuple(go(p) for p in leg) for k, leg in q['legs'].items()}} if 'legs' in q else {}), **({'bend': q['bend'] + V(d, 0, 0)} if q.get('bend') else {}))
    def at_other(s, t):
        o = next((p for p in s.clip.people if p is not s), None)
        if o and (s.rides_at(t) is o or o.rides_at(t) is s): return s.yaw(t)   # one on the other: straight ahead
        return yaw_to(s.pos(t), o.here(t)) if o else s.yaw(t)
    # what they do. Times are in seconds.
    def toward(s, to, was):
        """The degrees to somebody, a thing or a point. What is in their own hand moves with them: for that they stay as they `was`."""
        def there(t):
            if there in s.OPEN: return was(t)
            s.OPEN.append(there)
            try: return yaw_to(s.pos(t), spot2(to)(t))
            finally: s.OPEN.pop()
        return there
    def turn(s, t0, t1, to):
        if 'look' in s.held: s.gaze(t0, t1, 0)
        was = Line(s.yaw.v, True); was.c = [*s.yaw.c]; s.yaw.to(t0, t1, to if isinstance(to, (int, float)) or callable(to) and not isinstance(to, (Person, Thing)) else s.toward(to, was)); return s
    def gaze(s, t0, t1, to):
        """Where they look: someone, a thing, a point (x, z), or degrees from straight ahead."""
        def there(t):
            if there in s.OPEN: return s.yaw(t)  # something in their own hand moves with them: it is straight ahead
            s.OPEN.append(there)
            try: return yaw_to(s.pos(t), spot2(to)(t))
            finally: s.OPEN.pop()
        if 'nod' in s.held: s.nod(t0, t1, 3)
        s.held = set(); s.look.to(t0, t1, (lambda t: s.yaw(t) + to) if isinstance(to, (int, float)) else there); return s
    held = frozenset()   # how the head was at the end of the clip before: so until this list turns it
    def nod(s, t0, t1, deg): s.held = s.held - {'nod'}; s.nods.to(t0, t1, deg); return s   # more is down
    def yes(s, t0, t1): s.turns.append((t0, t1, lambda u: V(0, 8 - 10 * math.cos(u * 9), 0))); return s   # nods, and the head comes up again
    def no(s, t0, t1): s.turns.append((t0, t1, lambda u: V(22 * math.sin(u * 8.5), 0, 0))); return s
    def lean(s, t0, t1, deg): s.pitch.to(t0, t1, deg); return s  # more is forward
    def lies_down(s, t0=0, t1=0, **k): return s.lies(t0, t1, **k) or s
    def leans_over(s, t0=0, t1=0, to=None, deg=35):
        """Bends over somebody, a thing or a point: turns there, the body forward, the head down. gets_up(t0, t1) ends it."""
        if to is not None: s.turn(t0 - 0.2, t1, to); s.gaze(t0 - 0.2, t1, to)
        return s.lean(t0, t1, deg).nod(t0, t1, 20)
    def looks_up(s, t, to, first=None, down=30):
        """Looks down from the beginning, before them or at `first`, and from t on up at `to`."""
        known = []
        def deg(_):   # worked out when the scene is, not while the list still runs: who they look up at may be measured
            if not known and isinstance(to, Person): known.append(0); a, b = s.frame(t + 0.5)['head'], to.frame(t + 0.5)['head']; known[0] = max(-30, min(30, math.degrees(math.atan2(a[1] - b[1], math.hypot(a[0] - b[0], a[2] - b[2])))))
            return known[0] if known else 0
        s.gaze(0, 0, 0 if first is None else first); s.nod(0, 0, down); s.gaze(t, t + 0.5, to); return s.nod(t, t + 0.5, deg)
    def turns_to(s, t0, t1, to):
        """For these seconds only: turns to somebody, a thing, a point or degrees, then is as before again; until the end of the clip: they stay turned. Who sits turns the head, and the body only a little: the legs stay."""
        def was(x): y = Line(x.v, True); y.c = [*x.c]; return y
        yaw, look = was(s.yaw), was(s.look)
        if s.sits(t0) > 0.5:
            aim = (lambda t: to) if isinstance(to, (int, float)) else s.toward(to, yaw)
            s.turn(t0, t0 + 0.8, lambda t: yaw(t) + max(-20, min(20, near_way(aim(t) - yaw(t))))); s.look.to(t0 - 0.1, t0 + 0.5, aim)
        else: s.turn(t0, t0 + 0.8, to); s.gaze(t0 - 0.1, t0 + 0.5, 0 if isinstance(to, (int, float)) else to)
        if t1 < s.clip.long - 0.1: s.yaw.to(t1 - 0.8, t1, yaw); s.look.to(t1 - 0.6, t1, look)
        return s
    def leans_to(s, t0, t1, to=None, deg=22):
        """The same with the upper body: leans to somebody or, without `to`, forward, and is upright again at t1. Who sits leans over sideways and the legs stay."""
        if to is not None and s.sits(t0) > 0.5:
            look = Line(s.look.v, True); look.c = [*s.look.c]; s.gaze(t0 - 0.2, t0 + 0.4, to); end = t1 >= s.clip.long - 0.1; s.tilts = [*s.tilts, (t0, t1 + 9 if end else t1, to, min(deg, 14))]
            if not end: s.look.to(t1 - 0.6, t1, look)
            return s
        if to is not None: s.turns_to(t0 - 0.2, t1 + 0.2, to)
        s.lean(t0, t0 + 0.8, deg); return s if t1 >= s.clip.long - 0.1 else s.lean(t1 - 0.8, t1, 0)
    def tilted(s, q, t):
        for t0, t1, to, deg in s.tilts:
            w = ease(t0, t0 + 0.8, t) - ease(t1 - 0.8, t1, t)
            if w <= 0 or 'up' in q: continue
            T = q['top']; g = way(yaw_to(q['hip'], spot2(to)(t))); g = (g - T * g.dot(T)).unit(); x = math.radians(deg * w); T = T * math.cos(x) + g * math.sin(x); z = (q['f'] - T * q['f'].dot(T)).unit(); neck = q['hip'] + T * s.body
            q = dict(q, top=T, neck=neck, head=neck + put(turned(*q['face']), V(0, 15, 0)), bend=angles(T.cross(z), T, z))
        return q
    # down on the ground, and up again. Without times: all the time
    def low(s, kind, t0, t1, y): t1 = 0 if t0 <= 0 and t1 <= 0.2 else t1; s.posed = True; s.lows = [*s.lows, (t0, t1, kind, y)]; return s
    def kneels(s, t0=0, t1=0): return s.low('kneel', t0, t1, 0)
    def crouches(s, t0=0, t1=0): return s.low('crouch', t0, t1, 0)
    def sits_on_floor(s, t0=0, t1=0): return s.low('floor', t0, t1, 0)
    def cross_legged(s, t0=0, t1=0, y=None): return s.low('cross', t0, t1, y)   # on the bed or sofa they are on, else on the floor
    def sits_down(s, t0, t1): return s.sit(t0, t1)
    def gets_up(s, t0, t1, to=None):
        """From sitting, kneeling, lying or leaning over: they stand at t1, beside the bed or at `to` (x, z), and can walk on."""
        if s.held:
            q = s.held; at = V(q['hip'][0], s.y, q['hip'][2]); s.posed, s.release = True, (t0, t1)
            s.pos.v = V(to[0], s.y, to[1]) if to else (lambda t: s.free_spot(at)) if 'up' in q else at + way(q['yaw']) * (35 if q.get('thigh', 0) > 45 else 0); return s
        if s.sits(t0) > 0.5: s.stand(t0, t1)
        if s.lows and s.lows[-1][2]:
            at, (_, _, kind, y) = s.pos(t0), s.lows[-1]; high = s.bed_under(at) if y is None else y; s.low(None, t0, t1, 0)
            if high > 20 and not s.beds: s.left = (*(s.left or ()), (len(s.lows) - 1, at)); s.pos.to(t0, t0, V(to[0], s.y, to[1]) if to else lambda t: s.free_spot(at + UP * high)); s.lean(t0, t1, 0); return s.nod(t0, t1, 3)   # not up through the mattress: out at its side
        if s.beds and s.beds[-1][2]: h = s.beds[-1][2]['hip']; s.posed = True; s.beds.append((t0, t1, None)); s.pos.to(t0, t0, V(to[0], s.y, to[1]) if to else lambda t: s.free_spot(h))
        elif to: s.pos.to(t0, t1, V(to[0], s.y, to[1]))
        s.lean(t0, t1, 0); return s.nod(t0, t1, 3)
    def free_spot(s, h):
        """The nearest free spot to stand, for who lies there."""
        c = s.clip.place
        if not c: return V(h[0], s.y, h[2])
        if s.tops and s.tops[0] == (h, len(c.room)): return s.tops[1]
        L = c.walls; B = [b for n, b in s.clip.solid()]; P = [V(h[0], s.y, h[2]) + way(a) * d for d in range(40, 150, 10) for a in range(0, 360, 30)]
        p = next((p for p in P if L['left'] + 14 < p[0] < L['right'] - 14 and L['back'] + 14 < p[2] < L['front'] - 14 and not any(within(b, p + UP * k, 13) for b in B for k in (25, 60, 110))), P[0]); s.tops = ((h, len(c.room)), p); return p
    def bed_under(s, at): return max([p['at'][1] + p['box'][1] / 2 for x in (s.clip.place.room if s.clip.place else []) if x['name'] in ('bed', 'sofa', 'couch', 'mattress', 'bench', 'rug') for p, z in zip(x['parts'], prints(x)) if 'box' in p and p['at'][1] + p['box'][1] / 2 < 75 and z.near(at, 4)], default=0)
    def posing(s, q, t):
        now = q
        for n, (t0, t1, kind, y) in enumerate(s.lows):
            k = ease(t0, t1, t)
            if not k: continue
            w = q
            if kind:
                f, r = way(q['yaw']), side_of(q['yaw']); at = next((a for m, a in s.left or () if n < m), q['feet'])
                if y is None: y = s.bed_under(at)
                y += s.y; hip = V(at[0], y + HIGH.get(kind, s.thigh + 5), at[2]) - f * (8 if kind == 'crouch' else 0); top = turned(q['yaw'], q['pitch'] + (18 if kind == 'crouch' else 0), 0)[1]; neck = hip + top * s.body; z = (f - top * f.dot(top)).unit()
                w = dict(q, f=f, r=r, hip=hip, neck=neck, top=top, bend=angles(top.cross(z), top, z), thigh=90 if kind in ('floor', 'cross') else 0, legs=low_legs(kind, hip, f, r, s.wide, s.thigh, s.shin, y), head=neck + put(turned(*q['face']), V(0, 15, 0)))
            now = blend(now, w, k)
        return now
    def walk(s, t0, t1, to, then=None, face=True):
        """`to`: a point (x, z), or a list of them to go round something. Who has to turn round first does that, and then goes."""
        way_ = to if isinstance(to, list) else [to]
        if s.rides_at(t0): n = s.rides_at(t0).name; raise SystemExit(f'{s.name} rides {n} at {t0} s: {n}.walk(…) takes them along, or first {s.name}.gets_off({max(0, t0 - 0.6):.1f}, {t0})')
        if s.bent: s.bent = False; s.lean(t0, t0 + 0.6, 0)   # nobody walks off bent over
        if s.out: s.out[0][0] = min(s.out[1], key=lambda p: math.hypot(p[0] - way_[0][0], p[2] - way_[0][1])); s.out = None
        a = s.pos(t0); path = [a] + [V(q[0], q[2] if len(q) > 2 else s.y, q[-1] if len(q) < 3 else q[1]) for q in way_]; b = path[-1]; s.y = b[1]
        if len(path) > 2: path = rounded(path)
        far = long_of(path); first = yaw_to(path[0], next((q for q in path if (q - a).long() > 20), b)); off = abs(near_way(first - s.yaw(t0))) if face else 0
        go = min(t0 + (off / 260 if off > 60 and t0 > 0 else 0), t0 + (t1 - t0) * 0.4); ramp = min(0.45, (t1 - go) / 3)
        def done(t): u, e = max(0, min(t1 - go, t - go)), t1 - go; return far * ((u * u / 2 / ramp if u < ramp else u - ramp / 2 if u < e - ramp else e - ramp - (e - u) ** 2 / 2 / ramp) / (e - ramp))
        s.pos.to(t0, t0, lambda t: on_path(path, done(t))[0] if far > 1 else b); s.walks.append((t0, t1, a, b)); s.paths.append((go, t1, far))
        if face and far > 5: s.turn(t0 - 0.15, t0 + 0.4, lambda t: on_path(path, min(far - 1, done(t) + 12))[1] or 0); s.gaze(t0, t0 + 0.4, 0)
        if then is not None: s.turn(t1 - 0.4, t1 + 0.3, then); s.gaze(t1 - 0.6, t1, then if not isinstance(then, (int, float)) else 0)
        return s
    def sit(s, t0, t1): s.sits.to(t0, 0 if t0 <= 0 and t1 <= 0.2 else t1, 1); return s
    def stand(s, t0, t1):
        if t1 > t0 and s.clip.place and not s.on:
            f, at = way(s.yaw(t0)), s.pos(t0); free = s.aside(at, at - f * s.thigh, V(f[2], 0, -f[0]))   # at a table: not up through its top, but out at the side
            if free: go = [free[0]]; s.pos.to(t0 + 0.1, t1, lambda t: go[0]); s.out = (go, free)
        s.sits.to(t0, t1, 0); return s
    def covers(s, name, feet): return any(within(p, V(feet[0], s.y + h, feet[2]), 8) for x in s.clip.place.room if x['name'] == name for p in x['parts'] for h in (65, 80, 95))   # is this a table over their feet?
    def aside(s, feet, hip, r, half=21, seat=None):
        """Who sits here has the legs under a table: the free spots to the left and right of the chair. None if there is no table."""
        solid = [(x['name'], p) for x in s.clip.place.room if x['name'] not in ('ground', 'window', 'room', seat) for p in x['parts']]; L = s.clip.place.walls; at = lambda p, h: V(p[0], s.y + h, p[2])
        if half > 45 or not any(within(b, at(feet, h), 8) for _, b in solid for h in (65, 80, 95)): return None
        return [at(p, 0) for k in (1, -1) for p in [hip + r * (k * (half + 26))] if L['left'] + 14 < p[0] < L['right'] - 14 and L['back'] + 14 < p[2] < L['front'] - 14 and not any(within(b, at(p, h), 13) for _, b in solid for h in (25, 75, 120))]
    def sit_on(s, thing, t0=0, t1=0, beside=None, by=(), near=None):
        """Goes to a chair, sofa, bench or bed of the room, turns round and sits from t1 on. `beside`: next to somebody who sits there. `near`: the place nearest to a point (x, z), one end of a bench. `by`: points (x, z) to pass. Without times they sit there from the beginning."""
        c = s.clip; o = beside.frame(t1)['hip'] if beside else None; to = near; here = s.pos(t0); found = []; many = sum(x['name'] == thing for x in c.place.room) > 1
        for x in c.place.room:
            if x['name'] != thing: continue
            tops = [(p['at'][1] + p['box'][1] / 2, p, q) for p, q in zip(x['parts'], prints(x)) if 'box' in p and min(p['box'][0], p['box'][2]) >= 34]; seats = [k for k in tops if 28 <= k[0] <= 80]
            if not seats: continue
            high, part, q = max(seats, key=lambda k: k[0]); u, w = V(q.x, 0, q.z), V(-q.z, 0, q.x)
            sides = ((u, w, q.hu, q.hv), (u * -1, w, q.hu, q.hv), (w, u, q.hv, q.hu), (w * -1, u, q.hv, q.hu)); shut = [any(p['at'][1] + p.get('box', (0, 0, 0))[1] / 2 > high + 12 and k.near(q.mid + f * (deep - 3), 4) for p, k in zip(x['parts'], prints(x))) for f, _, deep, _ in sides]   # its back, or the head of a bed
            fronts = [shut[i ^ 1] and not shut[i] and half > deep * 0.9 and deep < 60 for i, (_, _, deep, half) in enumerate(sides)]
            for i, (f, r, deep, half) in enumerate(sides):
                if shut[i]: continue
                spare = max(0, half - 24); n = max(1, round(spare / 8))
                for j in range(-n, n + 1):
                    hip = q.mid + f * (deep - min(24, deep)) + r * (spare * j / n); feet = hip + f * s.thigh; L = c.place.walls
                    if not (L['left'] < feet[0] < L['right'] and L['back'] < feet[2] < L['front']) or any(p is not s and (p.frame(t1)['hip'] - hip - UP * p.frame(t1)['hip'][1]).long() < 46 for p in c.people): continue
                    at_table = fronts[i] and s.aside(feet, hip, r, half, thing) is not None
                    if any(within(b, feet + UP * 25, 6) for name, b in c.solid() if name != thing and not (at_table and s.covers(name, feet))): continue
                    cost = abs((V(o[0], 0, o[2]) - hip).long() - 54) * 3 + abs(near_way(yaw_to(V(0, 0, 0), f) - beside.yaw(t1))) if o else (feet - here).long() if t1 > t0 else (q.mid - here).long() * 3 * many   # of several chairs the nearest one
                    if to: cost = (V(to[0], 0, to[1]) - hip).long()
                    elif not o: cost += abs(j) / n * 5
                    found.append((cost + 200 * (any(fronts) and not fronts[i]), len(found), hip, feet, yaw_to(V(0, 0, 0), f), high, r, half))   # a chair or sofa is used from the front if there is room
        if not found: raise SystemExit(f'{s.name} cannot sit on {thing!r}: ' + (f'no free place on it' if any(x['name'] == thing for x in c.place.room) else 'it is not in this room, which has ' + ', '.join(sorted({x['name'] for x in c.place.room}))))
        _, _, hip, feet, face, high, r, half = min(found); s.high = high + 5
        if t1 <= t0: s.pos.v, s.yaw.v, s.sits.v = V(feet[0], s.y, feet[2]), face, 1; return s
        free = s.aside(feet, hip, r, half, thing); there = t1 - min(0.9, (t1 - t0) / 2)
        if free: p = min(free, key=lambda p: (p - (V(by[-1][0], 0, by[-1][1]) if by else here)).long()); s.walk(t0, there, [*by, (p[0], p[2])], then=face); s.pos.to(there, t1 - 0.1, V(feet[0], s.y, feet[2])); s.gaze(t1 - 0.4, t1, beside or 0); return s.sit(there, t1)   # at a table: from the side, not through its top
        front = feet + way(face) * 22; s.walk(t0, there, [*by, *([(front[0], front[2])] if way(face).dot(here - feet) < 20 else []), (feet[0], feet[2])], then=face); s.gaze(t1 - 0.4, t1, beside or 0); return s.sit(there, t1)
    def takes(s, x, t, side=-1, to='front'):
        """Takes a thing from where it stands: the hand is there at t, and then brings it `to`. side 0: with both hands."""
        at = x.pos(t)
        for k in ((1, -1) if side == 0 else (side,)): s.hand(k, t - 0.7, t, lambda u, k=k: at + s.frame(u)['r'] * (k * 9 if side == 0 else 0)); s.hand(k, t + 0.1, t + 0.8, to)
        s.gaze(t - 0.9, t - 0.5, x); return x.hold(t, s, side) and s
    def lays(s, x, t, at):
        """Lays or puts down at `at` (x, y, z) what they hold. It stays there."""
        held = x.by[1] if x.by else -1; at = V(at); s.gaze(t - 0.9, t - 0.5, (at[0], at[2]))
        for k in ((1, -1) if held == 0 else (held,)): s.hand(k, t - 0.7, t, lambda u, k=k: at + s.frame(u)['r'] * (k * 9 if held == 0 else 0)); s.hand(k, t + 0.2, t + 0.9, 'rest')
        x.put(t, t + 0.05, at, (0, 0, 0)); x.by = None; return s
    def lies(s, t0, t1, y=0, head=0, on='back', up=0, bend=0, at=None, looks=None, legs=None):
        """They lie down from t0, and lie from t1 (0, 0: all the time); once more is a turn in bed or getting further up. y: how high the bed is, 0 is the floor. at: the hips (x, z), else where they stand.
        head: where the head is, seen from the hips: degrees, or a point (x, z). on: 'back', 'front', 'left' or 'right' side. up: degrees the chest is raised (on the elbows 35, against a pillow 50).
        bend: knees, 0 is straight; on the front the feet go up. looks: (turn, down) in the room. legs: they go straight on from the body, or away from these degrees."""
        a = V(at[0], 0, at[1]) if at else s.pos(t1); s.lay = dict(y=y, head=head if isinstance(head, (int, float)) else yaw_to(a, V(head[0], 0, head[1])), on=on, up=up, bend=bend, at=(a[0], a[2]), **({'legs': legs} if legs is not None else {})); d = way(head if isinstance(head, (int, float)) else yaw_to(a, V(head[0], 0, head[1]))); k, b = math.radians(up), math.radians(bend)
        if on in ('left', 'right'): top, f, thick = d, (UP if on == 'right' else UP * -1).cross(d), s.wide / 2
        else: n = 1 if on == 'back' else -1; top, f, thick = d * math.cos(k) + UP * math.sin(k), (UP * math.cos(k) - d * math.sin(k)) * n, s.deep / 2
        e = d if legs is None else way(legs)
        if on == 'front': upper, lower = e * -1, UP * math.sin(b) - e * math.cos(b)
        else: g = UP if on == 'back' else f if legs is None else (UP if on == 'right' else UP * -1).cross(e); upper, lower = g * math.sin(b / 2) - e * math.cos(b / 2), g * -math.sin(b / 2) - e * math.cos(b / 2)
        if looks: M = turned(*looks, 0); eye, crown = M[2], M[1]
        elif on == 'front': eye, crown = (d, UP) if up > 15 else (side_of(math.degrees(math.atan2(d[0], d[2]))), d)
        else: eye, crown = f, top
        s.beds.append((t0, t1, dict(hip=V(a[0], y + thick, a[2]), top=top, f=f, upper=upper, lower=lower, eye=eye, crown=crown)))
        if on == 'front' and up > 15:
            for side in (-1, 1): s.hand(side, t0, t1, lambda t, side=side: V(a[0], y + 5, a[2]) + V(d[0], 0, d[2]) * (s.body * math.cos(k) + 24) + top.cross(f) * (side * 12))
        return s
    def lying(s, q, t):
        if s.lows and 'legs' in q: q = s.posing(q, t)
        now, B = q, []
        for b in s.beds:
            if b[2]: B.append(b)
            else: now = blend(s.lain(now, t, B), q, ease(b[0], b[1], t)); B = []   # and up again
        return s.lain(now, t, B)
    def lain(s, q, t, beds):
        """The frame of someone who stands or sits, brought down to where they lie."""
        if not beds or t <= beds[0][0] and beds[0][1] > 0: return q
        th, sw = math.radians(q['thigh']), math.radians(q['swing']); M = turned(*q['face']); now = dict(hip=q['hip'], top=q['top'], f=q['f'], upper=q['f'] * math.sin(th) - UP * math.cos(th), lower=UP * -1, eye=M[2], crown=M[1])
        for t0, t1, w in beds:
            k = ease(t0, t1, t)
            if not k: continue
            _, top, f = halfturn((now['top'], now['f']), (w['top'], w['f']), k); _, crown, eye = halfturn((now['crown'], now['eye']), (w['crown'], w['eye']), k)
            now = dict(hip=now['hip'] + (w['hip'] - now['hip']) * k, top=top, f=f, crown=crown, eye=eye, upper=swing_to(now['upper'], w['upper'], k, now['f']), lower=swing_to(now['lower'], w['lower'], k, w['upper']))
        top = now['top']; r = top.cross(now['f']).unit(); f = r.cross(top); hip = now['hip']; neck = hip + top * s.body; legs = {}
        for side in (1, -1): a = hip + r * (side * s.wide / 4); b = a + now['upper'] * s.thigh; legs[side] = (a, b, b + now['lower'] * s.shin)
        y = now['crown']; x = y.cross(now['eye']).unit(); z = x.cross(y); return dict(q, yaw=math.degrees(math.atan2(f[0], f[2])), f=f, r=r, feet=V(hip[0], 0, hip[2]), hip=hip, neck=neck, top=top, up=top, thigh=90, swing=0, bend=angles(r, top, f), legs=legs, head=neck + y * 15, face=angles(x, y, z))
    def laugh(s, t0, t1): s.extra.append(lambda t: (3.5 * math.sin((t - t0) * 9) - 5) * ease(t0, t0 + 0.4, t) * (1 - ease(t1 - 0.5, t1, t))); return s
    def talk(s, t0, t1): s.extra.append(lambda t: 2.6 * math.sin((t - t0) * 6.5) * ease(t0, t0 + 0.3, t) * (1 - ease(t1 - 0.3, t1, t))); return s
    def jump(s, t0, t1, high=22): s.clip.lift.setdefault(s, []).append((t0, t1, high)); return s
    def hand(s, side, t0, t1, to):
        """side 1 is their left hand, -1 the right one. `to`: a word from HAND, (out, up, forward) from the shoulder, a V in the room, or a function of time."""
        a = s.arms.setdefault(side, Hand(s, side)); t0, t1 = (0, 0) if t1 <= t0 < 0.06 else (t0, t1)  # there from the first picture on
        a.to(t0, t1, to if isinstance(to, V) or callable(to) else (lambda t: s.reach(side, to, t))); return s
    def wave(s, t0, t1, side=1):
        s.hand(side, t0, t0 + 0.45, lambda t: s.reach(side, (17 + 9 * math.sin((t - t0) * 9), 36, 8), t)); return s.hand(side, t1 - 0.45, t1, 'rest')
    # where everything is at one moment
    def steps(s, B, Y, N):
        """How high the hips are, and the feet, from the way of the body: they stay where they step."""
        # steps: a foot lifts when it is no longer under the body and lands where the body will be in the middle of its next stand
        wide = s.wide / 4; spot_ = lambda i, k: (lambda j: (B[j] + side_of(Y[j]) * (k * wide), Y[j]))(max(0, min(N, i))); F = {k: [None] * (N + 1) for k in (-1, 1)}; feet_ = {k: spot_(0, k) for k in (-1, 1)}; up, last, down = None, 1, 0
        for i in range(N + 1):
            v = (B[min(N, i + 4)] - B[max(0, i - 4)]).long() * FINE / 8; fast = max(0, min(1, (v - 150) / 80)); hold = round(FINE * (max(0.27, min(0.38, 42 / max(v, 1))) - 0.03 * fast)); REST = 4 - round(3 * fast) # both feet stay down for a moment, hardly when they run
            if up and i >= up[2]: feet_[up[0]] = up[4]; last = up[0]; up = None; down = i
            stands = (B[min(N, i + hold)] - B[i]).long() < 2 and (B[i] - B[max(0, i - 4)]).long() < 1
            if i < down + REST: pass
            elif not up and stands: # small turns: head and body only. After a big one, or after a walk, one foot and then the other, and then they stay
                own = {k: (feet_[k][0] - B[i] - side_of(feet_[k][1]) * (k * wide)).long() for k in (-1, 1)}; new = min(N, i + hold + 24); far_ = {k: abs(near_way(feet_[k][1] - Y[i])) for k in (-1, 1)}; k = -last
                for k in (-last, last):
                    if own[k] > 4 or far_[k] > TURN or (abs(near_way(feet_[k][1] - feet_[-k][1])) > 8 and far_[k] > far_[-k]): up = (k, i, i + hold, feet_[k], (B[new] + side_of(Y[new]) * (k * wide), Y[new])); break
            elif not up:
                off = {k: (feet_[k][0] - spot_(i + hold, k)[0]).long() + abs(near_way(feet_[k][1] - spot_(i + hold, k)[1])) * 0.35 for k in (-1, 1)}; k = -last if off[-last] > 5 else last
                if off[k] > 5: up = (k, i, i + hold, feet_[k], spot_(i + hold + hold // 2 + REST, k))
            for k in (-1, 1): F[k][i] = (feet_[k][0], 0.0)
            if up: k, a, b, p, q = up; u = (i - a) / (b - a); F[k][i] = (p[0] + (q[0] - p[0]) * ease(0, 1, u), (9 + 11 * fast) * math.sin(math.pi * u) * min(1, (q[0] - p[0]).long() / 30 + 0.12))
        full = (s.shin + s.thigh) * 0.9988; H = []
        for i in range(N + 1):
            H.append(min(h + math.sqrt(max(400, full * full - (F[k][i][0] - B[i] - side_of(Y[i]) * (k * wide)).long() ** 2)) for k in (-1, 1) for h in [F[k][i][1]]))
        low = [max(full * 0.94, min(H[max(0, i - 5):i + 6])) for i in range(N + 1)]; return soft(low, 3), F # setting off at a run, the foot behind leaves the floor: nobody ducks for it
    def swinging(s, side, t):
        q = s.frame(t); go = (q['legs'][-side][2] - q['feet']).dot(q['f']); run = q['run']; return s.reach(side, (9 - 3 * run, -61 + abs(go) * 0.12 + run * (25 + go * 0.15), 4 + go * (0.55 - 0.1 * run) + 16 * run), t)
    def plan_(s):
        """The body, the feet and the head for the whole clip, 48 times a second."""
        N = round(s.clip.long * FINE) + FINE; T = [i / FINE for i in range(N + 1)]; s.busy_ = 1; P, W, K = [s.pos(t) for t in T], [s.yaw(t) for t in T], [s.sits(t) for t in T]; yaw, Y = W[0], []
        for w in W: yaw += max(-260 / FINE, min(260 / FINE, near_way(w - yaw))); Y.append(yaw)
        Y = soft(Y, 5); B, D, seat, hips = [], V(0, 0, 0), None, []; far = [0]
        for p, q in zip(P, P[1:]): far.append((q - p).long())
        for i in range(N + 1): # who sits turns on the seat: the hips stay, the feet go round
            if K[i] > 0 and seat is None: j = next((j for j in range(i, N) if K[j] >= K[j + 1]), N); seat = P[j] + D - way(Y[j]) * s.thigh
            if K[i] > 0: D = seat + way(Y[i]) * s.thigh - P[i] if K[i] > 0.98 else D
            else: seat = None; D = D * max(0, 1 - far[i] / 25) # and after that the next steps bring them back to their way
            B.append(P[i] + D); hips.append(seat)
        s.B_, s.Y_, s.K_, s.S_ = soft(B, 2), Y, K, hips; s.H_, s.F_ = s.steps(s.B_, Y, N); s.busy_ = 2; s.memo_ = {}; g, G = None, []
        for i in range(N + 1): # a head is never faster than a head can be
            q = neck_turn(s.look(T[i]) - Y[i]); g = q if g is None else g + max(-260 / FINE, min(260 / FINE, q - g)); G.append(g)
        s.G_ = soft(G, 3); s.busy_ = 0; s.memo_ = {}
    def frame(s, t):
        key = tuple(len(x) for x in (s.pos.c, s.yaw.c, s.sits.c, s.look.c, s.walks, *(l for a, *_ in s.riders for l in (a.pos.c, a.yaw.c))))
        if s.busy_ == 1: return s.rough(t)
        if not s.busy_ and key != s.key_:
            open_, s.OPEN[:] = s.OPEN[:], []   # it is kept for whoever asks next: no simpler answers in it
            try: s.plan_()
            finally: s.OPEN[:] = open_
            s.key_ = key
        i = max(0, min(len(s.B_) - 1, round(t * FINE))); B, yaw, k = s.B_, s.Y_[i], s.K_[i]; f, r = way(yaw), side_of(yaw); hop = UP * sum(h * math.sin(math.pi * (t - a) / (b - a)) for a, b, h in s.clip.lift.get(s, []) if a < t < b)
        v = (B[min(len(B) - 1, i + 4)] - B[max(0, i - 4)]).long() * FINE / 8; run = max(0, min(1, (v - 150) / 80)); feet = B[i] + hop; hip = feet + UP * s.H_[i]; extra = sum(e(t) for e in s.extra); bend = 22 * math.sin(math.pi * k)
        if k: hip = hip + (s.S_[i] + UP * (s.high or s.shin) + hop - hip) * k
        pitch = s.pitch(t) + extra + bend + min(4, v / 35) + 6 * run; top = turned(yaw, pitch, 0)[1]; neck = hip + top * s.body; look = yaw + (0 if s.busy_ else s.G_[i]); face = V(look, s.nods(t) + s.pitch(t) * 0.5 + bend * 0.4 + extra * 1.5, 0) + sum((w(t - a) * (ease(a, a + 0.25, t) * (1 - ease(b - 0.3, b, t))) for a, b, w in s.turns if a < t < b), V(0, 0, 0)); legs = {}
        for j in (-1, 1):
            a = hip + r * (j * s.wide / 4); p, h = s.F_[j][i]; c = p + UP * h + hop; d = c - a; long = max(8, min(d.long(), (s.shin + s.thigh) * 0.9999)); d = d.unit(); c = a + d * min(long, (c - a).long()); x = (s.thigh ** 2 - s.shin ** 2 + long ** 2) / 2 / long; o = (f - d * f.dot(d)).unit()
            legs[j] = (a, a + d * x + o * math.sqrt(max(0, s.thigh ** 2 - x * x)), c)
        return s.mounted(s.riding(s.tilted(s.lying(dict(yaw=yaw, f=f, r=r, feet=feet, hip=hip, neck=neck, pitch=pitch, thigh=90 * k, swing=0, top=top, legs=legs, run=run, head=neck + put(turned(*face), V(0, 15, 0)), face=face), t), t), t), t)
    def line(s, q):
        """The body as a line of points, and how far it goes to each side of it."""
        L = q.get('legs'); return ([(L[1][k] + L[-1][k]) * 0.5 for k in (2, 1)] if L else [q['feet']]) + [q['hip'], q['neck'], q['head']], s.deep / 2
    def rough(s, t):
        yaw, k = s.yaw(t), s.sits(t); f, r = way(yaw), side_of(yaw)
        swing = 0
        for t0, t1, a, b in s.walks:
            if t0 < t < t1:
                far, go = (b - a).long(), ease(t0, t1, t); fast = 6 * ((t - t0) / (t1 - t0)) * (1 - (t - t0) / (t1 - t0)) * far / (t1 - t0)
                swing = 19 * min(1, fast / 90) * math.sin(go * far / 122 * 2 * math.pi)
        hop = sum(h * math.sin(math.pi * (t - a) / (b - a)) for a, b, h in s.clip.lift.get(s, []) if a < t < b)
        thigh = math.radians(90 * k); sw = math.radians(swing); feet = s.pos(t) + UP * hop
        hip = feet + UP * ((s.shin + s.thigh * math.cos(thigh)) * math.cos(sw)) - f * (s.thigh * math.sin(thigh))
        extra = sum(e(t) for e in s.extra); pitch = s.pitch(t) + extra + 16 * math.sin(math.pi * k)
        top = turned(yaw, pitch, 0)[1]; neck = hip + top * s.body
        look = yaw + neck_turn(s.look(t) - yaw); face = V(look, s.nods(t) + pitch * 0.5 + extra, 0)
        return s.tilted(s.lying(dict(yaw=yaw, f=f, r=r, feet=feet, hip=hip, neck=neck, pitch=pitch, thigh=90 * k, swing=swing, top=top, head=neck + put(turned(*face), V(0, 15, 0)), face=face), t), t)
    def shoulder(s, side, q): return q['neck'] + q['r'] * (side * (s.wide / 2 - 1)) - q['top'] * 7
    def reach(s, side, to, t):
        q = s.frame(t)
        if to == 'rest' and 'run' in q and 'up' not in q: # a hand with nothing to do swings, or lies in the lap
            go = (q['legs'][-side][2] - q['feet']).dot(q['f']) * (1 - q['thigh'] / 90); run, k = q['run'], q['thigh'] / 90; to = V(9 - 3 * run, -61 + abs(go) * 0.12 + run * (25 + go * 0.15), 4 + go * (0.55 - 0.1 * run) + 16 * run); to = to + (V(-8, -36, 25) - to) * k
        out, up, go = s.HAND[to] if isinstance(to, str) else to; k = (s.tall - 29.5) / 147.5
        return s.shoulder(side, q) + q['r'] * (side * out * k) + q.get('up', UP) * (up * k) + q['f'] * (go * k)
    def arm(s, side, t):
        """Shoulder, elbow and palm."""
        q = s.frame(t); a = s.shoulder(side, q); d = (s.arms.get(side) or s.rest_[side])(t) - a; near = d.long(); d = d if near >= 18 else d + (q['f'] * 0.8 + q['r'] * (side * 0.6)) * (18 - near); long = min(d.long(), (s.upper + s.fore) * 0.995); d = d.unit()
        x = (s.upper ** 2 - s.fore ** 2 + long ** 2) / 2 / long; h = math.sqrt(max(0, s.upper ** 2 - x * x))
        p = q['r'] * (side * 0.45) - q.get('up', UP) - q['f'] * 0.35; p = (p - d * p.dot(d)).unit(); return a, a + d * x + p * h, a + d * long
    def palm(s, side, t): return s.arm(side, t)[2]
    def grip(s, side, t): a, b, c = s.arm(side, t); return c - (c - b).unit() * 3  # a little inside the hand, so that it looks held
    def blocks(s):
        T = s.clip.times; Q = [s.frame(t) for t in T]; w = s.wide / 2 - 0.8; block = lambda size: person_block(s.color, size, s.can)
        for z in (0, 1): yield person_block(s.color, (s.wide, r1(s.body), s.deep), s.can, (12, 10, r1(s.body / 2 - 14))) if z == 0 else head_block(s.color, s.can), \
            [q['hip'] + q['top'] * (s.body / 2) if z == 0 else q['head'] for q in Q], [q.get('bend') or V(q['yaw'], q['pitch'], 0) if z == 0 else q['face'] for q in Q]
        for side in (-1, 1):
            up, low = [], []; level = [any('legs' in q and abs((q['legs'][side][k] - q['legs'][side][k + 1]).unit().dot(q['f'])) > 0.85 for q in Q) for k in (0, 1)]
            for q in Q:
                if 'legs' in q:  # measured: hip, knee and floor of each leg. One that points forward has no front of its own: there the hips say how it is turned
                    a, b, c = q['legs'][side]; leg = lambda a, b, by_hip: ((a + b) * 0.5, frame(q.get('side', q['r']), a - b)) if by_hip else along(a, b, a + q['f'] * 99); up.append(leg(a, b, level[0])); low.append(leg(b, c, level[1])); continue
                hip = q['hip'] + q['r'] * (side * s.wide / 4); a = q['thigh'] + side * q['swing']; b = side * q['swing']
                bone = lambda deg: q['f'] * math.sin(math.radians(deg)) - UP * math.cos(math.radians(deg)); knee = hip + bone(a) * s.thigh
                up.append((hip + bone(a) * (s.thigh / 2), V(q['yaw'], -a, 0))); low.append((knee + bone(b) * (s.shin / 2), V(q['yaw'], -b, 0)))
            for long, line in ((s.thigh, up), (s.shin, low)): yield block((r1(w), r1(long + 4), r1(s.deep * 0.66))), [x[0] for x in line], [x[1] for x in line]
        for side in s.arms if getattr(s.clip, 'filmed', True) else (-1, 1):
            J = calm([s.arm(side, t) for t in T], s.clip.hz)
            for k, long, thick in ((0, s.upper, 9.5), (1, s.fore, 8.5)):
                L = [along(j[k], j[k + 1], (j[k] + j[k + 1]) * 0.5 + q['f'] + q['r'] * 0.01) for j, q in zip(J, Q)]
                if any(abs((j[k] - j[k + 1]).unit().dot(q['f'])) > 0.85 for j, q in zip(J, Q)) and any(apart(turned(*x[1]), turned(*y[1])) > 20 for x, y in zip(L, L[1:])): L = arm_line([(j[k], j[k + 1]) for j in J], L[0][1])
                yield block((thick, r1(long + 3), thick)), [x[0] for x in L], [x[1] for x in L]

def calm(J, hz, most=300):
    """Shoulder, elbow and palm over time. Where a hand passes close to the shoulder the elbow could swing round in one picture: it takes its time, and the hand stays where it is."""
    out, far = [], math.radians(most / hz)
    for a, b, c in J:
        y = (c - a).unit(); m = a + y * (b - a).dot(y); h = b - m
        if out and h.long() > 1:
            q, e, w = out[-1]; p = e - q; p = p - y * p.dot(y)
            if p.long() > 1:
                p, n = p.unit(), h.unit(); k = math.atan2(p.cross(n).dot(y), p.dot(n))
                if abs(k) > far: k = math.copysign(far, k); b = m + (p * math.cos(k) + y.cross(p) * math.sin(k)) * h.long()
        out.append((a, b, c))
    return out
def arm_line(ends, first):
    """Middle and turn of an arm that points forward at some moment: it never rolls more than its way asks for."""
    z = turned(*first)[2]; out = []
    for a, b in ends: y = (a - b).unit(); z = z - y * z.dot(y); z = (z if z.long() > 0.05 else V(0, 1, 0) - y * y[1]).unit(); out.append(((a + b) * 0.5, angles(y.cross(z), y, z)))
    return out

SIDE = {'left': 1, 'right': -1}   # which side of theirs is down
class Animal(Person):
    """A character on four legs, in blocks: body, head with two eyes, four legs, a tail. walk, turn, gaze and nod as people do; sit, lies, stand and jump. high: how high its back is, long: from chest to tail. neck=1: longer legs and a neck, as a horse has."""
    def __init__(s, clip, name, at, face=0, high=None, long=None, lies=0, neck=0, **k):
        super().__init__(clip, name, at, face, **k); s.horse = bool(neck); big, body = (1, 0.34) if s.horse else (0.75, 0.42)
        s.high = high or s.tall * big; s.length = long or s.high * (1.1 if s.horse else 1.3); s.thick = min(s.high * body, s.length * 0.42); s.leg = s.high - s.thick; s.size = s.thick * (0.7 if s.horse else 0.72); s.wide = s.thick * 0.9; s.tip = Line(SIDE.get(lies, 0)); s.flat = Line(0 if lies in SIDE else lies)
    def sit(s, t0=0, t1=0): z = 0 if t0 <= 0 and t1 <= 0.2 else t1; s.flat.to(t0, z, 0); s.tip.to(t0, z, 0); return super().sit(t0, t1)   # front up, back down
    def lies(s, t0=0, t1=0, on=None, **k):
        """on: 'left' or 'right', the side they lie on. Without it four legs lie on the belly, a block on its back."""
        if on not in (None, *SIDE): raise SystemExit(f"{s.name} lies on its side with on='left' or on='right'; without on {'on its back' if isinstance(s, Character) else 'on its belly'}")
        if k: raise SystemExit(f'{s.name} is an animal: {s.name}.lies(t0, t1) has no {", ".join(k)}. Where and which way it lies is at=, face= and y= of animal(…)')
        z = 0 if t0 <= 0 and t1 <= 0.2 else t1; s.flat.to(t0, z, int(not on)); s.tip.to(t0, z, SIDE.get(on, 0)); return s
    def tipped(s, q, t):
        """The same frame, fallen over to one side around where it stands."""
        k = s.tip(t); a = math.radians(-90 * k); f = q['f']; go = lambda v: v * math.cos(a) + f.cross(v) * math.sin(a) + f * (f.dot(v) * (1 - math.cos(a)))
        if not k: return q
        foot = q['feet']; up = UP * (s.wide / 2 * abs(math.sin(a))); turn = lambda x: angles(*(go(v) for v in turned(*x)))
        return dict(q, **{n: foot + up + go(q[n] - foot) for n in ('hip', 'mid', 'neck', 'head')}, **{n: go(q[n]) for n in ('r', 'bu', 'bf')}, face=turn(q['face']), bend=turn((q['yaw'], q['pitch'], 0)), over=(go, turn), side='left' if k > 0 else 'right', lies=max(q['lies'], abs(k)))
    lies_down = lies
    def stand(s, t0, t1): s.sits.to(t0, t1, 0); s.flat.to(t0, t1, 0); s.tip.to(t0, t1, 0); return s
    gets_up = stand
    def walk(s, t0, *a, **k):
        if max(s.sits(t0), s.flat(t0), abs(s.tip(t0))) > 0.5: s.stand(t0, t0 + 0.4)
        return super().walk(t0, *a, **k)
    def jump(s, t0, t1, high=None): return super().jump(t0, t1, high or s.high * 0.6)   # a walk under it goes on
    def rides(s, thing, t0=0, sit=True):
        if isinstance(thing, Animal): raise SystemExit(f'{s.name} is an animal and rides no other: {s.name}.walk(…) beside {thing.name}')
        return super().rides(thing, t0, sit)
    def line(s, q): return [q['mid'] - q['bf'] * (s.length / 2), q['mid'] + q['bf'] * (s.length / 2)], s.wide / 2
    def beside(s, t=0): p = s.pos(t) + side_of(s.yaw(t)) * (s.wide / 2 + 34); return p[0], p[2]   # (x, z) at its left side, where somebody gets on and off
    def side_look(s, t):
        """How far the head is turned. As with people, it is never faster than a head can be."""
        key = tuple(len(x) for p in s.clip.people for x in (p.pos.c, p.yaw.c, p.look.c, p.riders, *(r[3] for r in p.riders)))
        if key != getattr(s, 'key_', None):
            s.key_, s.G_, g = key, [], None
            for i in range(round(s.clip.long * FINE) + FINE + 1): q = neck_turn(s.look(i / FINE) - s.yaw(i / FINE)); g = q if g is None else g + max(-260 / FINE, min(260 / FINE, q - g)); s.G_.append(g)
        return s.G_[max(0, min(len(s.G_) - 1, round(t * FINE)))]
    def frame(s, t):
        yaw, k, m = s.yaw(t), s.sits(t), s.flat(t); f, r = way(yaw), side_of(yaw); step = 0
        for t0, t1, a, b in s.walks:
            if t0 < t < t1: step = 24 * math.sin(ease(t0, t1, t) * (b - a).long() / (s.leg * 1.7) * 2 * math.pi) * min(1, 5 * min(t - t0, t1 - t))
        fore, hind = 82 * m, 82 * (k - m * (1 - k)); y, z = (s.leg * math.cos(math.radians(x)) for x in (fore, hind)); up = math.degrees(math.asin(max(-0.9, min(0.9, (y - z) / (0.8 * s.length))))); bf, _, bu = (lambda M: (M[2], M[0], M[1]))(turned(yaw, -up, 0))   # the legs fold, and the body lies on them: with the hind legs forward it sits
        hop = UP * sum(h * math.sin(math.pi * (t - a) / (b - a)) for a, b, h in s.clip.lift.get(s, []) if a < t < b); feet = s.pos(t) + hop; mid = feet + f * (0.4 * s.length * (1 - math.cos(math.radians(up)))) + UP * ((y + z) / 2) + bu * (s.thick / 2); neck = mid + bf * (s.length / 2) + bu * (s.thick * 0.3); look = yaw + s.side_look(t); face = V(look, s.nods(t), 0)
        head = mid + bf * (s.length * 0.44 + s.high * 0.25) + bu * (s.thick * 0.3 + s.high * 0.34) if s.horse else neck + f * (s.size * 0.35) + UP * (s.size * 0.75)
        return s.riding(s.tipped(dict(yaw=yaw, f=f, r=r, feet=feet, hip=mid - bf * (s.length / 2), mid=mid, bf=bf, bu=bu, neck=neck, pitch=-up, thigh=90, swing=step, sits=k, lies=m, fold=(fore, hind), top=UP, head=head, face=face), t), t)
    def blocks(s):
        Q = [s.frame(t) for t in s.clip.times]; z = s.size; turns = [q.get('bend') or V(q['yaw'], q['pitch'], 0) for q in Q]; box_ = lambda w, h, d, at=(0, 0, 0): {'box': [r1(w), r1(h), r1(d)], 'round': r1(min(1.5, w / 4)), 'at': [r1(x) for x in at], 'color': s.color}
        neck = [{**box_(z * 0.7, s.high * 0.52, z * 0.85, (0, s.thick * 0.3 + s.high * 0.13, s.length * 0.44 + s.high * 0.09)), 'turn': [35, 0, 0]}] if s.horse else []
        yield [box_(s.wide, s.thick, s.length), box_(s.wide * 0.2, s.wide * 0.2, s.length * 0.3, (0, s.thick * 0.35, -s.length * 0.6)), *neck], [q['mid'] for q in Q], turns
        yield [box_(z * 0.85, z, z * 0.9), box_(z * 0.45, z * 0.4, z * 0.5, (0, -z * 0.22, z * 0.65)) if not s.horse else box_(z * 0.6, z * 0.65, z * 0.9, (0, -z * 0.14, z * 0.8))] + [box_(z * 0.2, z * 0.35, z * 0.15, (i * z * 0.3, z * 0.6, -z * 0.1)) for i in (-1, 1)] + [ball(r1(z * 0.09), (r1(i * z * 0.22), r1(z * 0.15), r1(z * 0.45)), '#1d1f21') for i in (-1, 1)], [q['head'] for q in Q], [q['face'] for q in Q]
        for i in (-1, 1):
            for j in (-1, 1):
                at, turn = [], []
                for q in Q: a = q['fold'][j < 0] + i * j * q['swing']; top = q['mid'] - q['bu'] * (s.thick / 2) + q['r'] * (i * s.wide * 0.32) + q['bf'] * (j * s.length * 0.4) - q['f'] * (q['lies'] * s.leg * 0.6 * math.sin(math.radians(q['fold'][j < 0]))); go, over = q.get('over') or (lambda v: v, lambda v: V(*v)); d = go(q['f'] * math.sin(math.radians(a)) - UP * math.cos(math.radians(a))); at.append(top + d * (s.leg / 2)); turn.append(over((q['yaw'], -a, 0)))
                yield [box_(s.wide * 0.27, s.leg + 2, s.wide * 0.27)], at, turn
def _no(words, do):
    """What the blocks of an animal can't do stops the build: nobody thinks that it is there."""
    for word in words.split():
        def f(s, *a, word=word, **k): raise SystemExit(f'{s.name} is an animal, and its blocks can\'t do {word}(…): {do}')
        setattr(Animal, word, f)
_no('kneels crouches sits_on_floor cross_legged low lean leans_over leans_to', 'write sit(t0, t1), lies(t0, t1), stand(t0, t1) or nod(t0, t1, degrees)')
_no('sit_on', 'start it there with y=how high the top is in animal(…), and then sit(…) or lies(…)')
_no('gets_off', 'write stand(t0, t1), or let the one who rides get off')
_no('hand wave takes lays', 'it has no hands. Let the thing lie, or somebody else hold it, and say the rest in the words of the clip')
_no('yes no talk laugh', 'write nod(t0, t1, degrees) or gaze(t0, t1, to), and say in the words of the clip what it does or that it barks')
class Character(Animal):
    """Anything else that is somebody: a fork, a robot, a car, a cloud. One plain block in their colour, `tall` high, `wide` and `deep` (from front to back), with two eyes at the front; it moves as one piece."""
    def __init__(s, clip, name, at, face=0, wide=None, deep=None, lies=0, **k):
        super().__init__(clip, name, at, face, lies=lies, **k); s.high = s.thick = s.tall; s.wide = wide or s.tall / 4; s.deep = s.length = deep or min(s.wide, s.tall / 6); s.eyes = s.tall * 0.84
    def gaze(s, t0, t1, to): return s if to == 0 else s.turn(t0, t1, s.yaw(t0) + to if isinstance(to, (int, float)) else to)   # all of it turns
    def talk(s, t0, t1): return s   # nothing shows: the words of the clip say it
    def line(s, q): (a, _), (b, _), (c, way_) = sorted([(s.wide, q['r']), (s.high, q['bu']), (s.deep, q['bf'])], key=lambda x: x[0]); return [q['mid'] - way_ * (c / 2), q['mid'] + way_ * (c / 2)], a / 2
    def rides(s, thing, t0=0, sit=False):
        if isinstance(thing, Animal): raise SystemExit(f"{s.name} is a character of one block and can't ride {thing.name}: write {s.name}.walk(…) beside {thing.name}, and say the rest in the words of the clip")
        return Person.rides(s, thing, t0, False)
    def frame(s, t):
        yaw, m = s.yaw(t), s.flat(t); f, r = way(yaw), side_of(yaw); _, bu, bf = turned(yaw, -90 * m, 0); hop = UP * sum(h * math.sin(math.pi * (t - a) / (b - a)) for a, b, h in s.clip.lift.get(s, []) if a < t < b)
        feet = s.pos(t) + hop; foot = feet + UP * (s.deep / 2 * math.sin(math.radians(90 * m))); mid = foot + bu * (s.high / 2); head = foot + bu * s.eyes   # it lies on its back
        return s.riding(s.tipped(dict(yaw=yaw, f=f, r=r, feet=feet, hip=mid, mid=mid, bf=bf, bu=bu, neck=head - bu * (s.high * 0.1), pitch=-90 * m, thigh=90 * m, swing=0, sits=0, lies=m, top=UP, head=head, face=V(yaw, -90 * m, 0)), t), t)
    def blocks(s):
        Q = [s.frame(t) for t in s.clip.times]; turns = [q.get('bend') or V(q['yaw'], q['pitch'], 0) for q in Q]; w, h, d = s.wide, s.high, s.deep; e = max(1.5, min(w * 0.08, h * 0.035)); part = lambda *z: {'box': [r1(x) for x in z], 'round': r1(min(1.5, *(x / 4 for x in z))), 'at': [0, 0, 0], 'color': s.color}
        yield [part(w, h, d)], [q['mid'] for q in Q], turns
        yield [part(w * 0.7, h * 0.16, d * 0.7)] + [ball(r1(e), (r1(i * w * 0.21), 0, r1(d / 2)), '#1d1f21') for i in (-1, 1)], [q['head'] for q in Q], turns   # the face: the block inside is not seen
def _not(words, do):
    for word in words.split():
        def f(s, *a, word=word, **k): raise SystemExit(f"{s.name} is a character of one block and can't do {word}(…): {do}")
        setattr(Character, word, f)
_not('sit sits_down kneels crouches sits_on_floor cross_legged low lean leans_over leans_to nod looks_up yes no laugh hand wave takes lays gets_off', 'write walk, turn, gaze, jump, lies or stand, and say the rest in the words of the clip')
_not('sit_on', 'start it there with y=how high the top is in character(…)')

LOW = {'kneel': 'kneeling', 'crouch': 'crouching', 'floor': 'sitting on the ground', 'cross': 'sitting cross-legged'}
def legs_aside(d, on, thigh, shin):
    """Who lies bent sideways: where the legs go, when it is not straight on from the body."""
    go = thigh if on == 'front' else thigh + shin; go = V(go[0], 0, go[2]) * -1; return {'legs': r1(yaw_to(V(0, 0, 0), go))} if go.long() > 0.35 and abs(near_way(yaw_to(V(0, 0, 0), go) - yaw_to(V(0, 0, 0), d))) > 12 else {}
def rising(p, t):
    """Is somebody in the middle of a change at t? 'up': gets up, and stands then; 'down': sits, kneels or lies down."""
    def last(L): return next(((a, b, w) for a, b, w in L[::-1] if a < t), None)
    L = [last([(a, b, w) for a, b, w in x.c if b > a]) for x in (getattr(p, 'sat', None) if getattr(p, 'mode', '') == 'changes' else None, getattr(p, 'lie', None) if getattr(p, 'mode', '') == 'lies' else None, p.sits) if x]
    L += [last([(a, b, 1 if x[2] else 0) for x in B for a, b in [x[:2]] if b > a]) for B in (p.lows, p.beds) if B]
    L = [x for x in L if x and t < x[1] - 0.02 and not callable(x[2])]; return None if not L else 'down' if max(L, key=lambda x: x[0])[2] else 'up'
def pose(p, q, up=0, stands=False, seat=False):
    """How somebody is there in one moment, read from where hips, knees and feet are: what ends() needs to put them there again. up: how high they are jumping. stands: they are getting up, and stand then. seat: they sit, as the list says: a child on a high chair has its thighs down like somebody who stands."""
    if isinstance(p, Animal): return {'at': (q['feet'][0], q['feet'][2]), 'y': q['feet'][1] - up, 'animal': [p.high, p.length], **({'neck': 1} if getattr(p, 'horse', 0) else {}), **({'block': [p.wide, p.deep]} if isinstance(p, Character) else {}), **({'flat': q.get('side', 1)} if q['lies'] > 0.5 else {'sit': 1} if q['sits'] > 0.5 else {})}
    k = (p.tall - 29.5) / 147.5; top, f, hip, y = q['top'], q['f'], q['hip'], q['feet'][1] - up; legs = q.get('legs'); tall = hip[1] - q['feet'][1]; there = {'at': (hip[0], hip[2]), 'y': y if abs(y) > 3 else 0}
    if legs: a, b, c = legs[1]; thigh, shin = (b - a).unit(), (c - b).unit()
    if stands: return {**there, 'at': (q['feet'][0], q['feet'][2])}
    if legs and (abs(top[1]) < 0.5 or 'up' in q and thigh[1] > -0.5 and shin[1] > -0.85):
        flat = V(top[0], 0, top[2]); side = abs(top[1]) < 0.5 and abs(f[1]) < 0.5; on = ('right' if UP.cross(flat).dot(f) > 0 else 'left') if side else 'back' if f[1] > 0 else 'front'
        d = flat if flat.long() > 0.35 else V(f[0], 0, f[2]) * (1 if on == 'front' else -1)
        return {**there, 'y': 0, 'lies': {'y': r1(max(0, hip[1] - (p.wide if side else p.deep) / 2)), 'head': r1(yaw_to(V(0, 0, 0), d)), 'on': on, 'up': 0 if side else r1(max(0, math.degrees(math.asin(max(-1, min(1, top[1])))))), 'bend': r1(math.degrees(math.acos(max(-1, min(1, thigh.dot(shin)))))), 'at': [r1(hip[0]), r1(hip[2])], **legs_aside(d, on, thigh, shin)}}
    lean = math.degrees(math.atan2(top.dot(way(q['yaw'])), top[1])); level = legs and all(abs((b - a).unit()[1]) < 0.5 for a, b, _ in legs.values()); aside = math.degrees(math.asin(max(-1, min(1, top.dot(side_of(q['yaw'])))))); aside = {'aside': r1(aside)} if abs(aside) > 12 else {}   # level: the thighs of who sits, on a bed or a bar stool too
    back = {'back': r1(-lean)} if lean < -15 else {}; tip = lean; lean = {'lean': r1(lean)} if lean > 15 else {}
    if not seat and (tall > 0.75 * 91 * k and not level or not legs and q['thigh'] < 45): return {**there, 'at': (q['feet'][0], q['feet'][2]), **lean, **back, **aside}
    if seat or not legs or shin[1] < -0.5 and abs(thigh[1]) < 0.5 and (c - a).dot(f) > 22 * k: h = hip + way(q['yaw']) * (44 * k); return {**there, 'at': (h[0], h[2]), 'sit': 1, 'high': r1(tall), **lean, **back, **aside}
    kind = 'kneel' if thigh[1] < -0.5 else 'crouch' if shin[1] < -0.5 else 'cross' if abs(thigh.dot(q['r'])) > 0.5 else 'floor'; h = b[1] - 5 if kind == 'kneel' else hip[1] - HIGH[kind]; m = hip + way(q['yaw']) * (8 if kind == 'crouch' else 0); return {**there, 'at': (m[0], m[2]), 'low': [kind, r1(max(0, h - there['y']))], **({'lean': r1(tip - 18 * (kind == 'crouch'))} if abs(tip - 18 * (kind == 'crouch')) > 15 else {}), **aside}
def posture(q): return f"riding {q['rides']}" if 'rides' in q else 'lying' if 'lies' in q or q.get('flat') else LOW[q['low'][0]] if 'low' in q else 'sitting' if q.get('sit') else 'standing'
def said_(x): return f'shot {x[1:]}' if x[0] == 's' else x
def spoken(q):
    """The same in words."""
    return f"{posture(q)} at x {q['at'][0]:.0f}, z {q['at'][1]:.0f}, face {q['face']:.0f}" + (f", {q['y']:.0f} up" if q.get('y') else '') + (f", leaning {abs(q['lean']):.0f} degrees {'forward' if q['lean'] > 0 else 'back'}" if q.get('lean') else '') + (f" (there still {q['jump']:.0f} cm in the air)" if q.get('jump') else '')
SIDES = {'left': -90, 'right': 90, 'away': 180, 'towards': 0}
def speeds_up(a, b, t, m=0.3):
    """How much of its way something heavy has done at t: faster and faster for the first `m` of the time, then with one speed."""
    k = max(0.0, min(1.0, (t - a) / (b - a))) if b > a else float(t >= b); return (k * k / (2 * m) if k < m else k - m / 2) / (1 - m / 2)
def low(p): return p['at'][1] - (p['box'][1] if 'box' in p else p['can'][2] if 'can' in p else 2 * p['ball']) / 2
def about_y(p, d):
    """A block of a thing, turned with it by d degrees around the thing's middle."""
    at = put(turned(d, 0, 0), V(p['at'])); x, y, z = p.get('turn') or (0, 0, 0); turn = [0, r1(y + d), 0]
    if x or z:   # three.js reads a block's own turn as x, y, z
        (a, b), (c, e), (g, h) = ((math.cos(math.radians(v)), math.sin(math.radians(v))) for v in (x, y, z)); M = [put(turned(d, 0, 0), q) for q in (V(c * g, a * h + b * e * g, b * h - a * e * g), V(-c * h, a * g - b * e * h, b * g + a * e * h), V(e, -b * c, a * c))]
        turn = [r1(math.degrees(v)) for v in (math.atan2(-M[2][1], M[2][2]), math.asin(max(-1, min(1, M[2][0]))), math.atan2(-M[1][0], M[0][0]))]
    return {**p, 'at': [r1(v) for v in at], 'turn': turn}
class Thing:
    """What they use, in yellow. `at` is its middle."""
    def __init__(s, clip, name, parts, at=(0, -500, 0), turn=(0, 0, 0)): s.clip, s.name, s.parts, s.pos, s.rot, s.by, s.had = clip, name, parts, Line(V(at)), Line(V(turn)), None, []
    @property
    def how(s): return s.had[-1][1] if s.had else None
    def has(s, t, how): s.had.append((t, how))   # who has it from t on, and how
    def then(s, t): return next((h for a, h in s.had[::-1] if a <= t + 0.05), None)
    def goes(s, who, where='front', t0=0, also=None):
        """It goes along with somebody, from t0 on: 'ear' ('left ear', 'right ear': their own side), 'mouth', 'front' ('left front', 'right front': one in each hand), 'lap', 'table' (it stands on the one in front of them), 'over' (an umbrella; `also`: over both)."""
        half = max(p['at'][1] + (p['box'][1] / 2 if 'box' in p else p['can'][2] / 2 if 'can' in p else p['ball']) for p in s.parts); k = -1 if 'right' in where else 1
        def spot(t):
            q = who.frame(t); M = turned(*q['face']); low = q['hip'] + q['f'] * 44
            if 'ear' in where: a, b = q['head'] + put(M, V(k * 12.4, 2.5, 3)), q['head'] + put(M, V(k * 7, -14.5, 13)); return a, b
            if where == 'mouth': return q['head'] + put(M, V(0, -9, 21))
            if where == 'over':   # its pole beside the head, for two between them
                o = also.frame(t)['head'] if also else None; m = (q['head'] + o) * 0.5 if also else q['head'] + q['r'] * 20
                return V(m[0], max(q['head'][1], o[1] if also else 0) + 44, m[2]) + V(q['f'][0], 0, q['f'][2]) * 14
            if where == 'table':
                tops = [b['at'][1] + b['box'][1] / 2 for x in (who.clip.place.room if who.clip.place else []) if x['name'] != 'room' for b in x['parts'] if 'box' in b and 55 < b['at'][1] + b['box'][1] / 2 < 115 and within({**b, 'at': [b['at'][0], low[1], b['at'][2]], 'box': [b['box'][0], 400, b['box'][2]]}, low, 25)]; return V(low[0], max(tops, default=75) + half, low[2])
            return low + UP * (16 + half) if where == 'lap' else q['neck'] - UP * 30 + q['f'] * 34 + q['r'] * (k * 20 if 'left' in where or 'right' in where else 0)
        if 'ear' in where:   # along the cheek, like a phone
            at, rot = (lambda t: along(*spot(t), who.frame(t)['head'])[0]), (lambda t: along(*spot(t), who.frame(t)['head'])[1])
        else: at, rot = spot, lambda t: V(who.frame(t)['yaw'], 0, 0)
        s.by = (who, 0); s.has(t0, (who, where, also.name, 'both') if also else (who, where)); s.rot.yaw = s.rot.whole = True; slow = 1 if where == 'over' else 0.5
        if t0 <= 0: s.pos, s.rot = Line(at), Line(rot)
        else: s.pos.to(t0, t0 + slow, at); s.rot.to(t0, t0 + slow, rot)
        return s
    def hold(s, t0, who, side=1, off=(0, 0, 0), t1=None):
        """In someone's hand from t0. side 0: in both hands. `off` is (their left, up, forward) from the palm."""
        s.has(t0, (who, 'front'))
        if side == 0:
            for k in (1, -1):
                if k not in who.arms: who.hand(k, 0, 0, 'chest')
            s.by = (who, 0); s.pos.to(t0, t1 or t0, lambda t: (lambda q: (who.palm(1, t) + who.palm(-1, t)) * 0.5 + q['r'] * off[0] + UP * off[1] + q['f'] * (off[2] + 4))(who.frame(t))); s.rot.to(t0, t1 or t0, lambda t: V(who.frame(t)['yaw'], 0, 0)); return s
        if side not in who.arms: who.hand(side, 0, 0, 'front')
        s.by = (who, side)
        s.pos.to(t0, t1 or t0, lambda t: (lambda q: who.grip(side, t) + q['r'] * off[0] + UP * off[1] + q['f'] * off[2])(who.frame(t))); s.rot.yaw = s.rot.whole = True; s.rot.to(t0, t1 or t0 + (0.6 if t0 > 0 else 0), lambda t: V(who.frame(t)['yaw'], 0, 0)); return s
    WORN = {'head': (0, 18, 4), 'eyes': (0, 4, 24), 'back': (0, 6, -34)}
    def wear(s, who, t0=0, t1=0, on='head'):
        """On their head from t1 on, moving with it: headphones, a hat; glasses with on='eyes', a backpack with on='back'. With t0 before t1 they put it on: hold() first, with side 0 for both hands (headphones), and in a clip the hands go along. Without times they wear it all the time."""
        body = lambda q: q.get('bend') or V(q['yaw'], q.get('pitch', 0), 0)
        def spot(t, off=(0, 0, 0)):
            q = who.frame(t); turn = body(q) if on == 'back' else V(*q['face']); M = turned(*turn); return (q['hip'] + q['top'] * (who.body / 2) if on == 'back' else q['head']) + put(M, off)
        def turn(t):
            q = who.frame(t); v = V(*(body(q) if on == 'back' else q['face'])); y = q['yaw']; return V(y + (v[0] - y + 180) % 360 - 180, v[1], v[2])
        held = s.by[1] if s.by and s.by[0] is who else None
        if t1 > t0 and held == 0:  # both hands bring it there
            if not getattr(who, 'rows', None):
                for k in (1, -1): who.hand(k, t0, t1, lambda t, k=k: spot(t, (k * 14, 0 if on != 'back' else 20, 2))); who.hand(k, t1 + 0.1, t1 + 0.7, 'rest')
            s.pos.to(t0, t1, spot); s.rot.to(t0, t1, turn)
        elif t1 > t0:
            m = t0 + (t1 - t0) * 0.6
            if held and not getattr(who, 'rows', None): who.hand(held, t0, m, lambda t: spot(t, V(*s.WORN[on]) + V(held * 9, 0, 0))); who.hand(held, m, t1, lambda t: spot(t, (held * 13, 6, 3))); who.hand(held, t1 + 0.1, t1 + 0.7, 'rest')
            s.pos.to(t0, m, lambda t: spot(t, s.WORN[on])); s.pos.to(m, t1, spot); s.rot.to(t0, m, turn)
        else: s.pos.to(t0, t1, spot); s.rot.to(t0, t1, turn)
        s.by = None; s.has(t1, (who, on, 'worn')); return s
    def takes_off(s, who, side, t0, t1, on='head'):
        """From the head into a hand (side 1 is their left)."""
        m = t0 + (t1 - t0) * 0.4; s.pos.to(t0, m, lambda t: (lambda q: q['head'] + put(turned(*q['face']), s.WORN[on]))(who.frame(t))); return s.hold(m, who, side, t1=t1)
    def put(s, t0, t1, at, turn=None):
        at = V(at) if len(at) == 3 else V(at[0], s.pos(t0)[1], at[1])   # (x, z): as high as it is
        s.has(t0, None); s.pos.to(t0, t1, at); s.rot.to(t0, t1, V(turn)) if turn is not None else None; return s
    def sinks(s, t0, t1, by=None):
        """Straight down into the ground, slowly at first, then faster. `by` in cm; without it until it is gone."""
        a = s.pos(t0); by = by or a[1] + extent(s.parts)[2] + 5; s.has(t0, None); s.pos.to(t0, t0, lambda t: a - UP * (by * speeds_up(t0, t1, t))); return s
    def to_side(s, t0, side):
        """'left', 'right', 'away', 'towards' as the camera sees it at t0, in degrees as `face`."""
        if not isinstance(side, str): return side
        if side not in SIDES: raise SystemExit(f'{s.name}: {side!r} is none of ' + ', '.join(SIDES) + ', or degrees')
        C = s.clip.cam_at(t0).yaw if s.clip.filmed else (s.clip.cam or {}).get('yaw')
        if C is None: raise SystemExit(f'{s.name}: camera(…) first, then left and right are known, or say the side in degrees')
        return C + SIDES[side]
    def drives(s, t0, t1, side='away', far=800):
        """Off to a side as the camera sees it, or 'up', so many cm. To a point of the room: put(t0, t1, (x, z))."""
        return s.put(t0, t1, s.pos(t0) + (UP if side == 'up' else way(s.to_side(t0, side))) * far)
    def comes(s, t0, t1, side='left', far=None):
        """The other way round: from outside the picture on that side ('up': it lands) to where it stands in the room, there at t1. far: from how many cm away."""
        a = s.pos(t0); d = UP if side == 'up' else way(s.to_side(t0, side)); far = far or next((k for k in range(200, 8000, 100) if s.unseen(t0, a + d * k)), 3000)
        s.has(t0, None); s.pos = Line(lambda t: a + d * (far * (1 - max(0, min(1, (t - t0) / (t1 - t0)))) ** 2)); return s
    def unseen(s, t, at):
        """Would the camera see nothing of it there?"""
        c = s.clip.cam
        if not s.clip.filmed and not c: return at[1] > 1500 or at.long() > 1500
        if s.clip.filmed: C = s.clip.cam_at(t)
        else: o = c['look'] + c['u'] * c['dist']; C = Cam(o[1], c['down'], c['fov'], (o[0], o[2]), c['yaw'])
        M = turned(*s.rot(t)); (a, b), (e, f), top = extent(s.parts); Q = [C.own(at + put(M, V(x, y, z))) for x in (a, b) for y in (min(map(low, s.parts)), top) for z in (e, f)]; w, h = Cam.wide / 2 / C.f, 640 / C.f
        return any(all(out(x, y, max(0, z)) for x, y, z in Q) for out in (lambda x, y, z: x > z * w, lambda x, y, z: -x > z * w, lambda x, y, z: y > z * h, lambda x, y, z: z == 0))
    def falls_over(s, t0, t1, side='away', deg=90):
        """Tips over around its foot: 'left', 'right', 'away' or 'towards' as the camera sees it at t0, or in degrees as `face` (0: toward z). deg: less than 90 where something stops it."""
        d = s.to_side(t0, side)
        # its blocks stand turned by -d in it, so that it only has to tip forward; the edge of its foot stays where it is
        r, was, a, w = s.rot(t0)[0], s.rot, s.pos(t0), way(d); s.parts = [about_y(p, r - d) for p in s.parts]; s.rot = Line(lambda t: was(t) + V(d - r, 0, 0)); s.has(t0, None)
        foot = [p for p in s.parts if low(p) < min(map(low, s.parts)) + 10]; e = max(0, extent(foot)[1][1]); h = min(map(low, s.parts)); k = lambda t: math.radians(deg * speeds_up(t0, t1, t, 1))
        s.rot.to(t0, t0, lambda t: V(d, math.degrees(k(t)), 0)); s.pos.to(t0, t0, lambda t: a + w * (e * (1 - math.cos(k(t))) - h * math.sin(k(t))) + UP * (e * math.sin(k(t)) + h * (1 - math.cos(k(t))))); return s
    def gone(s, t0, t1=None, at=None):
        """Out of sight from t0 on, for every camera and from outside: low in a hand, in a pocket, carried out of the picture. From t1 it is at `at` again; without t1 it does not come back."""
        s.has(t0, None); p = s.pos(t0); s.pos.to(t0, t0, V(p[0], -500, p[2]))
        if t1 is not None: s.pos.to(t1, t1, V(at))
        return s


# ---- things to use
handset = [{'box': [5.6, 21, 4], 'round': 0.8, 'at': [0, 0, 0], 'color': KEY}]
def _tint(at, color): return ((0, 0, 0), at) if isinstance(at, str) else (at, color)   # box(8, 11, 8, '#c9ced1')
def box(w, h, d, at=(0, 0, 0), color=KEY): at, color = _tint(at, color); return {'box': [w, h, d], 'round': min(1, w / 3, h / 3, d / 3), 'at': list(at), 'color': color}
def can(r, h, at=(0, 0, 0), color=KEY, top=None): at, color = _tint(at, color); return {'can': [r if top is None else top, r, h], 'at': list(at), 'color': color}
def ball(r, at=(0, 0, 0), color=KEY): at, color = _tint(at, color); return {'ball': r, 'at': list(at), 'color': color}
flowers, cup, phone, bag, book, pizza, bottle = [can(3, 22, (0, 12, 0), top=9), can(2.2, 16, (0, -6, 0))], [can(4, 9.5)], [box(7.5, 15, 1.2)], [box(34, 28, 13, (0, -16, 0)), box(3, 12, 3, (0, 2, 0))], [box(16, 23, 3)], [box(34, 4, 34)], [can(3.6, 20), can(1.4, 8, (0, 13, 0))]

umbrella = [can(1.3, 88, (0, -44, 0), '#5c6069'), can(62, 13, (0, -6, 0), '#d2472f', top=38), can(38, 9, (0, 5, 0), '#d2472f', top=4)]   # open: goes(her, 'over')

# worn: made around the middle of a head 19.5 wide, 29 high, 20 deep, or (backpack) of a body
headphones = [*(box(4.5, 9, 9, (k * 12, 0, 0)) for k in (-1, 1)), *(box(2.5, 15, 4, (k * 12.2, 10, 0)) for k in (-1, 1)), box(27, 3, 4, (0, 17.5, 0))]
hat, cap, glasses = [box(33, 2, 34, (0, 11, 0)), box(23, 11, 24, (0, 17, 0))], [box(22, 8, 23, (0, 14, 0)), box(19, 1.6, 12, (0, 11, 16))], [*(box(8, 6, 1, (k * 5, 0.4, 11.5)) for k in (-1, 1)), *(box(1, 1.4, 14, (k * 10.4, 1, 5)) for k in (-1, 1))]
backpack = [box(30, 42, 15, (0, 2, -20))]
suitcase = [box(38, 58, 24, (0, 33, 0)), box(2, 36, 2, (-10, 80, 0)), box(2, 36, 2, (10, 80, 0)), box(24, 3, 3, (0, 98, 0))]  # `at` is on the floor, its handle 98 high

# ---- furniture, made around its own middle on the floor, its front along z
def stand(name, parts, at=(0, 0), face=0, y=0):
    r, f = side_of(face), way(face); out = []
    for p in parts:
        q = dict(p); m = V(at[0], y, at[1]) + r * p['at'][0] + UP * p['at'][1] + f * p['at'][2]; q['at'] = [r1(x) for x in m]
        own = q.get('turn') or [0, 0, 0]
        if face: q['turn'] = about_y(p, face)['turn'] if own[0] or own[2] else [0, face + own[1], 0]
        out.append(q)
    return {'name': name, 'parts': out}
WOOD, RED, METAL, GREEN = '#caa27a', '#b06462', '#8b9297', '#a8b9ae'
def chair(at, face=0, color=RED): return stand('chair', [slab(color, (42, 4, 40), (0, 43, 0)), slab(color, (42, 44, 3), (0, 66, -20)), slab(color, (36, 41, 34), (0, 20.5, 0))], at, face)
def table(at, w=120, d=75, h=75, face=0, color=WOOD): return stand('table', [slab(color, (w, 4, d), (0, h - 2, 0)), slab(color, (w * 0.5, h - 4, d * 0.4), (0, h / 2 - 2, 0))], at, face)
def sofa(at, face=0, w=180, color='#8f9bb0'): return stand('sofa', [slab(color, (w, 42, 82), (0, 21, 0)), slab(color, (w, 42, 20), (0, 62, -31))] + [slab(color, (16, 60, 82), (k * (w / 2 + 8), 30, 0)) for k in (-1, 1)], at, face)
def bench(at, face=0, w=150, color=WOOD): return stand('bench', [slab(color, (w, 5, 42), (0, 43, 0)), slab(color, (w, 34, 4), (0, 68, -20))] + [slab(METAL, (6, 41, 38), (k * (w / 2 - 14), 20.5, 0)) for k in (-1, 1)], at, face)
def bed(at, face=0, w=150, color='#dcd9e3'): return stand('bed', [slab(color, (w, 55, 200), (0, 27.5, 0)), slab(WOOD, (w + 6, 100, 6), (0, 50, -103)), slab('#f1eef2', (w * 0.7, 12, 32), (0, 60, -76))], at, face)
def counter(at, w=200, face=0, h=90, color=GREEN): return stand('counter', [slab(color, (w, h, 60), (0, h / 2, 0))], at, face)
def shelf(at, w=90, face=0, h=190, color=WOOD): return stand('shelf', [slab(color, (w, h, 34), (0, h / 2, 0))], at, face)
def plant(at, h=130, color='#6d8f63'): r = min(34, h * 0.24); return {'name': 'plant', 'parts': [can(16, 32, (at[0], 16, at[1]), '#8a6d52', 19), can(2.5, max(4, h - 32 - r), (at[0], 32 + max(4, h - 32 - r) / 2, at[1]), '#8a6d52')] + [ball(r * k, (at[0] + x * r, h - r - y * r, at[1] + z * r), color) for x, y, z, k in ((0, 0, 0, 1), (-0.9, 0.9, 0.3, 0.75), (0.85, 1.1, 0.2, 0.7))]}
def bushes(at, w=300, h=110, color='#7f9a6c'): n = max(2, round(w / h / 0.8)); return {'name': 'bushes', 'parts': [ball(h * (0.5 + 0.08 * (i % 2)), (at[0] - w / 2 + w * (i + 0.5) / n, h * 0.45, at[1] + 8 * (i % 3)), color) for i in range(n)]}
def lamp(at, h=160, y=0, color='#8a6d52'): r = max(9, min(20, h * 0.16)); return {'name': 'lamp', 'parts': [can(r * 0.8, 3, (at[0], y + 1.5, at[1]), color), can(1.6, h - 2 * r, (at[0], y + h / 2 - r, at[1]), color), can(r, 2 * r, (at[0], y + h - r, at[1]), '#f3dcae', r * 0.75)]}
def curtain(at, face=0, w=60, h=250, color='#cfc5b4'): n = max(2, round(w / 14)); return stand('curtain', [slab(color, (w / n * 0.96, h, 5 + 3 * (i % 2)), (-w / 2 + w * (i + 0.5) / n, h / 2, 4)) for i in range(n)], at, face)
def rail(at, w=400, h=105, face=0, color='#e8ebe8', pane='#a9bcb2'): n = max(1, round(w / 150)); return stand('rail', [slab(color, (w, 6, 8), (0, h - 3, 0)), *(slab(color, (6, h, 6), (-w / 2 + w * i / n, h / 2, 0)) for i in range(n + 1)), *([slab(pane, (w, h - 14, 2), (0, h / 2 - 3, 0))] if pane else [])], at, face)
def house(at, w=900, h=800, face=0, color='#d9d5cd', dark='#6f7577', floors=None, rows=True):
    """A building from outside, its front at `at`: rows=True has long dark window bands, False single windows."""
    n = floors or max(2, round(h / 300)); f = h / n; m = max(2, round(w / 260)); return stand('house', [slab(color, (w, h, 300), (0, h / 2, -150))] + ([slab(dark, (w * 0.97, f * 0.5, 6), (0, f * (i + 0.5), 2)) for i in range(n)] if rows else [slab(dark, (w / m * 0.42, f * 0.5, 6), (-w / 2 + w * (j + 0.5) / m, f * (i + 0.5), 2)) for i in range(n) for j in range(m)]), at, face)
def block(at, w=100, h=100, d=60, face=0, color='#b9b2a8', name='block'): return stand(name, [slab(color, (w, h, d), (0, h / 2, 0))], at, face)
# on a table: p += s.put('plate', (x, y), y=75), the middle of it in the picture
def plate(at, color='#ece8e0'): return stand('plate', [can(8, 1.6, (0, 0.8, 0), color, 13.5)], at)
def bowl(at, color='#ece8e0'): return stand('bowl', [can(7, 10, (0, 5, 0), color, 14)], at)
def tumbler(at, color='#cfd8da'): return stand('tumbler', [can(3.4, 12, (0, 6, 0), color, 4)], at)
def candle(at, h=30, color='#e0a052'): return stand('candle', [can(4.5, 2, (0, 1, 0), '#a8843e'), can(1.2, h - 2, (0, h / 2 + 1, 0), color)], at)
def vase(at, color='#c9643f'): return stand('vase', [can(3.5, 14, (0, 7, 0), '#cfd8da'), ball(6, (0, 19, 0), color)], at)
def roast(at, color='#a85f2a'): return stand('roast', [can(17, 2, (0, 1, 0), '#ece8e0'), box(26, 15, 19, (0, 9.5, 0), color)], at)
def screen(at, w=120, h=70, face=0, y=90, color='#22282c'): return stand('screen', [slab(color, (w, h, 5), (0, h / 2, 3))], at, face, y)
def picture_(at, w=60, h=80, face=0, y=130, color='#a98f6a'): return stand('picture', [slab(color, (w, h, 3), (0, h / 2, 2)), slab('#e9e2d4', (w - 10, h - 10, 1), (0, h / 2, 4))], at, face, y)
def tree(at, h=330): return {'name': 'tree', 'parts': [can(11, h * 0.5, (at[0], h * 0.25, at[1]), '#8a6d52', 9), ball(h * 0.27, (at[0], h * 0.7, at[1]), '#86a878')]}
CABIN = '#5f6b74'
def windows(x):
    """The upper part of a car as a roof on posts, so that one sees who sits in it."""
    (w, h, d), (a, b, c), turn = x['box'], x['at'], x.get('turn') or [0, 0, 0]; r, f = side_of(turn[1]), way(turn[1]); at = lambda i, j: (a + i, c + j) if not turn[1] else (a + r[0] * i + f[0] * j, c + r[2] * i + f[2] * j)
    return [{**p, 'turn': list(turn)} if any(turn) else p for p in [slab(CABIN, (w, 5, d), (a, b + h / 2 - 2.5, c))] + [slab(CABIN, (6, h - 5, 6), (x_, b - 2.5, z_)) for i in (-1, 1) for j in (-1, 0, 1) for x_, z_ in [at(i * (w / 2 - 3), j * (d / 2 - 3))]]]
def car(at, face=0, color='#9fb0bd'): return stand('car', [slab(color, (176, 62, 430), (0, 62, 0)), slab(CABIN, (150, 48, 215), (0, 117, -25))] + [slab('#33383c', (22, 62, 62), (a * 80, 31, b * 135)) for a in (-1, 1) for b in (-1, 1)], at, face)
def glass(at, w, h, face=0, bar=4, color=PLATE):
    """A pane you look through: only its frame. `at` is the middle of its lower edge (x, y, z)."""
    return stand('glass', [slab(color, (bar, h, bar), (k * (w - bar) / 2, h / 2, 0)) for k in (-1, 1)] + [slab(color, (w, bar, bar), (0, y, 0)) for y in (bar / 2, h - bar / 2)], at[::2], face, at[1])
def door(at, face=0, w=90, h=210, color='#8fa3a8'): return stand('door', [slab(color, (w, h, 4), (0, h / 2, 2)), slab(PLATE, (w + 12, 7, 5), (0, h + 3, 2))] + [slab(PLATE, (6, h, 5), (k * (w / 2 + 3), h / 2, 2)) for k in (-1, 1)], at, face)
def in_screen(at, w=26, h=20, y=140, wall=(60, 60), face=0, color='#d9d3cb', back='#8fb0c4', frame='#2b2f33', top=270, name='screen'):
    """Somebody is seen on a screen or in a mirror: a wall at `at` (x, z) with a hole w wide and h high, y its lower edge, in a frame. The person stands behind it, 45 from the wall, with the same face; what is behind them belongs to the screen.
    wall: how far the wall goes to the left and right of its middle; 0, 0 only as wide as the frame."""
    l, r = max(wall[0], w / 2 + 4), max(wall[1], w / 2 + 4); m = y + h / 2; bar = lambda W, H, x, v: slab(frame, (W, H, 4), (x, v, 2))
    return [stand('wall', [slab(color, (l - w / 2, top, 8), (-(l + w / 2) / 2, top / 2, -4)), slab(color, (r - w / 2, top, 8), ((r + w / 2) / 2, top / 2, -4)), slab(color, (w, y, 8), (0, y / 2, -4)), slab(color, (w, top - y - h, 8), (0, (top + y + h) / 2, -4))], at, face),
            stand(name, [bar(w + 8, 4, 0, y + h + 2), bar(w + 8, 4, 0, y - 2), bar(4, h, -w / 2 - 2, m), bar(4, h, w / 2 + 2, m), slab(back, (w + 110, h + 90, 3), (0, m, -78), glow=True)], at, face)]
def opening(z, x0, x1, hole, h, top=270, color='#dedad2', deep=10, name='wall'):
    """A wall across, with an opening in it: hole = (from x, to x), h high. For a gate, a passage, an elevator. Its front is at z."""
    a, b = hole; return {'name': name, 'parts': [slab(color, (a - x0, top, deep), ((a + x0) / 2, top / 2, z - deep / 2)), slab(color, (x1 - b, top, deep), ((x1 + b) / 2, top / 2, z - deep / 2)), slab(color, (b - a, top - h, deep), ((a + b) / 2, (top + h) / 2, z - deep / 2))]}
def building(z, w=1600, h=700, base=360, light='#efe3bf', dark='#46545b', x=0):
    """A big glass front, its foot at z: a light ground floor `base` high with columns, a dark band, and a darker upper part."""
    return {'name': 'building', 'parts': [slab(light, (w, base, 10), (x, base / 2, z - 5)), slab(dark, (w, 80, 60), (x, base + 40, z)), slab('#7f9399', (w, h - base - 80, 10), (x, (h + base + 80) / 2, z - 5))] + [slab(dark, (26, h, 26), (x + k * w / 6, h / 2, z)) for k in range(-3, 4)]}
def wall_window(at, face, w=110, h=120, glass=None):
    parts = window(w, h, (0, 0, 2)); return stand('window', [dict(parts[0], color=glass or parts[0]['color']), *parts[1:]], at[::2], face, at[1])   # glass='#2b3550': night outside
def _named(f):   # every ready thing takes its own name: door((0, 5), name='front door')
    def g(*a, name=None, **k): x = f(*a, **k); return dict(x, name=name) if name else x
    g.__name__, g.__doc__ = f.__name__, f.__doc__; return g
for _ in (chair, table, sofa, bench, bed, counter, shelf, plant, bushes, lamp, curtain, rail, house, plate, bowl, tumbler, candle, vase, roast, screen, picture_, tree, car, glass, door, building, wall_window): globals()[_.__name__] = _named(_)

def crowd(n, x0, x1, z0, z1, face=None, sits=False):
    """n people who only stand there, in dull colours, spread over this piece of floor: spectators, passers-by, guests. face: degrees, else each their own way."""
    side = max(1, round(math.sqrt(n * (x1 - x0) / max(1, z1 - z0)))); rows = math.ceil(n / side); out = []
    for i in range(n):
        a, b = (i * 0.618) % 1, (i * 0.414) % 1; x, z = x0 + (x1 - x0) * ((i % side) + 0.25 + a / 2) / side, z0 + (z1 - z0) * ((i // side) + 0.25 + b / 2) / rows; h = (75 if sits else 135) + 14 * b
        out.append(stand('someone in the crowd', [slab(('#4d5254', '#5b5650', '#4c5560')[i % 3], (40, h, 22), (0, h / 2, 0)), slab('#8d8078', (18, 24, 19), (0, h + 13, 0))], (x, z), a * 360 if face is None else face + 30 * (a - 0.5)))
    return out

# ---- places
class Place:
    TOP = 420  # how high the user's camera may go: over the walls, so that it can look down on everybody
    def __init__(s, room, walls, back, moving=()): s.room, s.walls, s.back, s.moving, s.built = list(room), dict(walls), back, list(moving), False; s.key, s.others = None, []
    def __iadd__(s, x): s.room += x if isinstance(x, list) else [x]; return s
def things_of(room): return {json.dumps(x, sort_keys=True) for x in room}
def known(d): return Place(d['room'], d['walls'], d['back'])
def extent(parts):
    """What a thing covers: x, z and its top."""
    P = []
    for p in parts:
        w, h, d = p.get('box') or ([2 * p['can'][1], p['can'][2], 2 * p['can'][1]] if 'can' in p else [2 * p['ball']] * 3); a = (p.get('turn') or [0, 0, 0])[1]
        P += [V(p['at']) + side_of(a) * (i * w / 2) + way(a) * (j * d / 2) + UP * (h / 2) for i in (-1, 1) for j in (-1, 1)]
    return [(round(min(q[k] for q in P)), round(max(q[k] for q in P))) for k in (0, 2)] + [round(max(q[1] for q in P))]
class Print:
    """What a block covers of the floor: a rectangle that is turned like the block. `corners`: its eight corners, `axes`: its three axes."""
    def __init__(s, name, corners, axes):
        s.name = name; best = None
        for m in axes:
            u = V(m[0], 0, m[2])
            if u.long() < 0.5: continue
            u = u.unit(); a, b = [p[0] * u[0] + p[2] * u[2] for p in corners], [p[2] * u[0] - p[0] * u[2] for p in corners]; hu, hv = (max(a) - min(a)) / 2, (max(b) - min(b)) / 2
            if best is None or hu * hv < best[0] - 1: best = (hu * hv, u[0], u[2], hu, hv, (max(a) + min(a)) / 2, (max(b) + min(b)) / 2)
        _, s.x, s.z, s.hu, s.hv, a, b = best; s.mid = V(a * s.x - b * s.z, 0, a * s.z + b * s.x)
    def by(s, p):
        """How far p is outside of it, along and across; less than 0 is inside."""
        x, z = p[0] - s.mid[0], p[2] - s.mid[2]; return abs(x * s.x + z * s.z) - s.hu, abs(z * s.x - x * s.z) - s.hv
    def near(s, p, spare): a, b = s.by(p); return a < spare and b < spare
    def off(s, p): a, b = s.by(p); return math.hypot(max(a, 0), max(b, 0))
    def nearest(s, p): x, z = p[0] - s.mid[0], p[2] - s.mid[2]; a, b = max(-s.hu, min(s.hu, x * s.x + z * s.z)), max(-s.hv, min(s.hv, z * s.x - x * s.z)); return V(s.mid[0] + a * s.x - b * s.z, 0, s.mid[2] + a * s.z + b * s.x)
def prints(x):
    """The same for each part of a thing of the room."""
    for p in x['parts']:
        w, h, d = p.get('box') or ([2 * p['can'][1], p['can'][2], 2 * p['can'][1]] if 'can' in p else [2 * p['ball']] * 3); a = (p.get('turn') or [0, 0, 0])[1]; r, f = side_of(a), way(a)
        yield Print(x['name'], [V(p['at']) + r * (i * w / 2) + f * (j * d / 2) for i in (-1, 1) for j in (-1, 1)], (r, f))
def stays(x):
    """Does a thing that one shot put into a room belong to the room, for the other shots too? What stands there or hangs on a wall and is big: yes. A second floor, a cup, what lies on a table: no."""
    a, b, top = extent(x['parts']); low = min(p['at'][1] - (p['box'][1] if 'box' in p else p['can'][2] if 'can' in p else 2 * p['ball']) / 2 for p in x['parts']); big = max(a[1] - a[0], b[1] - b[0], top - low)
    return top > 12 and big >= (40 if low < 10 else 80)
def askew(x):
    """A counter that stands at an angle: its own size, and where somebody stands on its two long sides. The box in x and z says too much then."""
    B = [p for p in x['parts'] if 'box' in p]; p = max(B, key=lambda p: p['box'][0] * p['box'][2], default=None); a = (p.get('turn') or [0, 0, 0])[1] if p else 0
    if not p or not 8 < a % 90 < 82: return ''
    w, h, d = p['box']; m = V(p['at']); far = lambda k: m + way(a) * (k * (d / 2 + 35)); f, b = far(1), far(-1)
    return f". It stands at an angle: {w:.0f} wide, {d:.0f} deep, turned {near_way(a):.0f}, middle {m[0]:.0f}, {m[2]:.0f}. Somebody in front of it: at=({f[0]:.0f}, {f[2]:.0f}), face={near_way(a + 180):.0f}; behind it: at=({b[0]:.0f}, {b[2]:.0f}), face={near_way(a):.0f}"
def place(video, key):
    """A place of the video. Once a shot has been built there, the same room with the same sizes and colours; it prints where everything stands."""
    if key not in WORLD['rooms']:
        q = next((q for q in WORLD['places'] + WORLD.get('own', []) if q['key'] == key), {}); n = q.get('shot')
        if n is None: raise SystemExit(f'Not built yet: "{key}"' + (f', {q["look"]}' if q.get('look') else '. Nothing more is known about it') + f'. Make the room in this list: walls(left, right, back, front, wall, ground) or outdoors(…), then the few big things, and keep({key!r}).')
        raise SystemExit(f'Not built yet: "{key}". Shot {n} shows it: make the room in this list.')
    d = json.loads(json.dumps(WORLD['rooms'][key])); p = known(d); p.built, p.key = True, key; p.base, p.others = list(p.room), [(k, x) for k, v in d.get('more', {}).items() if k != script() for x in v if stays(x)]; p.room += [x for _, x in p.others]   # `more`: what other clips put into it
    note(f'{key}: walls', p.walls)
    for x in p.room:
        if x['name'] not in ('room', 'ground', 'floor'): a, b, h = extent(x['parts']); note(f"  {x['name']}: x {a[0]}..{a[1]}, z {b[0]}..{b[1]}, top {h}" + askew(x))
    return p
def moved(d):
    """The things that are elsewhere at the end of a shot than at its start."""
    was = {x['name']: x for x in d['start']['things']}; return [x for x in d['end']['things'] if x['name'] in was and not x.get('how') and any(abs(a - b) > 1 for f in ('at', 'turn') for a, b in zip(x[f], was[x['name']][f]))]
def indoors(w=520, d=520, wall='#d9d3cb', ground='#b9b6b1', lines='#a7a49f', top=270):
    """An empty room, its middle at 0, 0."""
    return Place([{'name': 'room', 'parts': shell(ground, lines, wall, -w / 2, w / 2, -d / 2, d / 2, top)}], {'left': 18 - w / 2, 'right': w / 2 - 18, 'back': 18 - d / 2, 'front': d / 2 - 18, 'top': Place.TOP}, wall)
def walls(left, right, back, front, wall='#d9d3cb', ground='#b9b6b1', lines=None, top=270):
    """An empty room with four walls where you say, in cm."""
    lines = lines or '#%02x%02x%02x' % tuple(max(0, int(ground[i:i + 2], 16) - 16) for i in (1, 3, 5))
    return Place([{'name': 'room', 'parts': shell(ground, lines, wall, left, right, back, front, top)}], {'left': left + 18, 'right': right - 18, 'back': back + 18, 'front': front - 18, 'top': Place.TOP}, wall)
def outdoors(ground='#a9bb93', lines='#9daf87', sky='#d3e3ec', wide=700, step=60):
    """Open ground, its middle at 0, 0. Pavement: ground='#c3c5c2', lines='#b2b5b1'."""
    return Place([{'name': 'ground', 'parts': floor(ground, lines, -wide, wide, -wide, wide, step)}], {'left': -wide, 'right': wide, 'back': -wide, 'front': wide, 'top': 480}, sky)

# ---- the clip
def still(points): return flat(points[:1] if all((p - points[0]).long() < 0.05 for p in points) else points)
def within(part, p, spare=0):
    """Is this point in the block?"""
    q = p - V(part['at']); turn = part.get('turn') or [0, 0, 0]
    if turn[1]: r, f = side_of(turn[1]), way(turn[1]); q = V(q.dot(r), q[1], q.dot(f))
    if 'box' in part: return all(abs(a) < b / 2 + spare for a, b in zip(q, part['box']))
    if 'can' in part: return abs(q[1]) < part['can'][2] / 2 + spare and math.hypot(q[0], q[2]) < part['can'][1] + spare
    return q.long() < part['ball'] + spare

class Clip:
    def __init__(s, long, place, best=None, video=1, hz=HZ):
        s.long, s.place, s.best, s.video, s.hz = long, place, best or r1(long * 0.6), video, hz; s.times = [i / hz for i in range(math.floor(long * hz + 1e-6) + 1)]
        s.people, s.things, s.lift, s.cam, s.lost = [], [], {}, None, []; s.size = WORLD.get('size')
    def about(s): return {'shot': 0, 'part': {'from': 0, 'to': s.long}, 'best': s.best}
    def camera_now(s, c, at, dist): return {'at': [r1(at[0]), r1(at[2])], 'yaw': c['yaw'], 'high': r1(at[1]), 'down': c['down'], 'fov': c['fov'], 'dist': r1(dist)}
    def cameras_now(s, c, at, dist): return {'camera': s.camera_now(c, at, dist)}
    filmed, unseen = False, set()
    anew, joined, off = None, None, {}
    def new_start(s, why): s.anew = why; note(f'starts anew: {why}'); return s   # not where the shot or clip before it ended: 'an hour later'
    def person(s, name, at, **k): p = Person(s, name, at, **k); s.people.append(p); return p
    def animal(s, name, at, **k): p = Animal(s, name, at, **k); s.people.append(p); return p
    def character(s, name, at, **k): p = Character(s, name, at, **k); s.people.append(p); return p
    def thing(s, name, parts, at=(0, -500, 0), turn=(0, 0, 0)): x = Thing(s, name, parts, at, turn); s.things.append(x); return x
    def cover(s, who, t0=0, t1=0, to='chin', color='#5f7fa3'):
        """A blanket over somebody who lies, after their lies(…): flat on the bed until they lie, then over their body, up to 'waist', 'chin' or over the 'head'; 'off' is flat again, before they get up. Without times from the beginning; with times it is up to the waist before. Once more moves it."""
        if not who.beds: raise SystemExit(f'{who.name} does not lie: first {who.name}.lies(…), then cover')
        lies = who.beds[-1][1]; q = who.frame(max(t1, lies)); bed, side = who.lay['y'], who.lay['on'] in ('left', 'right'); yaw = who.lay['head']; d = way(yaw); h = (who.wide if side else who.deep) + 5; flat = lambda p, by=0: V(p[0], bed, p[2]) + d * by; old = getattr(who, 'blanket', None) or [x for x in s.things if x.name == 'blanket'][1:]   # brought by c.ends(…)
        ends = {'waist': flat(q['hip'], 25), 'chin': flat(q['neck'], -2), 'head': flat(q['head'], 24)}
        if to not in (*ends, 'off'): raise SystemExit(f'cover: to is one of {", ".join(ends)}, off')
        if not old:   # three of one name, and the flat one hardly moves: the board looks at the first only and adds no sentence of its own
            a = (who.deep + 14 if side else who.wide + 10) / 2; low = flat(q['hip'], -20)
            def hump(a, h, long, end):   # hollow, its upper edge at 0
                g = 12; L = math.hypot(h, g) + 3; m = -long / 2; e = (0, h / 2, -g / 2) if end > 0 else (0, h / 2, -long + g / 2)
                return [slab(color, (2 * a + 4, 4, long - g), (0, h, m - end * g / 2)), *(slab(color, (L, 4, long - g), (k * (a + g / 2), h / 2, m - end * g / 2), (0, 0, -k * math.degrees(math.atan2(h, g)))) for k in (1, -1)), slab(color, (2 * a + 14, 4, L), e, (end * math.degrees(math.atan2(h, g)), 0, 0))]
            sheet = s.thing('blanket', [slab(color, (124, 3, 130), (0, 1, 0))], low, (yaw, 0, 0)); sheet.put(lies, lies + 0.2, low - UP)
            old = who.blanket = [s.thing('blanket', hump(a + 1.5, h + 1.5, 100, 1), ends['waist' if t1 > 0 else to if to in ends else 'waist'], (yaw, 0, 0)), s.thing('blanket', hump(a, h, who.tall * 0.5 + 42, -1), ends['waist'], (yaw, 0, 0))]
            if lies > 0:
                for x in old: p = x.pos(0); x.pos = Line(p - UP * 500); x.pos.to(lies, lies, p)
        if to == 'off':
            for x in old: x.put(t1, t1, x.pos(t1) - UP * 500)
        else: old[0].put(t0, t1, ends[to])
        return old[0]
    def loose(s, name):
        """A thing of the room that moves in this clip, such as a car: it stands where it stood, and its put() moves it. For the other clips it stays in the room."""
        i = next((i for i, x in enumerate(s.place.room) if x['name'] == name), None)
        if i is None and any(x.name == name for x in s.things): return s.it(name)   # c.ends(…) has brought it already
        if i is None and s.filmed: note(f'LOOK: there is no {name!r} in the 3D yet, so nothing moves: p += ….put(…, name={name!r})'); return Thing(s, name, [slab('#888888', (10, 10, 10), (0, 5, 0))])   # a fresh draft
        if i is None: raise SystemExit(f'{name!r} is not in this room, which has ' + ', '.join(sorted({x['name'] for x in s.place.room})))
        x = s.place.room.pop(i); (a, b), (c, d), _ = extent(x['parts']); at = V((a + b) / 2, 0, (c + d) / 2); y = s.thing(name, [{**p, 'at': [r1(v) for v in V(p['at']) - at]} for p in x['parts']], at); s.lost.append((i, x, y)); return y
    def nearest(s, R, see):
        """Of several things with one name, three tables, the one nearest to somebody."""
        def far(x): (a, b), (c, d), _ = extent(x['parts']); return min((V((a + b) / 2 - h[0], 0, (c + d) / 2 - h[2])).long() for h in H)
        H = [p.frame(t)['hip'] for p in s.people for t in (see[0], sum(see) / 2, see[1])]; return [min(R, key=far)] if len(R) > 1 and H else R
    def corners(s, also, see):
        """What has to be in the picture besides the people: `also`, by name, and by itself every small thing that somebody has or had."""
        def of(parts, at=V(0, 0, 0), rot=None):
            for p in parts:
                w, h, d = p.get('box') or ([2 * p['can'][1], p['can'][2], 2 * p['can'][1]] if 'can' in p else [2 * p['ball']] * 3); a = (p.get('turn') or [0, 0, 0])[1]
                for i in (-1, 1):
                    for j in (-1, 1):
                        for k in (-1, 1): q = V(p['at']) + side_of(a) * (i * w / 2) + way(a) * (j * d / 2) + UP * (k * h / 2); yield at + (put(turned(*rot), q) if rot else q)
        names = {x['name'] for x in s.place.room} | {x.name for x in s.things}; no = [k for k in also if k not in names]
        if no: raise SystemExit(f'also: {", ".join(no)} is not there. There is: ' + ', '.join(sorted(names - {'room', 'ground'})))
        T = [t for t in s.times if see[0] <= t <= see[1]][::4]; own, small = [q for k in also for x in s.nearest([x for x in s.place.room if x['name'] == k], see) for q in of(x['parts'])], []
        for x in s.things:
            E = list(of(x.parts)); little = all(max(q[k] for q in E) - min(q[k] for q in E) < 80 for k in range(3))
            if x.name in also or little: (own if x.name in also else small).extend(q for t in T for at in [x.pos(t)] if at[1] > -100 and (x.name in also or any((p.frame(t)['hip'] - at).long() < 250 for p in s.people)) for q in of(x.parts, at, x.rot(t)))
        return own, small
    def fit(s, yaw, down, show, see, fov, spare, closer=1, more=(), legs=False):
        """Where a camera on this side of the people has to stand to see all of them."""
        pts = list(more)
        for p in s.people:
            for t in s.times:
                if see[0] <= t <= see[1]:
                    q = p.frame(t); deep = max(12, p.deep / 2) if isinstance(p, Character) else 12; low = {'feet': q['feet'], 'knees': q['feet'] + UP * p.shin, 'waist': q['hip']}[show]
                    if legs and 'up' in q and 'legs' in q and show != 'waist': pts += [leg[2 if show == 'feet' else 1] for leg in q['legs'].values()]
                    pts += [q['head'] + UP * 15] + [x + q['r'] * k + q['f'] * j for x in (low, q['neck'] - UP * 10) for k in (-p.wide / 2, p.wide / 2) for j in (-deep, deep)]
        if not pts: pts = [x.pos(t) + V(p['at']) + V(p.get('box', (20, 20, 20))) * k for x in s.things for t in s.times for p in x.parts for k in (-0.5, 0.5)] or [V(-100, 0, 0), V(100, 170, 0)]  # nobody is there: the things
        a, b = math.radians(yaw), math.radians(down); u = V(math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b)); r = side_of(yaw); up = u.cross(r)
        A, B, D = [p.dot(r) for p in pts], [p.dot(up) for p in pts], [p.dot(u) for p in pts]
        a0, b0, d0 = (max(A) + min(A)) / 2, (max(B) + min(B)) / 2, sum(D) / len(D); ky = math.tan(math.radians(fov / 2)) * spare; kx = ky * (Cam.wide / 1280)
        dist = max(max(abs(x - a0) / kx, abs(y - b0) / ky) + z - d0 for x, y, z in zip(A, B, D)) / closer
        return dict(yaw=yaw, down=down, fov=fov, show=show, dist=dist, u=u, look=r * a0 + up * b0 + u * d0)
    def most(s, c, turn=0, rise=0):
        """How far a camera can go on this side before a wall."""
        a, b = math.radians(c['yaw'] + turn), math.radians(c['down'] + rise); u = V(math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b)); w = s.place.walls; w['top'] = max(w['top'], Place.TOP); far = 1e9
        for x, by, lo, hi in ((c['look'][0], u[0], w['left'], w['right']), (c['look'][2], u[2], w['back'], w['front']), (c['look'][1], u[1], 20, w['top'])):
            if abs(by) > 1e-3: far = min(far, ((hi if by > 0 else lo) - x) / by)
        return far
    def solid(s): return [(x['name'], p) for x in s.place.room if x['name'] not in ('ground', 'window') for p in x['parts'] if p['at'][1] > 1 or 'ball' in p]
    def before(s, c, p, t, solid, steps=70):
        """What stands between this camera and someone's head."""
        eye = c['look'] + c['u'] * min(c['dist'], s.most(c)); d = p.frame(t)['head'] - eye; out = [n for n, b in solid if any(within(b, eye + d * (k / steps), 1) for k in range(2, steps - 1))]
        for o in s.people:
            if o is not p:
                q = o.frame(t)
                for x, wide in ((q['head'], 14), (q['neck'] - q['top'] * 10, 19), (q['neck'] - q['top'] * 30, 19), (q['hip'], 17)):   # a head, or the body of somebody nearer
                    e = x - eye; k = e.dot(d) / d.dot(d)
                    if 0 < k < 0.93 and (e - d * k).long() < wide: out.append(o.name); break
        return out
    COMES = re.compile(r'\b(?:(?:comes?|coming|came|walks?|runs?|steps?|bursts?|rushes|storms?|climbs?|flies|rides?|drives?)\s+(?:\w+ly\s+)?(?:back\s+)?(?:in|into|inside)\b|(?:comes?|came|steps?)\s+(?:back\s+)?(?:out|through|from|home|back|along|up|down|running|closer|over)\b|enters?|arrives?|appears?|returns?|joins)\b', re.I)
    def at_first(s, comes):
        """Who has to be in the first picture: everybody the clip is about, but not who comes in, by its words or behind a wall. Without words nobody."""
        words = (WORLD.get('ask') or {}).get('words') or ''; who = WORLD.get('who') or [p.name for p in s.people]; w = s.place.walls if s.place else {}; late = set(comes)
        if not words: return []
        called = {p['key']: {x.casefold() for x in (p['key'], p.get('name') or p['key'], (p.get('name') or p['key']).split()[-1])} for p in WORLD['people']}
        for part in re.split(r'[.!?;\n]+|\bthen\b', words):
            m = s.COMES.search(part)
            if m:   # "The conductor comes out and goes to Lena": the one named first. "She comes in": it may be anybody
                at = {k: min(i) for k, names in called.items() for i in [[x.start() for n in names for x in re.finditer(rf'(?<!\w){re.escape(n)}(?!\w)', part[:m.start()].casefold())]] if i}
                late |= {min(at, key=at.get)} if at else set(who)
        return [p for p in s.people if p.name in who and p.name not in late and all(w.get(a, -1e9) <= x <= w.get(b, 1e9) for x, a, b in ((p.pos(0)[0], 'left', 'right'), (p.pos(0)[2], 'back', 'front')))]
    def camera(s, yaw=None, down=4, show=None, see=None, fov=None, spare=0.86, closer=1, also=(), same=None, comes=(), without=()):
        """Stands on the `yaw` side of the people and sees all of them. Without yaw it takes the side where faces show and nothing is in the way.
        show: feet, knees or waist. see: (from, to) seconds that must fit; else from when the last one has arrived. also: names of things that must be in the picture too, of the room or the clip. closer: below 1 stands farther away.
        comes: who comes in only later, when the words of the clip aren't English. Everybody else is in the first picture.
        same: 'c1-1': exactly where that version has it, for a correction that isn't about the camera.
        without: who is only heard, behind a wall or outside: the picture isn't made wider for them."""
        if without:
            s.unseen = {getattr(x, 'name', x) for x in (without if isinstance(without, (list, tuple)) else [without])}; there = s.people; odd = s.unseen - {p.name for p in there}
            if odd: raise SystemExit(f"without={', '.join(sorted(odd))}: nobody of that name is in this clip")
            s.people = [p for p in there if p.name not in s.unseen]
            try: return s.camera(yaw, down, show, see, fov, spare, closer, also, same, comes)
            finally: s.people = there
        if same:
            if same not in WORLD['cameras']: raise SystemExit(f'same={same!r} is not there. There is: ' + (', '.join(WORLD['cameras']) or 'no 3D yet') + '. The version before is meant')
            c = WORLD['cameras'][same]; a, b = math.radians(c['yaw']), math.radians(c['down']); u = V(math.sin(a) * math.cos(b), math.sin(b), math.cos(a) * math.cos(b))
            s.cam = dict(yaw=c['yaw'], down=c['down'], fov=c['fov'], show='same', dist=c['dist'], u=u, look=V(c['at'][0], c['high'], c['at'][1]) - u * c['dist'], same=c); return s
        own = see; there = max([w[1] - 0.2 for p in s.people for w in p.walks if w[0] < s.long * 0.4], default=0); see = see or ((there, s.long) if there < s.long * 0.7 else (0, s.long))
        also = [also] if isinstance(also, str) else also
        def one(y, see=see):
            own, small = s.corners(also, see)
            for more in ([own + small, own] if small else [own]):   # a small thing that would push the camera into a wall may be cut
                tries = [(show or 'feet', fov or 39.76), (show or 'knees', fov or 39.76), (show or 'knees', fov or 48), (show or 'waist', fov or 56), (show or 'waist', fov or 66)]
                for sh, f, legs in [(*x, True) for x in (tries if show else tries[:1])] + [(*x, False) for x in tries]:   # legs: of who lies, stretched out
                    c = s.fit(y, down, sh, see, f, spare, closer, more, legs)
                    if c['dist'] <= s.most(c): return c
            return c
        if yaw is None:
            solid, T = s.solid(), [see[0] + (see[1] - see[0]) * k for k in (0.15, 0.5, 0.85)]
            def good(y):
                c = one(y); face = min(sum(way(p.frame(t)['face'][0]).dot(c['u']) for t in T) / 3 for p in s.people) if s.people else 0; hid = sum(bool(s.before(c, p, t, solid, 26)) for p in s.people for t in T)
                return min(face, 0.6) - 2.5 * hid / 3 - (c['fov'] - 39.76) / 30 - (3 if c['dist'] > s.most(c) else 0) - abs((y + 180) % 360 - 180) / 3000
            yaw = max(range(-180, 180, 15), key=good)
        s.cam = one(yaw)
        first = s.first = s.at_first([comes] if isinstance(comes, str) else comes); near = s.cam
        def seen(p, t):
            c = s.cam; d = p.frame(t)['head'] - c['look'] - c['u'] * min(c['dist'], s.most(c)); return abs(d.dot(side_of(yaw))) < -d.dot(c['u']) * math.tan(math.radians(c['fov'] / 2)) * (Cam.wide / 1280)
        there_ = lambda: all(seen(p, 0) for p in first) if first else any(seen(p, 0.2) for p in s.people)
        for k in (0.6, 0.35, 0.15, 0) if first or not own and s.people else (): # nobody there at the beginning, or not all who act: then it stands farther back
            if there_(): break
            s.cam = one(yaw, (min(there, see[0]) * k if there else see[0] * k, see[1]))
        c = s.cam; tied = s.joined and any(p.name in s.joined[1] for p in first)
        if first and c is not near and (not there_() or c['dist'] > s.most(c) or c['dist'] > 1.5 * near['dist'] and not tied): s.cam = near if tied else {**near, 'dist': max(near['dist'], min(1.5 * near['dist'], s.most(near)))}   # a wall stops it, or everybody gets small: it steps back a little, and whoever is missing starts nearer, see `nearer`
        return s
    chairs = True   # s.chairs = False: no chair by itself
    def seats(s):
        """A chair under everybody who sits on nothing."""
        s.brief = []
        if not s.chairs or not s.place: return
        for p in s.people:
            if isinstance(p, Animal) or p.on or p.posed and p.sits(0) < 0.5 and not any(x[2] == 1 for x in p.sits.c): continue   # on the ground they need no chair
            trunk, _, a, _, b = [x for x, _ in zip(p.blocks(), range(5))]; I = [i for i in range(len(s.times)) if abs(turned(*a[2][i])[1][1]) < 0.5 and turned(*trunk[2][i])[1][1] > 0.7 and not any(u <= s.times[i] and not (off and s.times[i] > off[1]) for _, u, _, off in p.riders)]
            if not I: continue
            i = I[len(I) // 2]; yaw = trunk[2][i][0]; M = turned(*trunk[2][i]); hip = V(trunk[1][i]) - M[1] * (trunk[0][0]['box'][1] / 2); high = (a[1][i][1] + b[1][i][1]) / 2 - a[0][0]['box'][0] / 2; at = hip + way(yaw) * 6
            if high < 22 or any(high - 30 < part['at'][1] + part['box'][1] / 2 < high + 25 and q.near(hip, 14) for x in s.place.room if x['name'] not in ('room', 'ground') for part, q in zip(x['parts'], prints(x)) if 'box' in part): continue
            if I[0] and len(I) < 0.2 * len(s.times):
                J = [k for k in I for q in [p.frame(s.times[k])] if q['hip'][1] - q['feet'][1] < 0.8 * (p.thigh + p.shin)]   # who runs, climbs or jumps lifts a thigh too, with the hip high up
                if J: s.brief.append(f'{p.name} sits on nothing at {s.times[J[0]]:.1f} to {s.times[J[-1]]:.1f} s. For such a moment no chair comes by itself: chair(({at[0]:.0f}, {at[2]:.0f}), {yaw:.0f}), or let them kneel or crouch')
                continue
            c = chair((at[0], at[2]), yaw); c['parts'] = [{**k, 'at': [k['at'][0], r1(k['at'][1] * high / 45), k['at'][2]], 'box': [k['box'][0], r1(k['box'][1] * high / 45), k['box'][2]]} for k in c['parts']]; s.place += c; s.under = getattr(s, 'under', []) + [c]
            note(f'a chair for {p.name} at x {at[0]:.0f}, z {at[2]:.0f}')
    def kept(s):
        """The room for later shots: without the chairs that came by themselves, with the things that move in this clip only."""
        R = list(s.place.room)
        for i, x, _ in reversed(s.lost): R.insert(i, x)
        return [x for x in R if not any(x is c for c in getattr(s, 'under', []))]
    def only(s, *names): s.mine = {*getattr(s, 'mine', ()), *names}; return s   # things this list put in for this 3D alone: no other shot gets them
    def own(s, R, room):
        """What this list put into the ready `room`, what of the room is gone, and what it put there instead of that (the same name)."""
        there, now, mine = things_of(room), things_of(R), getattr(s, 'mine', ()); new = [x for x in R if not any(x is q for _, q in s.place.others) and json.dumps(x, sort_keys=True) not in there]; gone = [q for q in room if json.dumps(q, sort_keys=True) not in now]; names, put_ = [q['name'] for q in gone], []
        for x in new:
            if x['name'] in names: names.remove(x['name']); put_.append(x)
        return [x for x in new if x['name'] not in mine and not any(x is q for q in put_)], gone, put_
    def moment(s, t, shot=None):
        """Where everybody and everything is at t, as built. Of a scene, `shot` is the one t lies in."""
        P, T = [], []
        for p in s.people:
            q = p.frame(t); o, u = next(((o, t - x(0)) for x, o in getattr(p, 'parts', ()) if x is shot), (p, t)); up = sum(h * math.sin(math.pi * (u - a) / (b - a)) for a, b, h in o.clip.lift.get(o, []) if a < u < b)
            way_ = rising(o, u) if o.clip else None; seat = not isinstance(p, Animal) and (o.sits(u) > 0.5 if o.clip else getattr(p, 'mode', '') == 'sits'); on = o.clip and o.rides_at(u); k = {'at': on.pos(u)[::2], 'y': 0, 'rides': on.name} if on else pose(p, q, up, way_ == 'up', seat); k.update({'change': way_} if way_ else {}); x, z = s.off.get(p.name, (0, 0)); P.append({'key': p.name, 'color': p.color, 'tall': p.tall, **({'can': True} if p.can else {}), 'face': r1(near_way(q['yaw'])), **k, **({} if 'lies' in k or 'animal' in k else {'look': [r1(near_way(q['face'][0] - q['yaw'])), r1(q['face'][1] - k.get('lean', 0) / 2)]}), 'at': [r1(k['at'][0] + x), r1(k['at'][1] + z)], 'y': r1(k['y']), **({'jump': r1(up)} if up > 10 else {})})
        for x in s.things: h = x.then(t); T.append({'name': x.name, 'parts': x.parts, 'at': [r1(v) for v in x.pos(t)], 'turn': [r1(v) for v in x.rot(t)], **({'how': [h[0].name, *h[1:]]} if h else {}), **({'loose': 1} if any(x is y for *_, y in s.lost) else {})})
        return {'people': P, 'things': T}
    def state(s):
        """Where everybody and everything is at the end, for a clip that goes on from here."""
        P = []
        for p in s.people:
            q = p.frame(s.long); d = {'key': p.name, 'at': [r1(q['feet'][0]), r1(q['feet'][2])], 'face': r1(near_way(q['yaw'])), 'color': p.color, 'tall': p.tall, **({'can': True} if p.can else {}), 'y': p.y}
            if isinstance(p, Animal): d.update(animal=[p.high, p.length], **({'neck': 1} if getattr(p, 'horse', 0) else {}), **({'block': [p.wide, p.deep]} if isinstance(p, Character) else {}), **({'flat': q.get('side', 1)} if q['lies'] > 0.5 else {'sit': 1} if p.sits(s.long) > 0.5 else {}))
            elif p.rides_at(s.long): d.update(rides=p.rides_at(s.long).name)
            elif p.beds and p.beds[-1][2]: d.update(lies=p.lay)
            elif p.lows and p.lows[-1][2]: d.update(low=p.lows[-1][2:])
            elif p.sits(s.long) > 0.5: d.update(sit=1, high=p.high)
            if not isinstance(p, Animal) and 'lies' not in d and 'rides' not in d:
                down = r1(q['face'][1] - p.pitch(s.long) / 2); d.update({'look': [r1(near_way(q['face'][0] - q['yaw'])), down]} if p.look.c else {'nod': down} if p.nods.c else {})   # nobody turned it: it follows the others, here and in the next clip
                lean = p.pitch(s.long); way_ = rising(p, s.long); d.update({'lean': r1(lean)} if abs(lean) > 15 and way_ != 'up' else {}); k = pose(p, q); d.update({'aside': k['aside']} if 'aside' in k else {}); d.update({'change': way_} if way_ else {})
            P.append(d)
        return {'place': (s.at_place or {}).get('key'), 'start': s.moment(0), 'people': P, 'things': [{'name': x.name, 'parts': x.parts, **({'how': [x.how[0].name, *x.how[1:]]} if x.how else {'at': [r1(v) for v in x.pos(s.long)], 'turn': [r1(v) for v in x.rot(s.long)]}), **({'loose': 1} if any(x is y for *_, y in s.lost) else {})} for x in s.things]}
    def joint(s, x, names, end):
        """The 3D of a shot or clip, and who of `names` (without: everybody) was there."""
        f, d = joint(s.video, x)
        if not d: raise SystemExit(f'{said_(x)} is not built, so nobody knows where they {"ended" if end else "begin"}: place them by the words, with person(…)')
        was = {p['key']: p for p in d['end' if end else 'start']['people']}; new = [k for k in names if k not in was]
        if new: raise SystemExit(f'{", ".join(new)} was not in {said_(x)}: place them with person(…). There were: {", ".join(was) or "nobody"}')
        return f, d, was
    def ends(s, clip, *names, still=(), people=True):
        """boy, mother = c.ends('c1', 'boy', 'mother'): they start where clip c1 left them, sitting, standing or lying, with what they held. What was put down is there too. `c1` is its newest 3D, 'c1-2' this one; 's5' is shot 5 of the video.
        still=['tower']: that has not moved yet. people=False: only the things."""
        f, d, was = s.joint(clip, names, True); s.joined = clip, was; made = {}; there = {x['name']: x for x in d['end']['things']}; still = [still] if isinstance(still, str) else still; no = [k for k in still if k not in there]
        if no: raise SystemExit(f'still: {", ".join(no)} does not move in {clip}. There moves: ' + (', '.join(x['name'] for x in moved(d)) if d.get('start') else 'nobody knows what') + '.')
        for k in (names or was) if people else ():
            q = was[k]; a = dict(at=q['at'], face=q['face'], y=q['y'], color=None if any(like(q['color'], x['paint']) for x in WORLD['people']) else q['color'], can=q.get('can', False), tall=q['tall'])   # for somebody who is in the people of the project, colour and height come from there
            if 'rides' in q and names and q['rides'] not in names: raise SystemExit(f"{k} rides {q['rides']} at the end of {said_(clip)}: c.ends({clip!r}, {', '.join(map(repr, (*names, q['rides'])))}) brings both")
            if 'block' in q: p = s.character(k, wide=q['block'][0], deep=q['block'][1], lies=q.get('flat', 0), **a)
            elif 'animal' in q: p = s.animal(k, high=q['animal'][0], long=q['animal'][1], neck=q.get('neck', 0), sit=q.get('sit', 0), lies=q.get('flat', 0), **a)
            else: p = s.person(k, sit=q.get('sit', 0), **a); p.high = q.get('high')
            if 'lies' in q: p.lies(0, 0, **q['lies'])
            if 'low' in q: p.low(q['low'][0], 0, 0, q['low'][1])
            if 'lean' in q: p.lean(0, 0, q['lean'])
            if 'look' in q: p.gaze(0, 0, q['look'][0])   # until the list turns the head
            if 'look' in q or 'nod' in q: p.nod(0, 0, q['look'][1] if 'look' in q else q['nod']); p.held = {'look', 'nod'} if 'look' in q else {'nod'}
            p.bent = 'lean' in q; made[k] = p; note(f'{k} goes on from {f}: {spoken(q)}')
            no = [x for x in (f"leans {abs(q['aside']):.0f} degrees to {'their left' if q['aside'] > 0 else 'their right'}" if 'aside' in q else '', f"leans back {q['back']:.0f} degrees" if 'back' in q else '', f"is just {'getting up' if q['change'] == 'up' else 'going down'}" if 'change' in q else '') if x]
            if no: note(f"  not kept: {k} {' and '.join(no)} at the end of {said_(clip)}. This clip begins with them {posture(q)}{', without the lean' if 'aside' in q or 'back' in q else ''}. If it matters, write it")
        for k, p in made.items():
            if 'rides' in was[k]: p.rides(made[was[k]['rides']])
        if names and set(was) - set(names): note(f"also there, and not in this clip: {', '.join(k for k in was if k not in names)}")
        for x in d['end']['things']:
            if x['name'] in still:
                if x.get('loose'): note(f"{x['name']}: stands as before {clip}"); continue
                x = next((y for y in (d.get('start') or {'things': []})['things'] if y['name'] == x['name']), x)
            h = x.get('how')
            if h and h[0] not in made or not h and not x.get('loose') and x['at'][1] < -100: continue
            if x.get('loose') and any(r['name'] == x['name'] for r in s.place.room): y = s.loose(x['name']); y.parts = x['parts']; y.pos, y.rot = (y.pos, y.rot) if h else (Line(V(x['at'])), Line(V(x['turn'])))
            elif x.get('loose') and not h and x['at'][1] < -100: continue
            else: y = s.thing(x['name'], x['parts'], x.get('at', (0, -500, 0)), x.get('turn', (0, 0, 0)))
            if h: (y.goes(made[h[0]], h[1], also=made.get(h[2])) if len(h) == 4 else y.wear(made[h[0]], on=h[1]) if len(h) > 2 else y.goes(made[h[0]], h[1]))
            note(f"{x['name']}: " + (f'{h[0]} has it' if h else 'as it is then' if x.get('loose') else 'where it was put') + f". In the list: it({x['name']!r})" + (f'. It moved in {clip}: still=[{x["name"]!r}] if not yet' if d.get('start') and any(x is y for y in moved(d)) else ''))
        return made[names[0]] if len(names) == 1 and people else list(made.values())
    def starts(s, clip, *names):
        """a, k = c.starts('s6', 'ada', 'jon'): where they are when the shot or clip after this one begins. a.at (x, z), a.face, a.how: ada.walk(4, 5.6, a.at, then=a.face). It moves nobody."""
        f, d, was = s.joint(clip, names, False); out = []
        for k in names or was: q = was[k]; note(f'{k} begins {f} {spoken(q)}'); out.append(SimpleNamespace(name=k, at=tuple(q['at']), face=q['face'], how='ride' if 'rides' in q else q['low'][0] if 'low' in q else 'lie' if 'lies' in q or q.get('flat') else 'sit' if q.get('sit') else 'stand'))
        return out[0] if len(names) == 1 else out
    def it(s, name):
        x = next((x for x in s.things if x.name == name), None)
        if not x: raise SystemExit(f"{name!r} is not in this clip. There is: {', '.join(y.name for y in s.things) or 'nothing'}. ends(…) brings what somebody holds only together with them; a new one is thing({name!r}, …)")
        return x
    keeps = None
    def keep(s, key): s.keeps = key; return s   # this room is the place `key` from now on, for all clips: place(video, key)
    at_place = None
    def here(s, key):
        """Which place this 3D shows, for the board: { key, n }. n counts how often the ready room was changed; more things don't count. 0: a room of its own, not the ready one."""
        if not key or not s.place: return
        d = WORLD['rooms'].get(key); n = (d or {}).get('n', 1)
        if d and key == s.keeps and s.makes_anew(d): n += 1
        elif d and not s.same_room(d): n = n + 1 if d.get('clip') == script() else 0
        if n == 0: note(f'LOOK: the ready room of {key} is another one than here, so the board says "Not the same place yet". Take it: place({key!r})')
        s.at_place = {'key': key, 'n': n}
    def same_room(s, d):
        """Is the room of this list the ready one, `d`, perhaps with more in it? Another sky counts only when the place got another picture, else it is another time of the day."""
        sides = lambda w: {k: x for k, x in w.items() if k != 'top'}; return things_of(d['room']) <= things_of(s.kept()) and sides(d['walls']) == sides(s.place.walls) and (s.place.built or not s.repictured() or s.place.back == d['back'])
    def repictured(s): return bool(((WORLD.get('ask') or {}).get('was') or {}).get('placeLook'))
    def makes_anew(s, d):
        """The place got another picture, and the ready room is still the one this clip's own 3D has. Is it newer, another clip has made it anew already."""
        had = WORLD.get('had') or {}; return not s.place.built and s.repictured() and (had.get('key'), had.get('n')) == (s.keeps, d.get('n', 1)) and not s.same_room(d)
    def kept_room(s):
        """The room under its key for the next clips. The clip that made it may make it again, also from the room it came from, and so may one whose place got another picture. The others only put things into it, and another room is refused."""
        d, me, p = WORLD['rooms'].get(s.keeps), script(), s.place; more = lambda own=None: {k: v for k, v in {**(d or {}).get('more', {}), me: own}.items() if v}
        if p.built and d and (p.key == s.keeps or d.get('clip') != me): return {**d, 'more': more(s.own(s.kept(), d['room'])[0])}
        if d and d.get('clip') != me and s.same_room(d) and not s.makes_anew(d): return {**d, 'more': more(s.own(s.kept(), d['room'])[0])}   # built by a list of its own, from before place(…)
        if not d or d.get('clip') == me or s.makes_anew(d): return {'shot': 0, 'clip': me, 'n': s.at_place['n'], 'room': s.kept(), 'walls': p.walls, 'back': p.back, 'more': more()}
        raise SystemExit(f'the place {s.keeps} has its 3D already, made for ' + (f'shot {d["shot"]}' if d.get('shot') else str(d.get('clip'))) + f'. It is the same room in every clip: begin with place({s.keeps!r}) and add what is new to it, instead of building another one')
    def same_color(s):
        """The AI video is told who is who by the colour."""
        known = {p['key'] for p in WORLD['people']}; P = sorted(s.people, key=lambda p: p.name not in known)
        return [f"{b.name} has {'' if a.color == b.color else 'nearly '}the color of {a.name}, so the AI video can't tell them apart. Leave out color= of {b.name}: then it is one that nobody has" for i, b in enumerate(P) for a in P[:i] if b.name not in known and like(a.color, b.color)]
    first, nearer = (), {}   # who has to be in the first picture; of those who are not, where on their way they are first seen
    def opens_without(s, p, gone):
        """Somebody comes into the picture only later: where they would have to start to be seen from the first moment."""
        t = next((t for t in s.times[::2] if t not in gone), None)
        if gone[0] > 0.3 or t is None or t < 0.5: return ''
        q = p.frame(t)['feet']
        if p in s.first and not (s.joined and p.name in s.joined[1]): into = next((x for u in s.times if u >= t for x in [p.frame(u)['feet']] if (x - q).long() > 10), q); s.nearer = {**s.nearer, p.name: (round(into[0]), round(into[2]))}
        return f': the clip opens without them. Right only if the words say that they come in. If not, start them at ({q[0]:.0f}, {q[2]:.0f}), there they are seen, and make their way shorter or later'
    def across(s, p, o, t):
        """One of them lies, or is an animal, and the other's body goes through it. Who rides whom isn't meant."""
        q, w = p.frame(t), o.frame(t)
        if s.filmed or not ('up' in q or 'up' in w or isinstance(p, Animal) or isinstance(o, Animal)) or any(a.on and a.on[0] is b or any(x is b for x, *_ in a.riders) for a, b in ((p, o), (o, p))): return False
        (P, a), (O, b) = p.line(q), o.line(w); return gap(P, O) < (a + b) * 0.8
    def build(s):
        """{scene, ends, room, say}: the 3D, where everybody is at its start and end, the kept room, and what looks wrong."""
        if not s.cam: s.camera()
        s.seats(); dist, c = s.cam['dist'], s.cam; say = s.brief; near = max(75, dist * 0.42); solid = s.solid()
        turn = [next((k * (d - 5) for d in range(0, 136, 5) if s.most(c, k * d) < near), k * 135) for k in (-1, 1)]
        if s.most(c) < dist and not c.get('same'): say.append(f'the camera wants {dist:.0f} cm, a wall stops it at {s.most(c):.0f}: move the characters away from it, or turn the camera')
        say += s.same_color()
        eye = c['look'] + c['u'] * min(dist, s.most(c)); who = WORLD.get('who'); stays = set(s.joined[1]) - set(who) if who and s.joined else set()   # only still there from before: nobody picked them, so they may be outside the picture
        for p in s.people:
            bad, hidden, gone = {}, {}, []
            for t in s.times[::2]:
                q = p.frame(t)
                for h in ([25, 60] if q['thigh'] < 30 else []):
                    for name, b in solid:
                        if within(b, q['feet'] + UP * h, 9): bad.setdefault(name, t)
                for o in s.people:
                    if o is not p and p.name < o.name and ((o.frame(t)['hip'] - q['hip']).long() < 26 or s.across(p, o, t)): bad.setdefault(o.name, t)
                d = q['head'] - eye
                for name in s.before(c, p, t, solid): hidden.setdefault(name, t)
                x, y, z = d.dot(side_of(c['yaw'])), d.dot(c['u'].cross(side_of(c['yaw']))), -d.dot(c['u']); k = math.tan(math.radians(c['fov'] / 2))
                if z < 5 or abs(x) > z * k * (Cam.wide / 1280) or abs(y) > z * k: gone.append(t)
            for t0, t1, far in p.paths:
                if far / (t1 - t0) > 165: say.append(f'{p.name} runs from {t0:.1f} to {t1:.1f} s, {far / 100:.1f} m: give it {far / 105:.1f} s if the words say walk' + (', and nobody is that fast' if far / (t1 - t0) > 500 else ''))
            for name, t in bad.items(): say.append(f'{p.name} goes into the {name} at {t:.1f} s')
            if p.name in s.unseen: continue
            for name, t in hidden.items(): say.append(f'the {name} hides the head of {p.name} at {t:.1f} s')
            if gone and p.name not in stays: say.append(f'the head of {p.name} is out of the picture at {gone[0]:.1f}..{gone[-1]:.1f} s' + s.opens_without(p, gone))
        T = s.times; moving = [steady({'name': p.name, 'parts': parts, 'at': still(at), 'turn': still(turns)}) for p in s.people for parts, at, turns in p.blocks()]
        moving += [{'name': x.name, 'parts': x.parts, 'at': still([x.pos(t) for t in T]), 'turn': still([x.rot(t) for t in T])} for x in s.things]
        moving += [{'name': n, 'parts': parts, 'at': still([at(t) for t in T]), 'turn': still([rot(t) for t in T])} for n, parts, at, rot in s.place.moving]
        at = c['look'] + c['u'] * dist
        s.here(s.keeps or s.place.key)
        scene = {'v': 2, 'video': s.video, **({} if Cam.wide == 720 else {'size': s.size}), **s.about(), **({'place': s.at_place} if s.at_place else {}), 'hz': s.hz, 'back': s.place.back, **s.cameras_now(c, at, dist),
              'limits': {'turn': turn, 'rise': [-10 if c['down'] < 8 else -c['down'], 66], 'far': [0.42, r1(max(1.6, 1000 / dist))], 'side': 0.1, 'walls': {**s.place.walls, 'top': max(s.place.walls['top'], Place.TOP)}}, 'room': s.place.room, 'moving': [steady(b) for b in moving]}; scene = json.loads(json.dumps(scene))
        try: wrong = [x for x in moves({**scene, 'fast': max([1] + [1 + (far / (b - a) - 100) / 35 for p in s.people for a, b, far in p.paths if far / (b - a) > 130] + [1 + h * 3.5 / (b - a) / 60 for p in s.people if isinstance(p, Animal) for a, b, h in s.lift.get(p, [])])}) if not any((p.on or p.riders) and x.startswith(f'{p.name} sits, but') for p in s.people)]
        except Exception as e: wrong = []; say.append(f'whether parts jump or come off could not be checked ({type(e).__name__}: {e}): look at the picture')
        room = s.kept_room() if s.keeps else None; ends = json.loads(json.dumps(s.state()))
        return {'scene': scene, 'ends': ends, 'room': room and json.loads(json.dumps(room)), 'say': ['WRONG: ' + x for x in wrong] + ['LOOK: ' + x for x in say],
                'camera': f'on side {c["yaw"]:.0f}, {dist:.0f} cm away, lens {c["fov"]:.0f}, ' + ('where it was' if c.get('same') else 'down to the ' + c['show']) + f', turns {turn[0]}..{turn[1]}'}
