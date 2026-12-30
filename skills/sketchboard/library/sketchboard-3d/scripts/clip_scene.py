#!/usr/bin/env python3
"""
Build the 3D of one clip from its list, with the texts of what everybody does.

    python3 scripts/clip_scene.py job.json c2.txt c2-1.json

`c2.txt` is what you write: the list, one call per line, then a line `---`, then the texts. Without `---` the 3D is
built without texts, and the answer says what everybody does, to write them by.

`job.json` is one JSON object:
    clip      its name, "c2"
    ask       the job as the board gives it: words, who, faces, where, whereBy, place, long, before, goes
    people    of the project: key, name, paint, tall, being
    places    of the project: key, look, from
    clips     the project's clips: n, where, who, goes, at, gone
    from      the bundles built before, as file names beside job.json, in the order they were built. The newest of each clip
              is enough. For a correction the version before must be among them
    edits     for a correction: the changed texts of the board (who, act, on, text, askedAt …)
    on        for a correction: the 3D it is about, "c2-1", as its document has it. Without it the newest
    off       for a correction: what the user wrote is off
    project, size   the project's id, and [width, height] of the picture; without size it is 9:16

`c2-1.json` is the bundle: {"kind":"sketchboard-3d","v":1,"scene":…,"acts":{"acts":[…],"what":"…"},"world":{…}}. It is written only when everything can
be used. Stdout is one JSON line: bundle, id, long, place, camera, look (what to look at once), notes, moves, acts (how
many), quiet (who has no text), what, putIn (texts that were added). A list or a text that can not be used exits 1, with one line on
stderr: where, what is wrong, and what to write instead.

Python 3.9 or later, the standard library only, offline. The same input gives the same output.
"""
from __future__ import annotations

import _thread
import json
import os
import re
import signal
import sys
import threading
from typing import Any, Dict, List

import _clip as engine
import _joins
import _stands
import _texts
from _input import KIND, V, InputError, load, world
from _list import ListError, Reader

LONGEST = 60   # seconds. The limits of the list keep a build far below this; it is the last stop


def opens_with_all(text: str, w: Dict[str, Any], clip: Any, out: Dict[str, Any]) -> Any:
    """(clip, what it built). Whoever acts and is missing in the first picture starts where they are first seen on their way."""
    if not clip.nearer:
        return clip, out
    notes = list(engine.NOTES)
    try:
        engine.set_world(w)
        new = Reader(clip.nearer).read(text)
        made = new.build()
        if not new.nearer and len(made['say']) < len(out['say']):
            engine.NOTES.extend(f'{k} starts at {at}, not where the list says: so the first picture shows them, and their way is shorter' for k, at in clip.nearer.items())
            return new, made
    except (SystemExit, ListError, ValueError, IndexError, ZeroDivisionError):
        pass   # not from there: then it stays as the list has it, and `look` says so
    engine.set_world(w)
    engine.NOTES[:] = notes
    return clip, out


