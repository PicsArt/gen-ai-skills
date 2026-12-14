#!/usr/bin/env python3
"""
Lay a music bed under a scene's speech: one audio layer, faded in and out, that dips under every
spoken stretch and comes back between them.

    python3 scripts/music_bed.py input.json
    python3 scripts/music_bed.py < input.json

The input is one JSON object:

    {
      "scene": { the scene, as it was approved } or "scene.json",
      "transcripts": {"talk": "transcript-talk.json", "vo-1": "transcript-vo-1.json"},
      "music": {"url": "https://cdn.picsart.com/...", "duration": 32.0},
      "level": 30,
      "duck": 15
    }

- `scene` is the scene the user approved. Speech is read from it where it plays: a clip of a
  `track` layer, an `audio` layer, or a `media` layer with a `duration` (a presenter's take over
  the picture), whose asset has a transcript, at that clip's or layer's place and trim. So a clip the user retrimmed in the editor is read as they left it.
  The same is read inside a nested scene (a `scene_ref` to a `scene` asset: a nested panel or head
  bubble), on the parent's clock through its trim and speed, until the layer ends. A source the
  nested scene renames (panels.py's `rec`) is read by the id the parent declares for its uri.
- `transcripts` maps an asset id in the scene to its `picsart_media_transcribe` result (or that
  result's `transcript`), or to the path of a file that holds it.
- `music` is the generated bed: its hosted `url`, and its `duration` in seconds, as the
  generation or `picsart_media_probe` reports it. It must be at least as long as the scene.
- `level` is the bed's volume between lines and `duck` its volume under speech, as the scene's
  volume percent (0 to 100). Both are optional: 30 and 15 by default.
- Mixer settings belong at the root beside `music`; misplaced settings are rejected.
- `floorDb` limits speech attenuation relative to `level` (default 6 dB); `duck` is a requested
  volume percent, clamped up to that floor. Fades and explicit range caps can fall below it.
- `attack` / `release` are positive seconds (defaults 0.15 / 0.6).
- `mergeGap` is seconds (default 0.8): speech closer than it to the next speech is one stretch.
- `fadeIn` / `fadeOut` are seconds (defaults 0 / 0.2): frame zero has sound.
- `offset` starts into the track in source seconds (default 0); enough audio must remain.
- `ranges` is a list of {start, end, level}, scene seconds and volume percent: explicit caps.
- `gainDb` applies gain in dB after the envelope (default 0; -60 to 60); output volume may exceed
  100. Measure the mix and check peaks for clipping after boosting.

Speech closer than `mergeGap` (0.8 s) to the next speech is one stretch, so the bed does not pump between
words. The bed reaches `duck` as a stretch starts, from `attack` seconds before it, and returns to `level`
over `release` seconds after it ends; in a pause shorter than the two together, both shorten to fit
it, so the bed still comes back there. It prints one JSON line, `{scene, speech, notes}`: the scene with the
bed's asset and its `music` audio layer added, the spoken stretches it ducked under on the
scene's clock, and `notes`. Input it cannot place a bed from exits 1, with one line on stderr that
says what is wrong.

Python 3.9 or later, the standard library only, offline.
"""
from __future__ import annotations

import bisect
import copy
import json
import math
import os
import sys
from typing import Any, Dict, List, Tuple

USAGE = 'usage: music_bed.py [input.json]; with no file, the input is read from stdin'

LEVEL = 30
DUCK = 15
FADE_IN = 0.0
FADE_OUT = 0.2
ATTACK = 0.15
RELEASE = 0.6
MERGE_GAP = 0.8
HOLD = 0.05
LAYER_ID = 'music'

Json = Dict[str, Any]
Span = Tuple[float, float]


class InputError(ValueError):
    """Input a bed cannot be placed from; the message says what to change."""


