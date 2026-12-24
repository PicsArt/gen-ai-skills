#!/usr/bin/env python3
"""
Place a transcript in one of the caption styles (`../data/caption-styles/<group>.json`): the
words grouped into short phrases, the style sized for the video.

    python3 scripts/caption_styles.py --list [group]
    python3 scripts/caption_styles.py style.json
    python3 scripts/caption_styles.py < style.json

The input is one JSON object:

    {
      "style": "miami-outrun",
      "transcript": "transcript.json",
      "width": 1080,
      "height": 1920,
      "language": "en",
      "timeOffset": 0
    }

- `style` is a style id. `--list` prints each one's group, id, name and what it looks like.
- `transcript` is read as `caption_looks.py` reads it: a `picsart_media_transcribe` result, or the
  path of a file that holds it. Word times stay as measured.
- `width` and `height` are the scene's composition size in pixels.
- `language` defaults to the transcript's. `timeOffset` is passed through to the layer.

It prints one JSON line, `{layers}`: the layer to add over the footage, `{id, content}`. Input it
cannot read exits 1, with one line on stderr.

Python 3.9 or later, the standard library only, offline.
"""
from __future__ import annotations

import copy
import json
import os
import sys

from caption_looks import GROUPING, InputError, cues, read_transcript, segment, settle

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'data', 'caption-styles')
WIDTH, HEIGHT = 1080, 1920  # the frame the styles' pixel sizes are written for


def load():
    styles = {}
    for name in sorted(os.listdir(DATA)):
        group, ext = os.path.splitext(name)
        if ext == '.json':
            with open(os.path.join(DATA, name), encoding='utf-8') as f:
                styles.update((i, dict(s, group=group)) for i, s in json.load(f).items())
    return styles


STYLES = load()


def scaled(value, by):
    if isinstance(value, list):
        return [scaled(v, by) for v in value]
    out = round(value * by, 2)
    return int(out) if out == int(out) else out


def fit(style, width, height):
    """The style's pixel sizes, written for a 1080x1920 frame, at this frame's size."""
    by = height / HEIGHT
    style = copy.deepcopy(style)
    style['font']['size'] = scaled(style['font']['size'], by)
    if 'offset' in style:
        style['offset'] = scaled(style['offset'], by)
    if 'wrapWidth' in style:
        style['wrapWidth'] = scaled(style['wrapWidth'], width / WIDTH)
    for effect in style.get('effects', []):
        for key in ('width', 'offset', 'blur'):
            if key in effect['params']:
                effect['params'][key] = scaled(effect['params'][key], by)
    return style


def captions(words, untimed):
    """Phrases of timed words; a segment without word times stays one caption none crosses."""
    untimed = sorted(untimed, key=lambda u: u['start'])
    runs = {}
    for w in words:
        runs.setdefault(sum(u['start'] <= w['start'] for u in untimed), []).append(w)
    timed = [c for k in sorted(runs)
             for c in cues(runs[k], GROUPING['phrase'], untimed[k - 1]['end'] if k else 0.0)]
    return settle(sorted(timed + untimed, key=lambda c: c['start']))


def size(spec, key):
    value = spec.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not 0 < value < float('inf'):
        raise InputError(f'{key}: expected the composition\'s {key} in pixels')
    return value


def place(spec):
    if not isinstance(spec, dict):
        raise InputError('expected one JSON object')
    style = spec.get('style')
    if not isinstance(style, str) or style not in STYLES:
        raise InputError(f'style: no caption style {json.dumps(style)}; --list prints them')
    width, height = size(spec, 'width'), size(spec, 'height')
    words, untimed, language = read_transcript(spec.get('transcript'))
    if not words and not untimed:
        raise InputError('transcript: no spoken words to caption')
    transcript = {'segments': [segment(c, None, None) for c in captions(words, untimed)]}
    if spec.get('language') or language:
        transcript['language'] = spec.get('language') or language
    content = {'kind': 'captions', 'style': fit(STYLES[style]['style'], width, height),
               'transcript': transcript}
    if spec.get('timeOffset'):
        content['timeOffset'] = spec['timeOffset']
    return {'layers': [{'id': 'captions', 'content': content}]}


def listing(group=None):
    rows = [f"{s['group']}  {i}  {s['name']}: {s['about']}" for i, s in STYLES.items()
            if group in (None, s['group'])]
    if not rows:
        groups = ', '.join(dict.fromkeys(s['group'] for s in STYLES.values()))
        raise InputError(f'no group {group}; the groups are {groups}')
    return '\n'.join(rows)


def main(argv):
    try:
        if argv[1:2] == ['--list']:
            print(listing(*argv[2:3]))
            return 0
        if len(argv) > 1:
            with open(argv[1], encoding='utf-8') as f:
                spec = json.load(f)
        else:
            spec = json.load(sys.stdin)
        result = place(spec)
    except (InputError, OSError, ValueError) as err:
        print(str(err), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
