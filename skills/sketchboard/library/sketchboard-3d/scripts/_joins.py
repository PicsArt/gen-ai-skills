"""What stands before and after a clip, and whether it goes on from there. `world` is the one of the builder: `built` says where everybody was."""
from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional, Tuple

import _acts as A
import _clip as E

World = Dict[str, Any]
Doc = Dict[str, Any]


def name(x: Any) -> Optional[str]:
    """The clip meant by a job's `before`: "c1" of "c1" or "c1-2"."""
    return x.split('-')[0] if isinstance(x, str) and x else None


def around(w: World, me: str) -> Tuple[Optional[str], Optional[str]]:
    """The clip before `me` and the one after it, or None."""
    row = [c['n'] for c in sorted((c for c in w.get('clips') or [] if not c.get('gone')), key=lambda c: c.get('at') or 0)]
    i = row.index(me) if me in row else None
    before = row[i - 1] if i else None
    after = row[i + 1] if i is not None and i + 1 < len(row) else None
    ask = w.get('ask') or {}
    return (name(ask['before']) if 'before' in ask else before), after


def of(w: World, x: str) -> Doc:
    """What the board knows of a clip; of the one that is built now, its job."""
    doc = next((c for c in w.get('clips') or [] if c.get('n') == x), {})
    return {**doc, **(w.get('ask') or {})} if x == w['clip'] else doc


def where(w: World, x: str) -> Optional[str]:
    """The room of a clip."""
    d, doc = w['built'].get(x) or {}, of(w, x)
    return d.get('place') or (doc.get('place') or {}).get('room') or doc.get('where')


def first_of(w: World, room: str) -> str:
    """The place a room began as, along `from`: "night" is the kitchen at night, and "kitchen-2" is the kitchen."""
    made = {p['key']: p.get('from') for p in w.get('places') or []}
    seen = [room if room in made else re.sub(r'-\d+$', '', room)]
    while made.get(seen[-1]) and made[seen[-1]] not in seen:
        seen.append(made[seen[-1]])
    return seen[-1]


def is_there(w: World, room: Optional[str], here: Optional[str], goes: Optional[str]) -> bool:
    """Can a clip `here` go on from one in `room`? In a room that looks different now only when somebody chose that it goes on: mostly time has passed."""
    return bool(room and here) and (room == here or goes == 'on' and first_of(w, room) == first_of(w, here))


def call(way: str, x: str, names: List[str]) -> str:
    return (', '.join(names) + ' = ' if names else '') + f'{way}(' + ', '.join(map(repr, [x, *names])) + ')'


def pieces(room: List[Doc]) -> List[str]:
    """A hint when things of a room seem to be pieces of one: "drawer bottom" and "drawer front". The words for the AI video count every name as a thing."""
    groups: Dict[str, List[str]] = {}
    for n in dict.fromkeys(A.kind(x['name']) for x in room):
        whole = n.lower().split()
        while len(whole) > 1 and whole[-1] in A.PART:   # only at the end: a "front door" and a "door" are two things
            whole.pop()
        groups.setdefault(' '.join(whole), []).append(n)
    return [f'{", ".join(names)}: pieces of one thing? Then one stand({whole!r}, […]) with all their blocks: the AI video is told every name as a thing of its own. What moves by itself keeps its own name'
            for whole, names in groups.items() if len(names) > 1]


def made_from(w: World, room: Optional[str]) -> Optional[str]:
    """The room that is built already and is the same one as `room`, which isn't: one of them is made `from` the other, the same room on another evening."""
    if not room or room in w['rooms']:
        return None
    of_room = lambda key: [k for k in w['rooms'] if re.fullmatch(rf'{re.escape(key)}(-\d+)?', k)]
    near: List[str] = [room]
    for key in near:   # first the one it is made from, then those made from it
        built = of_room(key) if key != room else []
        if built:
            return max(built, key=lambda k: int(k[len(key) + 1:] or 1))
        near += [x for x in [*(p.get('from') for p in w['places'] if p['key'] == key), *(p['key'] for p in w['places'] if p.get('from') == key)] if isinstance(x, str) and x and x not in near]
    return None


