"""Reads a clip's list: one call per line. It is data, not a program: only the calls below, and values written out. Nothing of it is ever run as Python."""
from __future__ import annotations

import ast
import inspect
import math
from typing import Any, Dict, List, Optional

import _clip as E

# No list can make the builder run for minutes: what costs time has a limit here, and `work` limits all of it together (people x seconds x blocks)
MOST = {'statements': 400, 'items': 2000, 'copies': 200, 'text': 256, 'number': 1e5, 'seconds': 30, 'size': 10000, 'step': 20, 'people': 12, 'things': 80, 'blocks': 3000, 'crowd': 200, 'floors': 40,
        'way': 20000, 'deeds': 30, 'work': 30000, 'upright': 70}


class ListError(Exception):
    """What is wrong with the list, and what to write instead."""


# ---- the calls that stand in for sums and loops
def repeat(part, times, step):
    """The same block several times, each one `step` (x, y, z) further."""
    if not isinstance(times, int) or not 1 <= times <= MOST['copies']:
        raise ListError(f'repeat: times is a whole number from 1 to {MOST["copies"]}')
    parts = flat(part)
    if len(parts) * times > MOST['items']:
        raise ListError(f'repeat: at most {MOST["items"]} blocks')
    return [{**p, 'at': [E.r1(a + i * d) for a, d in zip(p['at'], step)]} for i in range(times) for p in parts]


def outdoors(ground='#a9bb93', lines='#9daf87', sky='#d3e3ec', wide=700, step=60, left=None, right=None, back=None, front=None):
    """Open ground. left, right, back, front: where the ground ends, if it ends earlier, as at a platform or a quay."""
    if step < MOST['step']:
        raise ListError(f'outdoors: step, from line to line on the ground, is at least {MOST["step"]} cm')
    p = E.outdoors(ground, lines, sky, wide, step)
    if any(x is not None for x in (left, right, back, front)):
        edge = [d if x is None else x for x, d in ((left, -wide), (right, wide), (back, -wide), (front, wide))]
        p.room[0] = {'name': 'ground', 'parts': E.floor(ground, lines, *edge, step)}
    return p


def flat(parts):
    """A list of blocks; repeat() gives several at once."""
    out = []
    for p in parts if isinstance(parts, list) else [parts]:
        out += flat(p) if isinstance(p, list) else [p]
    if not out or not all(isinstance(p, dict) and 'at' in p for p in out):
        raise ListError('parts are blocks: slab(color, (w, h, d), (x, y, z)), box(w, h, d), can(r, h), ball(r), or repeat(…) of one')
    return out


def stand(name, parts, at=(0, 0), face=0, y=0):
    """Your own piece of furniture, from blocks."""
    return E.stand(name, flat(parts), at, face, y)


def crowd(n, x0, x1, z0, z1, face=None, sits=False):
    """n people who only stand there."""
    if not isinstance(n, int) or not 1 <= n <= MOST['crowd']:
        raise ListError(f'crowd: a whole number from 1 to {MOST["crowd"]}')
    return E.crowd(n, x0, x1, z0, z1, face, sits)


def bushes(at, w=300, h=110, color='#7f9a6c', name=None):
    """A row of bushes, w wide and h high."""
    if h < 20:
        raise ListError('bushes: h is at least 20 cm')
    return E.bushes(at, w, h, color, name=name)


def house(at, w=900, h=800, face=0, color='#d9d5cd', dark='#6f7577', floors=None, rows=True, name=None):
    """A building from outside. rows=True has long dark window bands, False single windows."""
    if floors is not None and (not isinstance(floors, int) or not 1 <= floors <= MOST['floors']):
        raise ListError(f'house: floors is a whole number from 1 to {MOST["floors"]}')
    return E.house(at, w, h, face, color, dark, floors, rows, name=name)


def sizes(said, values):
    """Everything about a room or a block in cm: nothing is bigger or farther away than this."""
    for v in values:
        if isinstance(v, (tuple, list)):
            sizes(said, v)
        elif isinstance(v, dict):
            sizes(said, v.values())
        elif isinstance(v, (int, float)) and abs(v) > MOST['size']:
            raise ListError(f'{said}(…): {v:g} cm is too much, at most {MOST["size"]}')