def number(value: Any, what: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise InputError(f'{what} must be a number')
    return float(value)


def read_json(value: Any, base: str, what: str) -> Any:
    if not isinstance(value, str):
        return value
    path = os.path.join(base, value)
    try:
        with open(path, encoding='utf-8-sig') as f:
            return json.load(f)
    except (OSError, UnicodeDecodeError) as err:
        raise InputError(f'{what}: cannot read {path}: {err}')
    except json.JSONDecodeError as err:
        raise InputError(f'{what}: {path} is not JSON: {err}')


def spoken(asset_id: str, transcript: Any) -> List[Span]:
    """Each stretch of speech on the source's clock: its words where timed, else its segments."""
    if isinstance(transcript, dict) and isinstance(transcript.get('transcript'), dict):
        transcript = transcript['transcript']
    segments = transcript.get('segments') if isinstance(transcript, dict) else None
    if not isinstance(segments, list):
        raise InputError(f'transcripts "{asset_id}" must be the picsart_media_transcribe result, or its transcript')
    spans = []
    for seg in segments:
        words = seg.get('words') or []
        if words:
            spans += [(float(w['start']), float(w['end'])) for w in words]
        else:
            spans.append((float(seg['start']), float(seg['end'])))
    return spans


def heard_until(at: float, length: float, trim: Any, speed: float) -> float:
    """When a source stops being heard: its place's end, or sooner where its trim runs out."""
    if not trim:
        return at + length
    return at + min(length, (number(trim['out'], 'trim out') - number(trim['in'], 'trim in')) / speed)


def windows(scene: Json) -> Tuple[List[Json], float]:
    """Where each source plays on the scene's clock, and when the scene ends."""
    out = []
    end = 0.0
    assets = scene.get('assets') or []
    declared = [{'id': k, **v} for k, v in assets.items() if isinstance(v, dict)] if isinstance(assets, dict) else [a for a in assets if isinstance(a, dict)]
    images = {a.get('id') for a in declared if a.get('type') == 'image'}
    lengths = {a.get('id'): a['duration'] for a in declared if isinstance(a.get('duration'), (int, float)) and not isinstance(a.get('duration'), bool)}
    scenes = {a.get('id'): a.get('scene') for a in declared if a.get('type') == 'scene'}
    uri_of = {a.get('id'): a.get('uri') for a in declared if isinstance(a.get('uri'), str)}
    by_uri: Dict[str, List[Any]] = {}
    for a in declared:
        if isinstance(a.get('uri'), str):
            by_uri.setdefault(a['uri'], []).append(a.get('id'))
    def declared_source(content: Json) -> None:
        inline = content.get('asset')
        if (not content.get('muted') and isinstance(inline, dict)
                and inline.get('type') in ('audio', 'video')
                and content.get('assetId') not in {a.get('id') for a in declared}):
            raise InputError('unmuted inline audio/video source: declare an asset id and key transcripts by that id')

    spanning = []
    composed = (scene.get('composition') or {}).get('duration')
    for layer in scene.get('layers') or []:
        if not isinstance(layer, dict):
            continue
        content = layer.get('content') or {}
        declared_source(content)
        at = number(layer.get('start', 0), f'layer "{layer.get("id")}" start')
        if content.get('kind') == 'track':
            # With no composition duration the track stops at its own layer's end, as reel_text.py
            # reads it: a clip that runs over is cut there. With one, the composition decides.
            stop = math.inf
            if composed is None and layer.get('duration') is not None:
                stop = at + number(layer['duration'], f'layer "{layer.get("id")}" duration')
            for i, clip in enumerate(content.get('clips') or []):
                media = clip.get('content') or {}
                if not content.get('muted'):
                    declared_source(media)
                trim = media.get('trim')
                speed = number(media.get('speed', 1), f'clips[{i}] speed')
                if clip.get('duration') is not None:
                    length = number(clip['duration'], f'clips[{i}] duration')
                elif trim:
                    length = (number(trim['out'], 'trim out') - number(trim['in'], 'trim in')) / speed
                else:
                    raise InputError(f'clips[{i}] has no duration and no trim, so its length is unknown')
                if not media.get('muted') and media.get('assetId') not in images and at < stop:
                    out.append({'asset': media.get('assetId'), 'start': at, 'end': min(heard_until(at, length, trim, speed), stop),
                                'in': float(trim['in']) if trim else 0.0, 'speed': speed})
                at += length
            end = max(end, min(at, stop))
        elif content.get('kind') == 'audio':
            trim = content.get('trim')
            speed = number(content.get('speed', 1), 'speed')
            if layer.get('duration') is not None:
                length = number(layer['duration'], f'layer "{layer.get("id")}" duration')
            elif trim:
                # The trim is in source seconds; at `speed` it plays for that long over the speed.
                length = (number(trim['out'], 'trim out') - number(trim['in'], 'trim in')) / speed
            else:
                # No duration and no trim: it spans the composition and bounds nothing, heard from the
                # start of its source until the composition ends, or sooner where its asset runs out.
                if not content.get('muted'):
                    source = lengths.get(content.get('assetId'))
                    spanning.append({'asset': content.get('assetId'), 'start': at, 'in': 0.0, 'speed': speed,
                                     'end': at + source / speed if source is not None else math.inf})
                continue
            if not content.get('muted'):
                out.append({'asset': content.get('assetId'), 'start': at, 'end': heard_until(at, length, trim, speed),
                            'in': float(trim['in']) if trim else 0.0, 'speed': speed})
            end = max(end, at + length)
        elif content.get('kind') == 'media' and layer.get('duration') is not None:
            # A clip over the picture that plays its own sound: a presenter's take, say.
            length = number(layer['duration'], f'layer "{layer.get("id")}" duration')
            trim = content.get('trim')
            if not content.get('muted') and content.get('assetId') not in images:
                speed = number(content.get('speed', 1), 'speed')
                out.append({'asset': content.get('assetId'), 'start': at, 'end': heard_until(at, length, trim, speed),
                            'in': float(trim['in']) if trim else 0.0, 'speed': speed})
            end = max(end, at + length)
        elif content.get('kind') == 'scene_ref' and (isinstance(content.get('asset'), dict) or content.get('assetId') in scenes):
            # A nested scene, a panel or a head bubble clipped by nesting: its sources play on its
            # own clock, from its trim's in, at its speed, for as long as the layer lasts.
            inner = content['asset'].get('scene') if isinstance(content.get('asset'), dict) else scenes[content['assetId']]
            if not isinstance(inner, dict):
                raise InputError(f'layer "{layer.get("id")}" refers to a scene that is not in the document')
            declared_length = (inner.get('composition') or {}).get('duration')
            trim = content.get('trim')
            own_length = layer.get('duration') is not None or (isinstance(trim, dict) and trim.get('out') is not None)
            if content.get('muted') and (own_length or declared_length is not None):
                # Nothing in a muted child is heard, and its length is known: the layer's own duration
                # or out point wins, the child's declared duration is the fallback. No need to walk it.
                plays = []
                inner_end = number(declared_length, 'the nested composition duration') if declared_length is not None else math.inf
            else:
                if content.get('muted'):
                    # Mute every layer rather than drop them: the child still sets its own length, and
                    # its unmuted inline sources are not rejected, since none of them is heard.
                    inner = {**inner, 'layers': [
                        {**l, 'content': {**(l.get('content') or {}), 'muted': True}} if isinstance(l, dict) else l
                        for l in inner.get('layers') or []]}
                plays, inner_end = windows(inner)
            speed = number(content.get('speed', 1), 'speed')
            t_in = number(trim['in'], 'trim in') if trim else 0.0
            t_out = number(trim['out'], 'trim out') if trim else inner_end
            if layer.get('duration') is not None:
                length = number(layer['duration'], f'layer "{layer.get("id")}" duration')
                t_out = min(t_out, t_in + length * speed)
            else:
                length = (t_out - t_in) / speed
            if not content.get('muted'):
                for play in plays:
                    # Nothing past the nested composition's end is heard, whatever the trim says.
                    a, b = max(play['start'], t_in), min(play['end'], t_out, inner_end)
                    if b > a:
                        # A source the parent declares under another id is read by the parent's ids,
                        # every one sharing its uri, so whichever has the transcript is heard. Its own
                        # ids hold only where the parent does not give them to another source.
                        ids = by_uri.get(play.get('uri')) or [
                            i for i in [play['asset'], *play.get('aliases', [])]
                            if play.get('uri') is None or uri_of.get(i) in (None, play.get('uri'))]
                        ids = ids or [None]  # no id here, but the uri still lets an outer scene name it
                        out.append({'asset': ids[0], 'aliases': ids[1:], 'uri': play.get('uri'),
                                    'start': at + (a - t_in) / speed, 'end': at + (b - t_in) / speed,
                                    'in': play['in'] + (a - play['start']) * play['speed'], 'speed': play['speed'] * speed})
            end = max(end, at + length)
        elif layer.get('duration') is not None:
            end = max(end, at + number(layer['duration'], f'layer "{layer.get("id")}" duration'))
    end = number(composed, 'the composition duration') if composed is not None else end
    for play in spanning:
        play['end'] = min(play['end'], end)
        out.append(play)
    uris = {a.get('id'): a.get('uri') for a in declared}
    for play in out:
        play.setdefault('uri', uris.get(play['asset']))
    return out, end


def speech_on_scene(plays: List[Json], spans: Dict[str, List[Span]], merge_gap: float = MERGE_GAP) -> List[Span]:
    heard = []
    for play in plays:
        ids = [play['asset'], *play.get('aliases', [])]
        for a, b in next((spans[i] for i in ids if i in spans), []):
            a = play['start'] + (a - play['in']) / play['speed']
            b = play['start'] + (b - play['in']) / play['speed']
            a, b = max(a, play['start']), min(b, play['end'])
            if b > a:
                heard.append((a, b))
    merged: List[List[float]] = []
    for a, b in sorted(heard):
        if merged and a - merged[-1][1] < merge_gap:
            merged[-1][1] = max(merged[-1][1], b)
        else:
            merged.append([a, b])
    return [(round(a, 3), round(b, 3)) for a, b in merged]


def envelope(speech: List[Span], end: float, level: float, duck: float, fade_in: float,
             fade_out: float, attack: float = ATTACK, release: float = RELEASE,
             ranges: List[Json] = None) -> List[Json]:
    # Each cap is a trapezoid. Splitting at intersections keeps overlapping caps exact.
    # A pause between two stretches is kept split so the bed comes back in it: where it is shorter
    # than a release and an attack together, both ramps shrink in proportion to fit, with a short
    # hold at `level` between them, so the bed still reaches `level` there. Only a pause heard on both
    # sides inside the composition counts: a line outside it shortens no ramp.
    speech = sorted(speech)
    ramps = [[attack, release] for _ in speech]
    for i in range(1, len(speech)):
        gap = speech[i][0] - speech[i - 1][1]
        if attack + release > gap and speech[i - 1][1] > 0 and speech[i][0] < end:
            k = max(0.0, gap - min(HOLD, gap / 4)) / (attack + release)
            ramps[i - 1][1] = release * k
            ramps[i][0] = attack * k
    dips = [(a, b, duck, up, down) for (a, b), (up, down) in zip(speech, ramps)]
    dips += [(r['start'], r['end'], min(level, r['level']), attack, release) for r in (ranges or [])]

    def cap(t: float, a: float, b: float, v: float, up: float, down: float) -> float:
        if a <= t <= b:
            return v
        if up > 0 and a - up <= t < a:
            return level - (level - v) * (t - (a - up)) / up
        if down > 0 and b < t < b + down:
            return v + (level - v) * (t - b) / down
        return level

    def faded(t: float) -> float:
        rise = min(1.0, t / fade_in) if fade_in > 0 else 1.0
        fall = min(1.0, (end - t) / fade_out) if fade_out > 0 else 1.0
        return level * max(0.0, min(rise, fall))

    # A cap is `level` outside [a - up, b + down]: there it crosses no other curve (none rises above
    # `level`) and never sets the minimum, so each interval compares only the caps over it.
    curves = [(-math.inf, math.inf, lambda t: level), (-math.inf, math.inf, faded)]
    for a, b, v, up, down in dips:
        curves.append((a - up, b + down, lambda t, a=a, b=b, v=v, up=up, down=down: cap(t, a, b, v, up, down)))
    times = {0.0, end, min(fade_in, end), max(end - fade_out, 0.0)}
    if fade_in > 0 and fade_out > 0 and fade_in + fade_out > end:
        times.add(end * fade_in / (fade_in + fade_out))
    for a, b, _, up, down in dips:
        times.update({a - up, a, b, b + down})
    times = sorted(t for t in times if 0 <= t <= end)
    order = sorted(range(len(curves)), key=lambda i: curves[i][0])
    crossings = set()
    over: List[List[int]] = []  # the curves over each interval, in the curves' own order
    active: List[int] = []
    nxt = 0
    for lo, hi in zip(times, times[1:]):
        while nxt < len(order) and curves[order[nxt]][0] < hi:
            active.append(order[nxt])
            nxt += 1
        active = sorted(i for i in active if curves[i][1] > lo)
        over.append(active)
        fs = [curves[i][2] for i in active]
        for i, left in enumerate(fs):
            for right in fs[i + 1:]:
                d0, d1 = left(lo) - right(lo), left(hi) - right(hi)
                if d0 * d1 < 0:
                    crossings.add(lo + (hi - lo) * d0 / (d0 - d1))
    # A time takes the curves over the intervals on both sides of it; a crossing, its interval's.
    near: Dict[float, set] = {}
    for n, (lo, hi) in enumerate(zip(times, times[1:])):
        near.setdefault(lo, set()).update(over[n])
        near.setdefault(hi, set()).update(over[n])
    for t in crossings:
        n = min(max(bisect.bisect_right(times, t) - 1, 0), len(over) - 1)
        near.setdefault(t, set()).update(over[n])
    everything = set(range(len(curves)))
    keys = [{'time': t, 'value': min(curves[i][2](t) for i in sorted(near.get(t, everything) | {0, 1}))}
            for t in sorted(set(times) | crossings)]
    for k in keys[:-1]:
        k['easing'] = 'linear'
    return keys


def lay(data: Any, base: str = '.') -> Json:
    if not isinstance(data, dict):
        raise InputError('the input must be a JSON object')
    scene = read_json(data.get('scene'), base, 'scene')
    if not isinstance(scene, dict) or not isinstance(scene.get('layers'), list):
        raise InputError('scene must be the scene document, or the path of a file that holds it')
    scene = copy.deepcopy(scene)
    music = data.get('music')
    if not isinstance(music, dict) or not isinstance(music.get('url'), str) or not music['url'].startswith('https://'):
        raise InputError('music needs "url", the hosted bed, and "duration", its length in seconds')
    mixer_keys = {'level', 'duck', 'floorDb', 'release', 'attack', 'fadeIn', 'fadeOut', 'offset', 'ranges', 'gainDb', 'mergeGap'}
    misplaced = sorted(mixer_keys.intersection(music))
    if misplaced:
        raise InputError('put ' + ', '.join(misplaced) + ' at the root beside music, never inside music')
    length = number(music.get('duration'), 'music duration')
    level = number(data.get('level', LEVEL), 'level')
    duck = number(data.get('duck', DUCK), 'duck')
    if not 0 <= duck <= level <= 100:
        raise InputError('level and duck are volume percent, with 0 <= duck <= level <= 100')
    floor_db = number(data.get('floorDb', 6), 'floorDb')
    attack = number(data.get('attack', ATTACK), 'attack')
    release = number(data.get('release', RELEASE), 'release')
    offset = number(data.get('offset', 0), 'offset')
    gain_db = number(data.get('gainDb', 0), 'gainDb')
    merge_gap = number(data.get('mergeGap', MERGE_GAP), 'mergeGap')
    if merge_gap < 0:
        raise InputError('mergeGap must be 0 or more seconds')
    if min(floor_db, attack, release, offset) < 0:
        raise InputError('floorDb, attack, release and offset must be 0 or more')
    if attack == 0 or release == 0:
        raise InputError('attack and release must be greater than 0 seconds')
    # Volume above 100 is supported gain; keep the input percentages separate from dB.
    if not -60 <= gain_db <= 60:
        raise InputError('gainDb must be between -60 and 60 dB')
    gain = 10 ** (gain_db / 20)
    duck = max(duck, level * 10 ** (-floor_db / 20))
    fade_in = number(data.get('fadeIn', FADE_IN), 'fadeIn')
    fade_out = number(data.get('fadeOut', FADE_OUT), 'fadeOut')
    if min(fade_in, fade_out) < 0:
        raise InputError('fadeIn and fadeOut must be 0 or more seconds')
    raw = data.get('transcripts') or {}
    if not isinstance(raw, dict):
        raise InputError('transcripts must map an asset id to its transcript')
    spans = {aid: spoken(aid, read_json(t, base, f'transcripts "{aid}"')) for aid, t in raw.items()}

    plays, end = windows(scene)
    if end <= 0:
        raise InputError('the scene has no length to lay a bed under')
    if length + 1e-6 < offset + end:
        raise InputError(f'the bed is {length:g}s and the scene {end:g}s: generate one at least {math.ceil(offset + end)}s long (including offset)')
    ranges = data.get('ranges', [])
    if not isinstance(ranges, list):
        raise InputError('ranges must be a list of {start, end, level}')
    for r in ranges:
        if not isinstance(r, dict):
            raise InputError('each range must be {start, end, level}')
        lo, hi, v = (number(r.get(k), 'range ' + k) for k in ('start', 'end', 'level'))
        if not (0 <= lo < hi <= end and 0 <= v <= 100):
            raise InputError('range needs 0 <= start < end <= scene duration and level in 0-100')
    assets = scene.setdefault('assets', [])
    taken = set(assets) if isinstance(assets, dict) else {a.get('id') for a in assets if isinstance(a, dict)}
    if LAYER_ID in taken or any(isinstance(l, dict) and l.get('id') == LAYER_ID for l in scene['layers']):
        raise InputError(f'the scene already has a "{LAYER_ID}" asset or layer: start from the scene without it')

    speech = speech_on_scene(plays, spans, merge_gap)
    notes = []
    if spans and not speech:
        notes.append('no transcribed speech plays in the scene, so the bed never ducks')
    if not spans:
        notes.append('no transcripts given, so the bed never ducks: pass every spoken source\'s transcript')
    asset = {'type': 'audio', 'uri': music['url'], 'duration': length}
    if isinstance(assets, dict):
        assets[LAYER_ID] = asset
    else:
        assets.append({'id': LAYER_ID, **asset})
    keys = envelope(speech, end, level, duck, fade_in, fade_out, attack, release, ranges)
    for key in keys:
        key['value'] *= gain
    scene['layers'].append({
        'id': LAYER_ID, 'start': 0, 'duration': end,
        'content': {'kind': 'audio', 'assetId': LAYER_ID, 'trim': {'in': offset, 'out': offset + end}, 'volume': level * gain},
        'animations': {'volume': {'keyframes': keys}},
    })
    return {'scene': scene, 'speech': [list(s) for s in speech], 'notes': notes}


def main(argv: List[str]) -> int:
    if len(argv) > 1 or any(a.startswith('-') for a in argv):
        return fail(USAGE, 2)
    try:
        if argv:
            with open(argv[0], encoding='utf-8-sig') as f:
                text = f.read()
        else:
            text = sys.stdin.buffer.read().decode('utf-8-sig')
    except (OSError, UnicodeDecodeError) as err:
        return fail(f'cannot read the input: {err}')
    try:
        out = lay(json.loads(text), os.path.dirname(os.path.abspath(argv[0])) if argv else os.getcwd())
    except json.JSONDecodeError as err:
        return fail(f'the input is not JSON: {err}')
    except InputError as err:
        return fail(str(err))
    except (KeyError, IndexError, TypeError, AttributeError, ZeroDivisionError) as err:
        return fail(f'cannot lay a bed from this input: {type(err).__name__} {err}')
    sys.stdout.buffer.write((json.dumps(out, separators=(',', ':'), ensure_ascii=False) + '\n').encode('utf-8'))
    return 0


def fail(reason: str, code: int = 1) -> int:
    sys.stderr.write('music_bed.py: ' + ' '.join(reason.split()) + '\n')
    return code


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