def went(x: Doc) -> str:
    return x['name'] + (' (gone)' if x['at'][1] < -100 else ' (lies there now)' if abs(x['turn'][1]) > 45 else ' (somewhere else now)')


def theirs(w: World, x: str, who: List[str], until: str) -> Tuple[Dict[str, str], Dict[str, str]]:
    """What `who` have with them at the end of clip `x`: (what is surely theirs, what may be). What may stay there, be somebody else's or have
    changed hands before `until` is only told, never asked for: the lists don't say it, the story does."""
    d = w['built'][x]
    P = {p['key']: p['at'] for p in d['end']['people']}
    beasts = [p for p in d['end']['people'] if p['key'] in who and p.get('animal') and not p.get('block')]
    sure: Dict[str, str] = {}
    maybe: Dict[str, str] = {}
    for t in d['end']['things']:
        if t.get('loose') or not t.get('parts'):
            continue   # a door of the place
        if t.get('how'):
            if t['how'][0] not in who:
                continue
            how, doubt = f"{t['how'][0]} has it", ''
        else:
            (x0, x1), (z0, z1), top = E.extent(t['parts'])
            big, up = max(x1 - x0, z1 - z0, top), t['at'][1]
            far = {k: math.dist(at, (t['at'][0], t['at'][2])) for k, at in P.items()}
            by = next((p['key'] for p in beasts if 25 < up <= p['tall'] and big <= 40 and far[p['key']] < 30 + 0.6 * p['tall']), None)
            near = sorted((k for k in P if far[k] < 110), key=lambda k: far[k])
            k = by or next((n for n in near if n in who), None)
            if not k or not by and (big > 130 or abs(up) > 40):
                continue   # a bench stays, what hangs or was put out of sight too
            others = [n for n in near if n not in who]
            how = f'in front of {k}, {up:.0f} cm up' if by else f'beside {k}' + (f', {up:.0f} cm up' if up > 15 else '')
            doubt = f'. If {k} was given it, it comes along; if it stands on something there, it stays' if by else '. If it stands on something there, it stays' if up > 15 else ''
            doubt += f". {' and '.join(others)} stood there too: it comes along only if it is {k}'s" if others else ''
        doubt += later(w, x, t, who, until)
        (maybe if doubt else sure)[t['name']] = how + doubt
    return sure, maybe


def later(w: World, x: str, t: Doc, who: List[str], until: str) -> str:
    """Where a thing like `t` was last seen between the clips `x` and `until`: the same one, or one of two. Only the story says which."""
    row = [c['n'] for c in sorted((c for c in w.get('clips') or [] if not c.get('gone')), key=lambda c: c.get('at') or 0)]
    if x not in row or until not in row:
        return ''
    last = lambda q: q['name'].lower().split()[-1:]
    for y in reversed(row[row.index(x) + 1:row.index(until)]):
        for q in (w['built'].get(y) or {'end': {'things': []}})['end']['things']:
            if q.get('loose') or not (last(q) == last(t) or q.get('parts') == t['parts']):
                continue
            has = q['how'][0] if q.get('how') else None
            if has in who:
                return ''   # they still have it
            gone = not has and q['at'][1] < -100
            return (f". At the end of {y} {f'{has} has one like it' if has else 'one like it is gone' if gone else 'there is one like it'}: "
                    f"if it is the same one, it {f'is with {has}' if has else 'stays gone' if gone else 'is there'}; if there are two, this one comes along too")
    return ''


def told(d: Doc, sure: Dict[str, str], maybe: Dict[str, str], rule: str) -> str:
    """Both kinds for a hint, each with what it asks for."""
    return '. '.join(([f'What they have with them at its end: {carried(d, sure)}. {rule}'] if sure else [])
                     + ([f'What may be theirs too, you know the story: {carried(d, maybe)}'] if maybe else []))


READY = ('flowers', 'cup', 'phone', 'bag', 'book', 'pizza', 'bottle', 'umbrella', 'headphones', 'hat', 'cap', 'glasses', 'backpack', 'suitcase')


