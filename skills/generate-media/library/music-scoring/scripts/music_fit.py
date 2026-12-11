#!/usr/bin/env python3
"""
Measure a music track against a cut: its beat grid, where its drop, final hit and musical end
fall, the head trim that puts the drop on the cut's hit point, and how each cut sits on the beat.

    python3 scripts/music_fit.py fit.json
    python3 scripts/music_fit.py fit.json --check
    python3 scripts/music_fit.py < fit.json

The input names what was measured and the cut it is fitted to; every part is optional except
that something must describe the track:

    {
      "analysis": "analysis.json",
      "curves": {"rms": "rms.json", "spectralCentroid": "centroid.json"},
      "pcm": {"file": "track.pcm", "rate": 8000},
      "cut": {"length": 18.0, "fps": 30, "hits": {"drop": 7.0}, "cuts": [0.0, 1.9, 3.8, 7.0]},
      "in": 0.0
    }

- `analysis`: the picsart_media_analyze_audio result (asked with `include` tempo, beats, onsets
  and energy), inline or as a file path. Its `beats` and `onsets` set the grid and the onset
  density; its `energy.frameRateHz` sets the curves' rate.
- `curves`: the energy curves the analysis returned as URLs, each saved to a file (a per-frame
  JSON array) or given inline. `rms` is loudness; `spectralCentroid` is brightness, the curve
  that shows a filtered intro opening into a drop on a mastered track whose loudness stays flat.
- `pcm`: where you can run ffmpeg, the track decoded to raw mono 16-bit samples
  (`ffmpeg -i track.mp3 -ac 1 -ar 8000 -f s16le track.pcm`). It stands in for the curves when
  they could not be fetched: loudness, a brightness proxy and onsets are worked out from it.
- `cut`: the cut on its own clock. `length` is L in seconds, `fps` the frame rate (default 30),
  `hits` the moments the music must land on (`drop` first, when there is one), `cuts` every edit
  point. Without a cut, only the track is measured.
- `in`: a head trim already chosen; without it the trim is worked out from the drop.

Paths are relative to the input file (or the working directory, for stdin). Nothing is fetched
and nothing is run: a missing part is a note, never a failure.

It prints one JSON object:

- `track`: `duration`, `bpm`, `beatPeriod`, `firstBeat`, and `source`, which inputs were read.
- `events`: `drop` (`at`, where the rise starts; `peak`, where it tops out; `kind`, `hit` or
  `gradual`; `rise`, 0-1) or null when there is no clear drop; `finalHit`, the last strong onset;
  `musicEnd`, where the sound has faded out.
- `curve`: one row per `--step` seconds (default 0.5): `t`, `level`, `bright`, `onsets`, each
  level 0-1 against the track's own range. Read it to see the sections.
- `fit` (with a cut): `in` and `out` (the window of the track to use), `start` (seconds into the
  timeline the music layer starts; 0 unless the drop comes too early in the track), and `hits`,
  each `{name, at, lands, frames}`, where the measured event lands on the timeline.
- `check` (with a cut): `pass`, and `misses`, each one line: a cut off the beat (with the beat
  time to move it to), a hit off its event, or music that runs out before L (with where the
  final hit lands, for the end card).
- `notes`: what could not be measured and why.

`--check` prints only `{pass, misses, notes}`.
"""
from __future__ import annotations

import argparse
import array
import json
import math
import os
import sys
from typing import Dict, List, Optional, Tuple

STEP = 0.5
HIT_FRAMES = 1
BEAT_FRAMES = 2
MIN_RISE = 0.15
HORIZON = 8.0


class InputError(ValueError):
    pass


# --- reading --------------------------------------------------------------------------------------

def _load(value, base: str):
    if isinstance(value, str):
        path = value if os.path.isabs(value) else os.path.join(base, value)
        if not os.path.exists(path):
            raise InputError('no such file: %s' % value)
        with open(path, encoding='utf-8') as f:
            return json.load(f)
    return value