BLOCKS = {n: getattr(E, n) for n in ('chair', 'table', 'sofa', 'bench', 'bed', 'counter', 'shelf', 'plant', 'bushes', 'lamp', 'curtain', 'rail', 'house', 'block', 'plate',
                                     'bowl', 'tumbler', 'candle', 'vase', 'roast', 'screen', 'picture_', 'tree', 'car', 'glass', 'door', 'building', 'wall_window', 'opening', 'crowd', 'in_screen')}
BLOCKS.update(stand=stand, crowd=crowd, bushes=bushes, house=house)
PARTS = {**{n: getattr(E, n) for n in ('slab', 'box', 'can', 'ball')}, 'repeat': repeat}
READY = {n: getattr(E, n) for n in ('flowers', 'cup', 'phone', 'bag', 'book', 'pizza', 'bottle', 'umbrella', 'headphones', 'hat', 'cap', 'glasses', 'backpack', 'suitcase')}


def held(name):
    """A small block of a table as a thing for a hand: the same parts, with 0 in the middle, as the ready ones have it."""
    parts = getattr(E, name)((0, 0))['parts']
    half = E.extent(parts)[2] / 2
    return [{**p, 'at': [p['at'][0], p['at'][1] - half, p['at'][2]]} for p in parts]


READY.update({n: held(n) for n in ('plate', 'bowl', 'tumbler', 'candle', 'vase', 'roast')})

PERSON = ('walk', 'turn', 'gaze', 'nod', 'yes', 'no', 'lean', 'leans_over', 'looks_up', 'turns_to', 'leans_to', 'kneels', 'crouches', 'sits_on_floor', 'cross_legged', 'sits_down',
          'gets_up', 'sit', 'stand', 'sit_on', 'lies', 'rides', 'gets_off', 'laugh', 'talk', 'jump')
# What a character on four legs, and one of a single block, can do. Any other word of PERSON is refused in words: the builder would leave it out without saying so
ANIMAL = ('walk', 'turn', 'gaze', 'nod', 'looks_up', 'turns_to', 'sit', 'lies', 'stand', 'gets_up', 'jump', 'rides', 'beside')
BLOCK = ('walk', 'turn', 'gaze', 'turns_to', 'lies', 'stand', 'gets_up', 'jump', 'talk', 'rides', 'beside')
FIGURES = {'upright': 'person', 'four-legs': 'animal', 'simple': 'character'}  # `being.body` of the project, and its call
LOOKS = {'gaze': (2, 'to'), 'turn': (2, 'to'), 'turns_to': (2, 'to'), 'leans_to': (2, 'to'), 'leans_over': (2, 'to'), 'looks_up': (1, 'to'), 'walk': (3, 'then')}  # where a call has whom or what they look at or turn to
THING = ('goes', 'put', 'sinks', 'drives', 'comes', 'falls_over', 'gone', 'wear')
HINTS = {ast.For: 'no loops: write each line, or repeat(block, times, (x, y, z)) for equal blocks', ast.While: 'no loops: write each line',
         ast.FunctionDef: 'no functions of your own: write the lines out', ast.If: 'no if: write only what happens', ast.Import: 'no imports: everything is there already',
         ast.ImportFrom: 'no imports: everything is there already', ast.AugAssign: 'no +=: a block on a line of its own stands in the room'}
VALUE_HINTS = {ast.BinOp: 'no sums: write the number out', ast.Lambda: 'no lambda: use the calls with times', ast.ListComp: 'no loops: repeat(block, times, (x, y, z)) gives equal blocks',
               ast.Dict: 'no {…}: blocks are slab, box, can, ball; a ready thing gets another colour with thing(…, color=\'#rrggbb\')', ast.Subscript: 'no [0]: give each value its own name',
               ast.JoinedStr: 'no f-strings: write the text out'}