def carried(d: Doc, had: Dict[str, str]) -> str:
    """The same with the line that makes the thing again, where it is one of the ready ones."""
    out = []
    for k, how in had.items():
        parts = next(x['parts'] for x in d['end']['things'] if x['name'] == k)
        bare = [{a: b for a, b in p.items() if a != 'color'} for p in parts]
        ready = next((n for n in READY if [{a: b for a, b in p.items() if a != 'color'} for p in getattr(E, n)] == bare), None)
        colors = list(dict.fromkeys(p['color'] for p in parts))
        line = f"thing({k!r}, {ready}" + (f", color={colors[0]!r}" if len(colors) == 1 and colors != [getattr(E, ready)[0]['color']] else '') + ', …)' if ready else f"the same blocks as in that list, {', '.join(colors)}"
        out.append(f'{k} ({how}: {line})')
    return ', '.join(out)


def earlier(w: World, a: str, me: str, who: List[str]) -> List[str]:
    """What those have with them who are not in the clip before, `a`, but were in one further back."""
    row = [c['n'] for c in sorted((c for c in w.get('clips') or [] if not c.get('gone')), key=lambda c: c.get('at') or 0)]
    if a not in row or me not in row or row.index(a) > row.index(me):
        return []
    out, left = [], list(who)
    for x in reversed(row[:row.index(a)]):
        d = w['built'].get(x)
        here = [k for k in left if d and any(p['key'] == k for p in d['end']['people'])]
        left = [k for k in left if k not in here]
        had = theirs(w, x, here, me) if here else ({}, {})
        if any(had):
            out.append(f"Last seen in {x} ({d['name']}): {', '.join(here)}. " + told(d, *had, 'It comes along too, unless the words say otherwise or it belongs to that place'))
    return out


def before_list(w: World) -> List[str]:
    """Before the list is written: what stands before and after this clip, and the line to write."""
    me = w['clip']
    a, b = around(w, me)
    here, ask = where({**w, 'built': {**w['built'], me: {}}}, me), of(w, me)
    who, out = ask.get('who') or [], []
    for x, way in ((a, 'ends'), (b, 'starts')):
        if not x or way == 'starts' and of(w, x).get('goes') == 'other':
            continue   # time passes before it
        d = w['built'].get(x)
        if way == 'ends' and ask.get('goes') == 'other':
            if is_there(w, where(w, x), here, 'on'):
                out.append(('The user chose "Another moment here"' if where(w, x) == here else 'Another moment, in the same room as it looks now') + f': this clip does not go on from {x}, time has passed. Everybody with person(…) where the words want them, then new_start(\'another moment\')'
                           + (f'. What was put down or fell there, if it still lies there: ends({x!r}, people=False)' if d and E.moved(d) else ''))
            continue
        if way == 'ends':
            back = {p['key'] for p in d['end']['people']} if d else set()
            out += earlier(w, x, me, [k for k in who if k not in back])
        goes = (ask if way == 'ends' else of(w, x)).get('goes')
        if not d:
            if way == 'ends' and is_there(w, where(w, x), here, goes):
                out.append(f'Before it: {x}, the same place, not built yet: nobody knows where they stand at its end. Place them by the words, with person(…)')
            continue
        if way == 'ends' and here and not is_there(w, d['place'], here, goes):
            sure, maybe = theirs(w, x, who, me)
            if sure or maybe:
                out.append(f'Before it: {x}, in another place. ' + told(d, sure, maybe, 'That comes along, the same thing in the hand or set down beside them, unless the words say otherwise or it belongs to that place. '
                           f'Not in this clip? Then `note` says it: "The {next(iter(sure), "")} is not in this clip."'))
        if not is_there(w, d['place'], here, goes):
            continue
        P = {p['key']: p for p in d['end' if way == 'ends' else 'start']['people']}
        names, new = [k for k in who if k in P], [k for k in who if k not in P]
        stay = [k for k in P if k not in who] if way == 'ends' else []   # whoever is there stays, picked or not
        head = f"{'Before' if way == 'ends' else 'After'} it: {x}, the same {'place' if d['place'] == here else 'room, which looks different now'}, its 3D is {d['name']}. "
        out.append(head + (f"{'The user chose that it goes on from there' if ask.get('goes') == 'on' else 'Unless the words say that time has passed'}: {call('ends', x, names + stay)}" if way == 'ends'
                           else f"If no time passes until then: {call('starts', x, names)}, and walk them there (a.at, a.face)"))
        out += [f'  {k} {E.spoken(P[k])}' for k in names]
        if new and way == 'ends':
            out.append(f"  not in it: {', '.join(new)}, place them with person(…)")
        if stay:
            out += [f'  {k} {E.spoken(P[k])}' for k in stay]
            out.append(f"  Still there, though nobody picked them: {', '.join(stay)}. They stay as they are and do nothing, unless the words say otherwise. A text for each, and say it in `note`")
        go = E.moved(d) if way == 'ends' else []
        if go:
            out.append(f"  In it moved: {', '.join(map(went, go))}. ends brings that. Did it not happen in the version that plays now: still={[x['name'] for x in go]!r}")
    return out