def build(data: Dict[str, Any], base: str = '.') -> Dict[str, Any]:
    """{bundle, answer} of a job with its `list` and, when they are written, its `texts`."""
    text, lines = data.get('list'), data.get('texts')
    if not isinstance(text, str) or not text.strip():
        raise ListError('the list is empty: first the place, then clip(seconds), then the characters and what they do')
    w, before, look = world(data, base)
    me = w['clip']
    engine.set_world(w)
    clip = Reader().read(text)
    try:
        out = clip.build()
        clip, out = opens_with_all(text, w, clip, out)
        near, hint = _joins.after_build(w, clip, out['ends'])
        hint += _stands.hints(w, clip, out['scene']['camera']['yaw'])
    except SystemExit as e:
        raise ListError(str(e)) from None
    except (TypeError, ValueError, KeyError, IndexError, AttributeError, ZeroDivisionError, OverflowError, RecursionError) as e:
        raise ListError(f'the lines can be read, but the 3D can not be built from them ({type(e).__name__}: {e}). Look at the times, the points and the camera line') from None
    was = w['built'].get(me)
    number = int(was['name'].rsplit('-', 1)[1]) + 1 if was else 1
    name, ends, room = f'{me}-{number}', out['ends'], out['room']
    new = {'id': name, 'rooms': {**w['rooms'], **({ends['place']: room} if room else {})},
           'built': {**w['built'], me: {'name': name, 'place': ends['place'], 'start': ends['start'], 'end': {k: ends[k] for k in ('people', 'things')}}},
           'cameras': {**w['cameras'], name: out['scene']['camera']},
           'colors': {**w['colors'], **{p['key']: p['color'] for p in ends['people']}}}
    answer = {'id': name, 'long': clip.long, 'place': ends['place'], 'camera': out['camera'], 'look': [*look, *out['say'], *near, *hint, *_joins.pieces(out['scene']['room'])], 'notes': list(engine.NOTES), 'moves': _texts.moves(out['scene'], ends)}
    acts: Dict[str, Any] = {'acts': []}
    if isinstance(lines, str) and lines.strip():
        old = before_said = None
        away: List[Dict[str, Any]] = []
        if was or data.get('on'):
            src = data.get('on') or was['name']   # the highest number only says which one comes next
            if not isinstance(src, str) or not re.fullmatch(rf'{me}-\d+', src):
                raise ListError(f'"on" is the 3D of {me} the correction is about, like "{me}-1"')
            b = next((b for b in reversed(before) if b['world'].get('id') == src), None)
            if not data.get('on') and b:
                away = _texts.lost(data.get('edits') or [], src, me, {x['world'].get('id'): x['acts']['acts'] for x in before})
                if away and not _texts.anew(lines):
                    other = away[0]
                    raise ListError(f'the user wrote "{other["text"][:40]}" at {other["on"]}, and this goes on from {src}, which does not have it. Say in the job which 3D the correction is about: "on": "{other["on"]}", or "on": "{src}"')
            if not b and not _texts.anew(lines):
                raise ListError(f'the texts of {src} are needed: name its bundle in `from`, or begin the texts with the line `new` and write those of everybody')
            old = {'name': src, 'acts': b['acts']['acts'] if b else [], 'scene': b['scene'] if b else {}}
            before_said = b and b['acts'].get('what')
        words = ' '.join(x for x in (w['ask'].get('words'), data.get('off')) if x)
        t = _texts.write(lines, out['scene'], ends, me, w['people'], words, old, data.get('edits'), before_said)
        if t['bad']:
            raise ListError('texts: ' + ' | '.join(t['bad']))
        acts = {'acts': t['acts'], **({'what': t['what']} if t['what'] else {})}
        answer.update(acts=len(t['acts']), quiet=t['quiet'], what=t['what'], putIn=t['put_in'])
        answer['look'] += t['look']
        kept, here = {(x['who'], x['text']) for x in t['acts'] if x.get('mine')}, {p['key'] for p in ends['people']} | {_texts.own_key(out['scene'])}
        away = [x for x in away if x['who'] in here and (x['who'], x['text'].strip()) not in kept]
        if away:
            answer['look'].append('the user wrote these themselves, and they are not in it any more: ' + '; '.join(f'{x["who"]} {x["from"]:.1f}-{x["to"]:.1f} "{x["text"].strip()}"' for x in away) + '. Write each back with the same words, or say in the chat why it does not fit any more')
    else:
        answer.update(acts=0, next='look at the sheet, then write the texts below a line --- and build once more')
    return {'bundle': {'kind': KIND, 'v': V, 'scene': out['scene'], 'acts': acts, 'world': new}, 'answer': answer}


def main(argv: List[str]) -> int:
    if len(argv) != 3 or any(a.startswith('-') for a in argv):
        return fail('usage: clip_scene.py job.json list.txt bundle.json', 2)
    job, listed, to = argv
    if os.path.exists(to) and os.path.realpath(to) in (os.path.realpath(job), os.path.realpath(listed)):
        return fail('the bundle needs a file of its own', 2)
    signal.signal(signal.SIGINT, signal.default_int_handler)   # started in the background it is ignored, and the stop with it
    stop = threading.Timer(LONGEST, _thread.interrupt_main)
    stop.daemon = True
    try:
        data = load(job)
        if not isinstance(data, dict):
            raise InputError(f'{job} is no JSON object')
        base = os.path.dirname(job)
        if os.path.realpath(to) in [os.path.realpath(os.path.join(base, p)) for p in data.get('from') or [] if isinstance(p, str)]:
            raise InputError(f'{to} is a bundle this one is built from. A 3D that is there is never changed: take the next number')
        with open(listed, encoding='utf-8-sig') as f:
            text = f.read(200_000)
        parts = re.split(r'^---[ \t]*$', text, maxsplit=1, flags=re.M)
        stop.start()
        out = build({**data, 'list': parts[0], 'texts': parts[1] if len(parts) > 1 else None}, base)
        body = json.dumps(out['bundle'], separators=(',', ':'), ensure_ascii=False)
        with open(to, 'w', encoding='utf-8') as f:
            f.write(body)
    except (InputError, ListError, OSError, UnicodeDecodeError) as err:
        return fail(str(err))
    except KeyboardInterrupt:
        return fail(f'this list takes longer than {LONGEST} seconds to build: fewer blocks, characters and lines')
    finally:
        stop.cancel()
    print(json.dumps({'bundle': to, **out['answer']}, separators=(',', ':'), ensure_ascii=False))
    return 0


def fail(reason: str, code: int = 1) -> int:
    sys.stderr.write('clip_scene.py: ' + ' '.join(reason.split()) + '\n')
    return code


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
