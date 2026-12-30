"""Reads a job and the bundles built before it, for the scripts of this skill."""
from __future__ import annotations

import json
import os
import re
from typing import Any, Dict, List, Tuple

import _check

KIND, V = 'sketchboard-3d', 1


class InputError(Exception):
    """What is wrong with the input, in one line."""


def load(path: str) -> Any:
    try:
        with open(path, encoding='utf-8-sig') as f:
            return json.load(f)
    except (OSError, ValueError) as err:
        raise InputError(f'cannot read {path}: {err}') from None


def bundle(path: str) -> Dict[str, Any]:
    d = load(path)
    if not isinstance(d, dict) or d.get('kind') != KIND or d.get('v') != V or not all(isinstance(d.get(k), t) for k, t in (('scene', dict), ('acts', dict), ('world', dict))) or not isinstance(d['acts'].get('acts'), list):
        raise InputError(f'{path} is no bundle of clip_scene.py')
    return d


def version(name: str) -> int:
    return int(name.rsplit('-', 1)[1])


def knows(w: Dict[str, Any], clip: str) -> int:
    """Which version of a clip these bundles had seen; 0: none."""
    d = (w.get('built') or {}).get(clip)
    return version(d['name']) if d else 0


def merged(worlds: List[Dict[str, Any]]) -> Dict[str, Any]:
    """What is known from several bundles, given in the order they were built."""
    out: Dict[str, Any] = {'rooms': {}, 'built': {}, 'cameras': {}, 'colors': {}}
    for i, w in enumerate(worlds):
        before = worlds[:i + 1]
        for key, room in (w.get('rooms') or {}).items():
            was = out['rooms'].get(key) or {}
            more, new = dict(was.get('more', {})), room.get('more', {})
            for clip in [*dict.fromkeys([*more, *new])]:   # what a clip put into the room: its newest version says it, also that it took it out again
                if knows(w, clip) >= max(knows(x, clip) for x in before if key in (x.get('rooms') or {})):
                    if clip in new:
                        more[clip] = new[clip]
                    else:
                        del more[clip]
            out['rooms'][key] = {**(was if was.get('n', 0) > room.get('n', 0) else room), 'more': more}
        for key, d in (w.get('built') or {}).items():
            if key not in out['built'] or version(d['name']) >= version(out['built'][key]['name']):
                out['built'][key] = d
        out['cameras'].update(w.get('cameras') or {})
        out['colors'].update(w.get('colors') or {})
    return out


def rooms_of(rooms: Dict[str, Any], clip: str, seen: Dict[str, Any]) -> None:
    """What `clip` made of the rooms, or put into them, is as the 3D of it that plays has it: `seen`. A newer one that doesn't play may have a table where somebody stands now. Of a room it never saw it has put nothing into it."""
    for key, room in rooms.items():
        its = seen.get(key) or {}
        own = (its.get('more') or {}).get(clip)
        more = {k: v for k, v in {**(room.get('more') or {}), clip: own}.items() if v}
        rooms[key] = {**(its if its.get('clip') == clip == room.get('clip') else room), 'more': more}   # another clip may have made it anew since


def world(data: Dict[str, Any], base: str = '.') -> Tuple[Dict[str, Any], List[Dict[str, Any]], List[str]]:
    """(the world for the builder, the bundles, what to look at) of a job."""
    me = data.get('clip')
    if not isinstance(me, str) or not re.fullmatch(r'c\d+', me):
        raise InputError('"clip" is the name of this clip, like "c2"')
    ask, paths = data.get('ask') or {}, data.get('from') or []
    if not isinstance(ask, dict) or not isinstance(paths, list) or not all(isinstance(p, str) for p in paths):
        raise InputError('"ask" is the job as the board gives it, "from" a list of the bundles built before')
    faces = [{'tall': 170, **f} for f in ask.get('faces') or [] if isinstance(f, dict)]
    cast = data.get('people') or []
    known = {p.get('key') for p in cast if isinstance(p, dict)} if isinstance(cast, list) else set()
    cast = [*cast, *(f for f in faces if f.get('key') not in known)] if isinstance(cast, list) else cast
    bad, look = _check.people(cast)
    if bad:
        raise InputError('; '.join(bad))
    before = [bundle(os.path.join(base, p)) for p in paths]
    w = merged([*(b['world'] for b in before), data.get('world') or {}])
    given: Dict[str, Dict[str, Any]] = {}
    plays: Dict[str, Dict[str, Any]] = {}   # of another clip the bundle in `from` counts, also when a later one knows a newer 3D of it that does not play
    for b in before:
        d = b['world'].get('id') and (b['world'].get('built') or {}).get(b['world']['id'].rsplit('-', 1)[0])
        if d and not d['name'].startswith(f'{me}-') and version(d['name']) >= version(given.get(d['name'].rsplit('-', 1)[0], d)['name']):
            given[d['name'].rsplit('-', 1)[0]], plays[d['name'].rsplit('-', 1)[0]] = d, b['world']
    w['built'].update(given)
    for clip, seen in plays.items():
        rooms_of(w['rooms'], clip, seen.get('rooms') or {})
    on = next((b['world'] for b in reversed(before) if data.get('on') and b['world'].get('id') == data['on']), None)
    if on:   # a correction: of this clip's own versions the one it is about
        rooms_of(w['rooms'], me, on.get('rooms') or {})
    mine = data.get('on') or (w['built'].get(me) or {}).get('name')
    had = next((b['scene'].get('place') for b in reversed(before) if mine and b['world'].get('id') == mine), None)   # the room of the 3D it goes on from
    place = ask.get('place') or {}
    places = [p for p in data.get('places') or [] if isinstance(p, dict)]
    if place:   # the card, as the job has it. What it is made from stands with the places
        lead = next((p['from'] for p in places if p.get('key') == place.get('key') and p.get('from')), None)
        places.append({'key': place.get('room') or place.get('key'), 'look': place.get('look'), **({'from': lead} if lead else {})})
    return {**w, 'clip': me, 'video': data.get('project') or 0, 'size': data.get('size'), 'people': cast, 'clips': data.get('clips') or [], 'ask': ask, 'had': had,
            'places': list({p.get('key'): {k: p.get(k) for k in ('key', 'look', 'from') if k in p} for p in places}.values()), **({'who': ask['who']} if ask.get('who') else {})}, before, look