def off(p: Doc, q: Doc) -> str:
    """How far somebody, p, is from where and how they should be, q."""
    far, turn = math.dist(p['at'], q['at']), abs(E.near_way(p['face'] - q['face']))
    a, b = E.posture(p), E.posture(q)
    return ', '.join(([f'{far:.0f} cm away'] if far > 30 else []) + ([f'turned by {turn:.0f} degrees'] if turn > 30 and a == b != 'lying' else []) + ([f'{a}, not {b}'] if a != b else []))


def after_build(w: World, clip: Any, ends: Doc) -> Tuple[List[str], List[str]]:
    """(what to look at, hints): does the clip start where the one before it ended? `ends`: its own start and end."""
    me = w['clip']
    a, b = around(w, me)
    here = ends['place']
    look: List[str] = []
    hint: List[str] = []
    for x, way in ((a, 'ends'), (b, 'starts')):
        d = w['built'].get(x) if x else None
        if x and of(w, me if way == 'ends' else x).get('goes') == 'other':   # not from there: the user chose "Another moment here"
            if way == 'ends' and clip.joined and not clip.anew:
                look.append(f'the user chose "Another moment here", and this begins as {x} ended: person(…) for everybody and new_start(\'another moment\')')
            continue
        goes = of(w, me if way == 'ends' else x).get('goes') if x else None
        if way == 'ends' and d and here and not is_there(w, d['place'], here, goes) and not clip.joined:
            have = {t for n in [*(q.name for q in clip.things), *(q.get('name', '') for q in clip.place.room)] for t in n.lower().split()}
            had = {k: how for k, how in theirs(w, x, [p.name for p in clip.people], me)[0].items() if k.lower().split()[-1] not in have}
            if had:
                hint.append(f'at the end of {x} they had: {carried(d, had)}, and it is not in this clip. Put it beside them or in the hand, or say in `note` that it is not here')
        if way == 'ends' and clip.joined:   # what the list goes on from counts
            x, was = clip.joined
            d = {'place': here, 'end': {'people': list(was.values())}}
        if not d or not is_there(w, d['place'], here, goes) or way == 'ends' and clip.anew:
            continue
        P = {p['key']: p for p in (ends['start']['people'] if way == 'ends' else ends['people'])}
        Q = {p['key']: p for p in d['end' if way == 'ends' else 'start']['people']}
        wrong = [(k, far) for k in P if k in Q for far in [off(P[k], Q[k])] if far]
        left = [k for k in Q if k not in P] if way == 'ends' else []
        if left:
            hint.append(f"still there when {x} ended, and not in this clip: {', '.join(left)}. Unless the words say that they are gone: {call(way, x, list(Q))}")
        if not wrong:
            continue
        every, do = '; '.join(f'{k} {far}' for k, far in wrong), call(way, x, [k for k, _ in wrong])
        if way == 'ends':
            look.append(f"they do not start where {x} left them: {every}. {do}, or new_start('why it starts anew')")
        else:
            hint.append(f'after it comes {x}, and they begin it elsewhere: {every}. If no time passes: {do}')
    return look, hint