def _unwrap(analysis) -> dict:
    """The tool result, whether given bare or inside `structuredContent` or `result`."""
    if not isinstance(analysis, dict):
        return {}
    for key in ('structuredContent', 'result', 'analysis'):
        inner = analysis.get(key)
        if isinstance(inner, dict) and any(k in inner for k in ('tempo', 'beats', 'energy', 'onsets', 'source')):
            return inner
    return analysis


def _numbers(value) -> List[float]:
    if not isinstance(value, list):
        return []
    out = []
    for v in value:
        if isinstance(v, bool):
            continue
        if isinstance(v, (int, float)) and math.isfinite(v):
            out.append(float(v))
        elif isinstance(v, dict):
            t = v.get('t', v.get('time'))
            if isinstance(t, (int, float)) and not isinstance(t, bool):
                out.append(float(t))
    return out


def read_pcm(path: str, rate: int) -> List[float]:
    """Raw little-endian signed 16-bit mono samples, scaled to -1..1."""
    data = array.array('h')
    with open(path, 'rb') as f:
        raw = f.read()
    raw = raw[:len(raw) - len(raw) % 2]
    data.frombytes(raw)
    if sys.byteorder == 'big':
        data.byteswap()
    return [s / 32768.0 for s in data]


def pcm_curves(samples: List[float], rate: int, hz: float = 50.0) -> Tuple[List[float], List[float], List[float]]:
    """Per-frame loudness, a brightness proxy and onset times from raw samples.

    Brightness is the energy of the sample-to-sample difference over the energy of the signal: a
    high-passed share that rises as a filter opens, as the spectral centroid does.
    """
    hop = max(1, int(rate / hz))
    rms, bright = [], []
    for i in range(0, len(samples) - hop + 1, hop):
        frame = samples[i:i + hop]
        energy = sum(s * s for s in frame) / hop
        diff = sum((frame[k] - frame[k - 1]) ** 2 for k in range(1, hop)) / max(1, hop - 1)
        rms.append(math.sqrt(energy))
        bright.append(math.sqrt(diff / energy) if energy > 1e-12 else 0.0)
    onsets = []
    flux = [0.0] + [max(0.0, rms[k] - rms[k - 1]) for k in range(1, len(rms))]
    width = int(hz)  # a one-second local mean
    for k in range(1, len(flux) - 1):
        a, b = max(0, k - width // 2), min(len(flux), k + width // 2 + 1)
        local = sum(flux[a:b]) / (b - a)
        if flux[k] > 0 and flux[k] >= flux[k - 1] and flux[k] > flux[k + 1] and flux[k] > 2.0 * local + 1e-4:
            if not onsets or k / hz - onsets[-1] >= 0.08:
                onsets.append(round(k / hz, 3))
    return rms, bright, onsets


# --- measuring ------------------------------------------------------------------------------------

def _percentile(values: List[float], q: float) -> float:
    if not values:
        return 0.0
    s = sorted(values)
    return s[min(len(s) - 1, max(0, int(round(q * (len(s) - 1)))))]


def _resample(curve: List[float], rate: float, step: float, n: int) -> List[Optional[float]]:
    """Mean of the curve over each step-long window."""
    out: List[Optional[float]] = []
    for i in range(n):
        a, b = int(i * step * rate), int((i + 1) * step * rate)
        chunk = curve[a:b]
        out.append(sum(chunk) / len(chunk) if chunk else None)
    return out


def _norm(values: List[Optional[float]]) -> List[Optional[float]]:
    present = [v for v in values if v is not None]
    if not present:
        return values
    lo, hi = _percentile(present, 0.02), _percentile(present, 0.98)
    span = hi - lo
    if span <= 1e-12:
        return [0.0 if v is not None else None for v in values]
    return [None if v is None else round(min(1.0, max(0.0, (v - lo) / span)), 3) for v in values]


def _mean(values: List[Optional[float]]) -> Optional[float]:
    present = [v for v in values if v is not None]
    return sum(present) / len(present) if present else None


def beat_grid(beats: List[float], bpm: Optional[float]) -> Tuple[Optional[float], Optional[float]]:
    if len(beats) >= 2:
        gaps = sorted(b - a for a, b in zip(beats, beats[1:]) if b > a)
        if gaps:
            return gaps[len(gaps) // 2], beats[0]
    if bpm and bpm > 0:
        return 60.0 / bpm, (beats[0] if beats else None)
    return None, None


def find_drop(score: List[Optional[float]], step: float) -> Optional[dict]:
    """The biggest rise in the section score, from where it starts to where it tops out.

    A rise is the highest 1.5 s level in the next HORIZON seconds over the 2 s level before, so a
    filter that opens over several seconds counts as one rise, as a hard drop does.
    """
    n = len(score)
    before_n, after_n = max(1, int(round(2.0 / step))), max(1, int(round(1.5 / step)))
    horizon = max(after_n, int(round(HORIZON / step)))
    after_means = [_mean(score[j:j + after_n]) if j + after_n <= n else None for j in range(n)]
    rises: List[Optional[float]] = [None] * n
    tops: List[int] = [0] * n
    for i in range(before_n, n - after_n + 1):
        before = _mean(score[i - before_n:i])
        ahead = [(after_means[j], j) for j in range(i, min(n, i + horizon)) if after_means[j] is not None]
        if before is None or not ahead:
            continue
        value, j = max(ahead)
        rises[i], tops[i] = value - before, j
    present = [(r, i) for i, r in enumerate(rises) if r is not None]
    if not present:
        return None
    best, best_i = max(present, key=lambda x: (x[0], -x[1]))
    if best < MIN_RISE:
        return None
    # Every start before the climb sees the same rise ahead; the last of them is where it begins.
    while best_i + 1 < n and rises[best_i + 1] is not None and rises[best_i + 1] >= 0.97 * best:
        best_i += 1
    base = _mean(score[best_i - before_n:best_i]) or 0.0
    start = best_i
    while start - 1 >= 0 and score[start - 1] is not None and score[start - 1] > base + 0.1 * best:
        start -= 1
    top_value = after_means[tops[best_i]] or 0.0
    peak = best_i
    for k in range(best_i, n):
        if score[k] is not None and score[k] >= base + 0.9 * (top_value - base):
            peak = k
            break
    if (peak - start) * step > 1.0:
        # A slow open has already begun inside that window: follow it down to where it was flat, at
        # most 2 s back.
        floor = start - before_n
        while start - 1 >= max(0, floor) and score[start - 1] is not None and score[start] is not None \
                and score[start - 1] < score[start] - 0.005:
            start -= 1
    kind = 'hit' if (peak - start) * step <= 1.0 else 'gradual'
    return {'at': round(start * step, 3), 'peak': round(peak * step, 3), 'kind': kind, 'rise': round(best, 3)}


def _snap(t: float, onsets: List[float], beats: List[float], within: float = 0.25) -> float:
    """A rise found on the half-second rows, moved onto the onset (or beat) nearest it."""
    for series in (onsets, beats):
        near = [o for o in series if abs(o - t) <= within]
        if near:
            return min(near, key=lambda o: abs(o - t))
    return t


def measure(data: dict, base: str, step: float = STEP) -> dict:
    notes: List[str] = []
    source: List[str] = []
    analysis = _unwrap(_load(data['analysis'], base)) if data.get('analysis') is not None else {}
    if analysis:
        source.append('analysis')
    tempo = analysis.get('tempo') if isinstance(analysis.get('tempo'), dict) else {}
    bpm = tempo.get('bpm') if isinstance(tempo.get('bpm'), (int, float)) else None
    beats = _numbers(analysis.get('beats'))
    onsets = _numbers(analysis.get('onsets'))
    energy = analysis.get('energy') if isinstance(analysis.get('energy'), dict) else {}
    rate = energy.get('frameRateHz') if isinstance(energy.get('frameRateHz'), (int, float)) else None
    src = analysis.get('source') if isinstance(analysis.get('source'), dict) else {}
    duration = src.get('durationSeconds') if isinstance(src.get('durationSeconds'), (int, float)) else None

    level: List[float] = []
    bright: List[float] = []
    curves = data.get('curves') or {}
    if not isinstance(curves, dict):
        raise InputError('`curves` is an object of curve name to file or array')
    for name, value in curves.items():
        try:
            curve = _numbers(_load(value, base))
        except (InputError, ValueError) as e:
            notes.append('curve %s not read (%s)' % (name, e))
            continue
        if name == 'rms':
            level = curve
        elif name == 'spectralCentroid':
            bright = curve
        elif name == 'loudnessLufsShortTerm' and not level:
            level = [10 ** (v / 20.0) for v in curve]
        if curve:
            source.append(name)
    if (level or bright) and not rate:
        rate = 50.0
        notes.append('no frameRateHz given: curves read at 50 per second')

    pcm = data.get('pcm')
    if pcm and not (level and bright):
        spec = pcm if isinstance(pcm, dict) else {'file': pcm}
        path = spec.get('file', '')
        path = path if os.path.isabs(path) else os.path.join(base, path)
        pcm_rate = int(spec.get('rate', 8000))
        if os.path.exists(path):
            samples = read_pcm(path, pcm_rate)
            p_level, p_bright, p_onsets = pcm_curves(samples, pcm_rate)
            if level and not bright:
                notes.append('brightness taken from the decoded track')
            if not level:
                level = p_level
            if not bright:
                bright = p_bright
            if not onsets:
                onsets = p_onsets
            rate = 50.0 if not curves else rate
            duration = duration or len(samples) / float(pcm_rate)
            source.append('pcm')
        else:
            notes.append('pcm file not found: %s' % spec.get('file'))

    if not (level or bright or onsets or beats):
        raise InputError('nothing to measure: give the analysis (with beats or onsets), its curves, or a decoded track')
    if not (level or bright):
        notes.append('no energy curves: the drop is read from onset density alone; judge the sections by ear')

    if duration is None:
        candidates = [len(level) / rate if level and rate else 0, len(bright) / rate if bright and rate else 0,
                      (onsets[-1] if onsets else 0), (beats[-1] if beats else 0)]
        duration = max(candidates)
    n = max(1, int(math.ceil(duration / step)))

    lv = _norm(_resample(level, rate, step, n)) if level else [None] * n
    br = _norm(_resample(bright, rate, step, n)) if bright else [None] * n
    density = [0] * n
    for o in onsets:
        i = int(o / step)
        if 0 <= i < n:
            density[i] += 1
    dn = _norm([float(d) for d in density]) if onsets else [None] * n

    # The section score: brightness and onset density lead, loudness follows (it stays flat on a
    # mastered track).
    score: List[Optional[float]] = []
    for i in range(n):
        parts = [(br[i], 0.45), (dn[i], 0.35), (lv[i], 0.2)]
        w = sum(weight for v, weight in parts if v is not None)
        score.append(None if w == 0 else sum(v * weight for v, weight in parts if v is not None) / w)

    drop = find_drop(score, step)
    if drop:
        drop['at'] = round(_snap(drop['at'], onsets, beats), 3)
    else:
        notes.append('no clear drop: the track holds one level; accent the hit point with a sound effect')

    period, first = beat_grid(beats, bpm)
    if period is None:
        notes.append('no beat grid: ask for tempo and beats in the analysis')

    final_hit, music_end = None, None
    if level:
        raw = _resample(level, rate, step, n)
        loud = [v for v in raw if v is not None]
        p90 = _percentile(loud, 0.9)
        strong = [o for o in onsets if raw[min(n - 1, int(o / step))] is not None and raw[min(n - 1, int(o / step))] >= 0.5 * p90]
        if strong:
            final_hit = round(strong[-1], 3)
        else:
            above = [i for i, v in enumerate(raw) if v is not None and v >= 0.5 * p90]
            final_hit = round(above[-1] * step, 3) if above else None
        sounding = [i for i, v in enumerate(raw) if v is not None and v >= 0.1 * p90]
        music_end = round(min(duration, (sounding[-1] + 1) * step), 3) if sounding else None
    elif onsets:
        final_hit = round(onsets[-1], 3)
        music_end = round(min(duration, onsets[-1] + 1.0), 3)
        notes.append('no loudness curve: the musical end is guessed as a second past the last onset')

    curve_rows = [{'t': round(i * step, 3), 'level': lv[i], 'bright': br[i], 'onsets': density[i]} for i in range(n)]
    return {
        'track': {'duration': round(duration, 3), 'bpm': bpm, 'beatPeriod': None if period is None else round(period, 4),
                  'firstBeat': None if first is None else round(first, 3), 'source': source},
        'events': {'drop': drop, 'finalHit': final_hit, 'musicEnd': music_end},
        'curve': curve_rows,
        'beats': beats,
        'notes': notes,
    }


# --- fitting --------------------------------------------------------------------------------------

def _grid(beats: List[float], period: Optional[float], first: Optional[float], end: float) -> List[float]:
    """Every beat and half-beat on the track's clock."""
    if beats and period:
        out = []
        for a, b in zip(beats, beats[1:]):
            out += [a, (a + b) / 2]
        out.append(beats[-1])
        t = beats[-1] + period / 2
        while t <= end + period:
            out.append(t)
            t += period / 2
        return out
    if period and first is not None:
        k = 0
        out = []
        while first + k * period / 2 <= end + period:
            out.append(first + k * period / 2)
            k += 1
        return out
    return []


def fit(report: dict, cut: dict, fixed_in: Optional[float]) -> Tuple[dict, dict]:
    length = cut.get('length')
    if not isinstance(length, (int, float)) or length <= 0:
        raise InputError('`cut.length` must be a positive number of seconds')
    fps = float(cut.get('fps') or 30)
    frame = 1.0 / fps
    hits = cut.get('hits') or {}
    if not isinstance(hits, dict):
        raise InputError('`cut.hits` is an object of name to seconds on the cut')
    cuts = _numbers(cut.get('cuts'))
    track, events = report['track'], report['events']
    drop = events.get('drop')
    misses: List[str] = []

    start = 0.0
    primary = 'drop' if 'drop' in hits else (next(iter(hits)) if hits else None)
    if fixed_in is not None:
        trim = float(fixed_in)
    elif primary and drop:
        trim = drop['at'] - float(hits[primary])
        if trim < 0:
            start, trim = -trim, 0.0
    else:
        trim = 0.0
    trim = round(trim, 3)
    start = round(start, 3)
    to_timeline = lambda t: t - trim + start  # noqa: E731
    out = round(trim + length - start, 3)

    hit_rows = []
    for name, at in hits.items():
        at = float(at)
        event = None
        if name == 'drop' or name == primary:
            event = drop['at'] if drop else None
        if name in ('end', 'endCard', 'end_card'):
            event = events.get('finalHit')
        if event is None:
            hit_rows.append({'name': name, 'at': at, 'lands': None, 'frames': None})
            if name == primary:
                misses.append('%s at %.2f s: no measured event to land on; accent it with a sound effect' % (name, at))
            elif at not in cuts:
                cuts.append(at)  # a hit with no event of its own still falls on the beat
            continue
        lands = round(to_timeline(event), 3)
        frames = round((lands - at) * fps, 1)
        hit_rows.append({'name': name, 'at': at, 'lands': lands, 'frames': frames})
        if abs(lands - at) > HIT_FRAMES * frame + 1e-6:
            misses.append('%s at %.2f s: the music\'s event lands at %.2f s (%+.1f frames)' % (name, at, lands, frames))
    if drop and drop.get('kind') == 'gradual':
        misses.append('the drop is a gradual open (%.2f-%.2f s on the track), not a hit: accent the hit point with a sound effect'
                      % (drop['at'], drop['peak']))

    grid = _grid(report.get('beats') or [], track.get('beatPeriod'), track.get('firstBeat'), track['duration'])
    off_beat = []
    if grid:
        for c in cuts:
            t = c + trim - start
            if t < 0:
                continue
            near = min(grid, key=lambda g: abs(g - t))
            delta = (near - t) * fps
            if abs(delta) > BEAT_FRAMES + 1e-6:
                off_beat.append({'cut': c, 'moveTo': round(to_timeline(near), 3), 'frames': round(delta, 1)})
        for o in off_beat:
            misses.append('cut at %.2f s is %+.1f frames off the beat: move it to %.2f s' % (o['cut'], o['frames'], o['moveTo']))
    elif cuts:
        misses.append('no beat grid: the cuts were not checked against the beat')

    end = events.get('musicEnd')
    covered = None
    if end is not None:
        covered = round(to_timeline(end), 3)
        if covered < length - frame:
            hit = events.get('finalHit')
            where = (' its final hit lands at %.2f s: move the end card onto it, or add a sound-effect tail' % to_timeline(hit)) if hit is not None else ' add a sound-effect tail'
            misses.append('the music ends at %.2f s on the timeline, %.2f s before the end at %.2f s;%s'
                          % (covered, length - covered, length, where))
    if start > 0:
        misses.append('the drop comes %.2f s into the track, earlier than the hit: the music starts %.2f s into the timeline, so the opening is silent unless the hit or the cut moves'
                      % (drop['at'] if drop else 0, start))

    fit_part = {'in': trim, 'out': out, 'start': start, 'hits': hit_rows, 'musicCovers': covered, 'offBeat': off_beat}
    check = {'pass': not misses, 'misses': misses}
    return fit_part, check


def run(data: dict, base: str, step: float = STEP) -> dict:
    if not isinstance(data, dict):
        raise InputError('the input is a JSON object')
    report = measure(data, base, step)
    cut = data.get('cut')
    if cut is not None:
        if not isinstance(cut, dict):
            raise InputError('`cut` is an object')
        fixed = data.get('in')
        fit_part, check = fit(report, cut, float(fixed) if isinstance(fixed, (int, float)) else None)
        report['fit'] = fit_part
        report['check'] = check
    report.pop('beats', None)
    return report


def main(argv: List[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.strip().split('\n\n')[0])
    p.add_argument('input', nargs='?', help='the fit JSON file; stdin when left out')
    p.add_argument('--check', action='store_true', help='print only the check: pass, misses and notes')
    p.add_argument('--step', type=float, default=STEP, help='seconds per curve row (default 0.5)')
    args = p.parse_args(argv)
    try:
        if args.input:
            with open(args.input, encoding='utf-8') as f:
                data = json.load(f)
            base = os.path.dirname(os.path.abspath(args.input))
        else:
            data = json.load(sys.stdin)
            base = os.getcwd()
        if args.step <= 0:
            raise InputError('--step must be positive')
        report = run(data, base, args.step)
    except (InputError, json.JSONDecodeError, OSError) as e:
        print(json.dumps({'error': str(e)}))
        return 2
    if args.check:
        check = report.get('check') or {'pass': None, 'misses': ['no cut given: nothing to check against']}
        print(json.dumps({'pass': check['pass'], 'misses': check['misses'], 'notes': report['notes']}))
    else:
        print(json.dumps(report))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
