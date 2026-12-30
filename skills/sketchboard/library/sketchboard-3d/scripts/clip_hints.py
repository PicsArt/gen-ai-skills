#!/usr/bin/env python3
"""
Say what to know before a clip's list is written.

    python3 scripts/clip_hints.py job.json

`job.json` is described in clip_scene.py. It prints one JSON line: `said` (each line of speech with who says it and how
long it takes), `before` (what stands before and after this clip, and the line to write so that it goes on from there),
`place` (whether its room is built, and what it looks like if not), `look` (what looks wrong with the characters,
and things of the room that seem to be pieces of one).

Python 3.9 or later, the standard library only, offline.
"""
from __future__ import annotations

import json
import os
import sys
from typing import Any, Dict, List

import _clip as engine
import _joins
import _said
from _input import InputError, load, world


def hints(data: Dict[str, Any], base: str = '.') -> Dict[str, Any]:
    w, _, look = world(data, base)
    engine.set_world(w)
    ask, names = w['ask'], {p['key']: p.get('name') or p['key'] for p in w['people']}
    words, long = ask.get('words') or '', ask.get('long') or 0
    room = (ask.get('place') or {}).get('room') or ask.get('where')
    about = next((p.get('look') for p in w['places'] if p['key'] == room), None)
    place = None if not room else f"place({room!r}): the room is there" if room in w['rooms'] else f"{room!r} is not built yet{': ' + about if about else ''}. Make it in this list, then keep({room!r})"
    lead = _joins.made_from(w, room)
    if lead:
        place = f"{room!r} is the room of {lead!r} at another time{': ' + about if about else ''}. place({lead!r}), below it only what is there now and wasn't, then keep({room!r})"
    if place and ask.get('whereBy') == 'start':
        place = f'When the words name another place, that one. Else {place}'
    return {'clip': w['clip'], 'said': _said.tell(words, long, names) or ['Nobody talks in it, as far as English words and quotes say. Written in another language: read it yourself'], 'before': _joins.before_list(w), 'place': place, 'look': [*look, *_joins.pieces((w['rooms'].get(room) or {}).get('room') or [])]}


def main(argv: List[str]) -> int:
    if len(argv) != 1 or argv[0].startswith('-'):
        sys.stderr.write('usage: clip_hints.py job.json\n')
        return 2
    try:
        data = load(argv[0])
        if not isinstance(data, dict):
            raise InputError(f'{argv[0]} is no JSON object')
        out = hints(data, os.path.dirname(argv[0]))
    except InputError as err:
        sys.stderr.write('clip_hints.py: ' + ' '.join(str(err).split()) + '\n')
        return 1
    except (TypeError, ValueError, KeyError, IndexError, AttributeError) as err:
        sys.stderr.write(f'clip_hints.py: the job does not have the form clip_scene.py describes ({type(err).__name__}: {err})\n')
        return 1
    print(json.dumps(out, ensure_ascii=False, separators=(',', ':')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