class Reader:
    def __init__(self, starts: Optional[Dict[str, Any]] = None) -> None:
        self.starts = starts or {}   # who starts elsewhere than the list says
        self.room: Any = None
        self.clip: Any = None
        self.names: Dict[str, Any] = {}
        self.calls = {**BLOCKS, **PARTS, 'place': self.place, 'walls': E.walls, 'outdoors': outdoors, 'camera_stays': self.camera_stays, 'clip': self.start,
                      **{n: self.of_clip(n) for n in ('loose', 'ends', 'starts', 'it', 'cover', 'camera', 'keep', 'new_start')}, 'thing': self.thing, 'person': self.person, 'animal': self.animal, 'character': self.character}
        self.way = 0.0
        self.deeds: Dict[int, int] = {}

    # ---- the calls
    def place(self, key, glass=None):
        """A room that is there already. glass='#2b3550': night outside all its windows."""
        p = E.place(E.WORLD['video'], key)
        for x in p.room if glass else ():   # only panes glow. In place, so that what other clips put in stays theirs
            x['parts'] = [{**b, 'color': glass} if b.get('glow') else b for b in x['parts']]
        return p

    def start(self, seconds):
        """The clip begins: how long it is. After it come the characters, the things and what they do."""
        if self.room is None:
            raise ListError("first where it plays: place('…'), walls(left, right, back, front) or outdoors()")
        if self.clip is not None:
            raise ListError('clip(…) stands there twice: one list is one clip')
        if not isinstance(seconds, (int, float)) or not 1 <= seconds <= MOST['seconds'] or seconds * 2 % 1:
            raise ListError(f'a clip is 1 to {MOST["seconds"]} seconds long, in half seconds')
        long = (E.WORLD.get('ask') or {}).get('long')
        if long and long != seconds:
            raise ListError(f'the user has this clip {long:g} seconds long: clip({long:g})')
        self.clip = E.Clip(seconds, self.room, video=E.WORLD['video'])

    def camera_stays(self, left=None, right=None, back=None, front=None):
        """How far the camera may go, in cm, where that is less than the room."""
        if self.room is None:
            raise ListError('first the room, then camera_stays(…)')
        self.room.walls.update({k: v for k, v in (('left', left), ('right', right), ('back', back), ('front', front)) if v is not None})

    def of_clip(self, name):
        fn = getattr(E.Clip, name)

        def call(*a, **k):
            if self.clip is None:
                raise ListError(f'first clip(seconds), then {name}(…)')
            out = fn(self.clip, *a, **k)
            if name == 'ends':
                for p in self.clip.people:
                    self.has_body(p)
            return None if out is self.clip else out
        call.__signature__ = inspect.Signature(list(inspect.signature(fn).parameters.values())[1:])  # type: ignore[attr-defined]
        return call

    def thing(self, name, parts, at=(0, -500, 0), turn=(0, 0, 0), color=None):
        """What they use. `color`: all its blocks in this colour."""
        if self.clip is None:
            raise ListError('first clip(seconds), then thing(…)')
        parts = flat(parts)
        sizes('thing', parts)
        return self.clip.thing(name, [{**p, 'color': color} for p in parts] if color else parts, at, turn)

    def figure(self, said, name) -> None:
        """Before a character is made: is there a clip, and is this the figure the project gives it?"""
        if self.clip is None:
            raise ListError(f'first clip(seconds), then {said}(…)')
        being = next((p.get('being') for p in E.WORLD.get('people') or [] if p.get('key') == name), None)
        body = being.get('body') or ('upright' if being.get('group') == 'person' else None) if isinstance(being, dict) else None
        if body in FIGURES and FIGURES[body] != said:
            raise ListError(f'{name} has the body "{body}" in the project: {FIGURES[body]}({name!r}, …), not {said}(…)')

    def has_body(self, p):
        """The head of an upright figure is always 30 cm: a small one would be a head and nothing below it."""
        if not isinstance(p, E.Animal) and p.tall < MOST['upright']:
            raise ListError(f'{p.name} is {p.tall:g} cm tall, and an upright figure under {MOST["upright"]} cm is a head without a body. All characters are small things: make the tallest 160 in the project, the others in proportion, '
                            f'and build the place at that size. Else its body in the project is "simple", {FIGURES["simple"]}({p.name!r}, …), or "four-legs", {FIGURES["four-legs"]}({p.name!r}, …)')
        return p

    def person(self, name, at, face=0, tall=None, color=None, sit=0, y=0):
        """A character that stands upright."""
        self.figure('person', name)
        return self.has_body(self.clip.person(name, self.starts.get(name, at), face=face, tall=tall, color=color, sit=sit, y=y))

    def animal(self, name, at, face=0, high=None, long=None, y=0, color=None, tall=None, sit=0, lies=0, neck=0):
        """A character on four legs. high: how high its back is, long: from chest to tail. neck=1: long legs and a neck, as a horse has. y: how high the thing is on which it stands."""
        self.figure('animal', name)
        return self.clip.animal(name, self.starts.get(name, at), face=face, high=high, long=long, y=y, color=color, tall=tall, sit=sit, lies=lies, neck=neck)

    def character(self, name, at, face=0, tall=None, wide=None, deep=None, y=0, color=None, lies=0):
        """Anything else that is somebody: one plain block in its rough size, with two eyes at the front. deep: from front to back."""
        self.figure('character', name)
        for what, v in (('tall', tall), ('wide', wide), ('deep', deep)):
            if v is not None and (not isinstance(v, (int, float)) or not 1 <= v <= MOST['size']):
                raise ListError(f'{what} is a size in cm')
        return self.clip.character(name, self.starts.get(name, at), face=face, tall=tall, wide=wide, deep=deep, y=y, color=color, lies=lies)

    def of_animal(self, who, said):
        """A call of a character on four legs or of one block. The builder itself says why it can't do one, and what to write instead."""
        one = isinstance(who, E.Character)
        if said not in ANIMAL and said not in PERSON:
            raise ListError(f'a character {"of one block" if one else "on four legs"} has no {said}(…). There is: ' + ', '.join(BLOCK if one else ANIMAL))
        fn = getattr(who, said)

        def call(*a, **k):
            try:
                return fn(*a, **k)
            except SystemExit as e:
                raise ListError(f'{e}' + ('. Say in `note` that the 3D does not show it' if 'words of the clip' in str(e) else '')) from None
        call.__signature__ = inspect.signature(fn)  # type: ignore[attr-defined]
        return call

    def spot(self, who, t, name):
        """What a text names, for a look or a turn: a character, a thing, or the middle of a thing of the room, of several the nearest."""
        its = next((x for x in [*self.clip.people, *self.clip.things] if x.name == name), None)
        room = {x['name'] for x in self.room.room} - {'room', 'ground', 'floor'}
        if its is None and name not in room:
            raise ListError(f'{name!r} is not here to look at or turn to. There is: ' + ', '.join(sorted(room | {x.name for x in [*self.clip.people, *self.clip.things]})) + '. Or a point (x, z)')
        here = who.pos(t if isinstance(t, (int, float)) else 0)
        spots = [((a + b) / 2, (c + d) / 2) for x in self.room.room if x['name'] == name for (a, b), (c, d), _ in [E.extent(x['parts'])]]
        return its or min(spots, key=lambda p: math.hypot(p[0] - here[0], p[1] - here[2]))

    def far(self, who, a, k) -> None:
        """Before a walk is worked out: how long all ways are together."""
        to = a[2] if len(a) > 2 else k.get('to')
        points = [p for p in (to if isinstance(to, list) else [to]) if isinstance(p, tuple)]
        here = who.pos(a[0] if a else k.get('t0', 0))
        for p in points:
            self.way += math.hypot(p[0] - here[0], p[1] - here[2])
            here = (p[0], 0, p[1])
        if self.way > MOST['way']:
            raise ListError(f'the ways are {self.way / 100:.0f} m long together, at most {MOST["way"] // 100}')

    def grown(self) -> None:
        """After each line: is it still a clip that is built in seconds?"""
        c = self.clip
        blocks = sum(len(x['parts']) for x in self.room.room) if self.room else 0
        if c:
            blocks += sum(len(x.parts) for x in c.things)
            for what, n in (('people', len(c.people)), ('things', len(c.things))):
                if n > MOST[what]:
                    raise ListError(f'{n} {"characters" if what == "people" else what}, at most {MOST[what]}' + ('. Those who only stand in the back: crowd(…)' if what == 'people' else ''))
        if blocks > MOST['blocks']:
            raise ListError(f'{blocks} blocks, at most {MOST["blocks"]}: only the few big things such a place has')
        if c and blocks * max(1, len(c.people)) * c.long > MOST['work']:
            raise ListError(f'{blocks} blocks with {len(c.people)} characters for {c.long:g} seconds take too long to build. Take fewer blocks: {int(MOST["work"] / max(1, len(c.people)) / c.long)} are possible here')

    # ---- reading
    def read(self, text: str) -> Any:
        try:
            body = ast.parse(text).body
        except SyntaxError as e:
            raise ListError(f'line {e.lineno}: this can not be read ({e.msg}). One call per line: x = call(…), call(…) or x.call(…)') from None
        if len(body) > MOST['statements']:
            raise ListError(f'{len(body)} lines, at most {MOST["statements"]}')
        for n in body:
            try:
                self.line(n)
                self.grown()
            except (ListError, SystemExit) as e:
                raise ListError(f'line {n.lineno}: {e}') from None
            except (TypeError, ValueError, KeyError, IndexError, AttributeError, ZeroDivisionError, OverflowError):
                raise ListError(f'line {n.lineno}: a value does not fit here. Points are (x, z) for characters and (x, y, z) for things, times are seconds') from None
        if self.clip is None:
            raise ListError('clip(seconds) is missing')
        return self.clip

    def line(self, n: ast.stmt) -> None:
        if isinstance(n, ast.Expr) and isinstance(n.value, ast.Call):
            out = self.value(n.value)
            if isinstance(n.value.func, ast.Name) and n.value.func.id in BLOCKS:
                if self.room is None:
                    raise ListError("first the room: place('…'), walls(…) or outdoors(), then what stands in it")
                self.room += out
            elif isinstance(out, E.Place):
                if self.room is not None:
                    raise ListError('there is a room already: one list, one place')
                self.room = out
            return
        if isinstance(n, ast.Assign) and len(n.targets) == 1:
            to, out = n.targets[0], self.value(n.value)
            if isinstance(to, ast.Name):
                return self.name(to.id, out)
            if isinstance(to, ast.Tuple) and all(isinstance(x, ast.Name) for x in to.elts):
                if not isinstance(out, list) or len(out) != len(to.elts):
                    raise ListError(f'{len(to.elts)} names for {len(out) if isinstance(out, list) else 1}: as many names as characters')
                for x, v in zip(to.elts, out):
                    self.name(x.id, v)  # type: ignore[attr-defined]
                return None
            raise ListError('only names stand left of =: x = call(…). For the edge of the ground outdoors(…, front=160), for the camera camera_stays(back=-132)')
        raise ListError(next((h for k, h in HINTS.items() if isinstance(n, k)), 'one call per line: x = call(…), call(…) or x.call(…)'))

    def name(self, key: str, v: Any) -> None:
        if key in self.calls or key in READY:
            raise ListError(f'{key} is the name of a call: take another name' + (f', x = thing({key!r}, {key})' if key in READY else ''))
        if isinstance(v, E.Place) or v is None:
            raise ListError('this gives nothing to keep: write it without x =')
        self.names[key] = v

    def value(self, n: ast.expr) -> Any:
        if isinstance(n, ast.Constant):
            if isinstance(n.value, str) and len(n.value) > MOST['text']:
                raise ListError(f'a text has at most {MOST["text"]} letters')
            if n.value is None or isinstance(n.value, (bool, str)):
                return n.value
            if isinstance(n.value, (int, float)) and math.isfinite(n.value) and abs(n.value) <= MOST['number']:
                return n.value
            raise ListError(f'{n.value!r} is no value for a list')
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            v = self.value(n.operand)
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                return -v
        if isinstance(n, (ast.Tuple, ast.List)):
            if len(n.elts) > MOST['items']:
                raise ListError(f'at most {MOST["items"]} in one list')
            out = [self.value(x) for x in n.elts]
            return out if isinstance(n, ast.List) else tuple(out)
        if isinstance(n, ast.Name):
            if n.id in self.names:
                return self.names[n.id]
            if n.id in READY:
                return READY[n.id]
            if n.id in BLOCKS:
                raise ListError(f'{n.id} is a block that stands in the room: {n.id}(…) on a line of its own, and x = loose({n.id!r}) after clip(…) moves it')
            raise ListError(f'{n.id} is not known here. Names so far: ' + (', '.join(self.names) or 'none') + '. A text stands in quotes')
        if isinstance(n, ast.Attribute) and n.attr in ('at', 'face', 'how') and isinstance(n.value, ast.Name) and hasattr(self.names.get(n.value.id), 'how') and not isinstance(self.names[n.value.id], E.Thing):
            return getattr(self.names[n.value.id], n.attr)
        if isinstance(n, ast.Call):
            return self.call(n)
        raise ListError(next((h for k, h in VALUE_HINTS.items() if isinstance(n, k)), 'only values written out: numbers, texts, (x, z), […] and names from above'))

    def call(self, n: ast.Call) -> Any:
        if isinstance(n.func, ast.Name):
            said = n.func.id
            if said not in self.calls:
                raise ListError(f'there is no call {said}(…). There is: ' + ', '.join(sorted(self.calls)))
            fn = self.calls[said]
        elif isinstance(n.func, ast.Attribute):
            who = self.value(n.func.value)
            allowed: List[str] = list(PERSON) if isinstance(who, E.Person) else list(THING) if isinstance(who, E.Thing) else []
            said = n.func.attr
            if not allowed:
                raise ListError(f'{said}(…) belongs to a character or a thing of this list')
            if isinstance(who, E.Animal):
                allowed, fn = [said], self.of_animal(who, said)
            if said not in allowed:
                raise ListError(f'{"a character" if isinstance(who, E.Person) else "a thing"} has no {said}(…). There is: ' + ', '.join(allowed))
            if not isinstance(who, E.Animal):
                fn = getattr(who, said)
        else:
            raise ListError('a call is call(…) or x.call(…)')
        if any(isinstance(a, ast.Starred) for a in n.args) or any(k.arg is None for k in n.keywords):
            raise ListError('no * in a call: write the values out')
        a = [self.value(x) for x in n.args]
        k = {x.arg: self.value(x.value) for x in n.keywords}
        if said in BLOCKS or said in PARTS or said in ('walls', 'outdoors', 'camera_stays'):
            sizes(said, [*a, *k.values()])
        if said in ('sit_on', 'goes', 'wear') and any(isinstance(x, E.Animal) for x in [*a, *k.values()]):
            raise ListError('nobody sits on a character with sit_on(…): somebody who stands upright rides one on four legs, rides(…)' if said == 'sit_on' else 'Only a character that stands upright can carry or wear a thing in the 3D. Leave it to the words of the clip, and say in `note` that the 3D does not show it')
        if isinstance(n.func, ast.Attribute) and isinstance(who, E.Person) and said in LOOKS:
            i, to = LOOKS[said]
            if len(a) > i and isinstance(a[i], str):
                a[i] = self.spot(who, a[0], a[i])
            elif isinstance(k.get(to), str):
                k[to] = self.spot(who, a[0] if a else k.get('t0', 0), k[to])
        if said == 'walk':
            self.far(who, a, k)
        if isinstance(n.func, ast.Attribute):
            self.deeds[id(who)] = self.deeds.get(id(who), 0) + 1
            if self.deeds[id(who)] > MOST['deeds']:
                raise ListError(f'at most {MOST["deeds"]} lines for one character or thing')
        try:
            inspect.signature(fn).bind(*a, **k)
        except TypeError as e:
            raise ListError(f'{said}(…): {e}. It is {said}{inspect.signature(fn)}') from None
        return fn(*a, **k)
