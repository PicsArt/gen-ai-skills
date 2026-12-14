#!/usr/bin/env python3
"""
Dress a transcript in a named caption look: the words grouped the way the look reads them, and
each caption marked from how it was said - its tone, its stressed words and, for Director's Cut
and the looks that mark stressed words, its role in the cut.

    python3 scripts/caption_looks.py look.json
    python3 scripts/caption_looks.py < look.json

The input is one JSON object:

    {
      "look": "pop",
      "transcript": "transcript.json",
      "level": {"curve": "level.json", "frameRateHz": 50},
      "language": "en",
      "timeOffset": 0
    }

- `look` is a caption look id (`LOOKS`).
- `transcript` is a `picsart_media_transcribe` result (or its `transcript`), or the path of a
  file that holds it. Its word times are kept as measured and each segment's `text` is what
  shows; only the grouping changes. A segment missing a word time, or whose text no longer pairs
  with its words by index, stays one caption over its own span, unmarked; no caption crosses it.
- `level` is optional: `picsart_media_analyze_audio`'s `energy.curves.levelDb`, fetched to a file
  (or given inline as its array), with that result's `frameRateHz`. Without it nothing is judged
  from the voice: the marks come from the words alone. `breath` needs it.
- `language` defaults to the transcript's. `timeOffset` is passed through to each layer.
- `footage` is optional, for `depth` and `orbit`: the video layer as the scene holds it. With it,
  a muted copy of it showing only the person goes over the keyword (or the ring's back half), so
  that stands behind the person in Picsart's renders too, not only in the Apple apps.

It prints one JSON line, `{layers, notes}`: the layers to add over the footage, in drawing order
(a keyword layer for `depth` comes first, beneath the read-along line; with `footage`, the person
copy follows; for `orbit` the ring is split, its back half beneath the copy and its front half over
it), each `{id, content}`. Input it cannot read exits 1, with one line on stderr.

How the voice is read: each word's level is the mean power of the curve's frames over its span,
in dB from its speaker's median (the whole take's, for a speaker with too few words). A caption
is a shout when its words rise 6 dB over that median, a whisper when most fall 9 dB under it;
the words the voice set apart are its stressed words. Where the voice sets none apart, the
grammar picks: in English the last word that is not a function word, in any other language the
longest word. Short English words that carry no stress ("and", "the", "it") are never picked.

Python 3.9 or later, the standard library only, offline.
"""
from __future__ import annotations

import json
import math
import sys
import unicodedata

# The look ids, and how each groups its words: `punch` beats of 1-3 words, a one-line `line`, a
# `breath` phrase, else two-line `phrase` captions.
CHUNKING = {
    'pop': 'punch', 'comic': 'punch', 'label_maker': 'punch', 'ransom': 'punch',
    'depth': 'line', 'directors_cut': 'line', 'orbit': 'line', 'swiss_stack': 'line',
    'decode': 'line', 'molten': 'line', 'breath': 'breath',
}
LOOKS = sorted(set(CHUNKING) | {
    'tape_97', 'neon', 'red_pen', 'silent_film', 'ink', 'board', 'editorial', 'glass', 'dust',
    'sample_bold',
})
# Every mark of these sits on a caption's stressed words: each caption is cast and always has them.
CAST = {'tape_97', 'neon', 'red_pen', 'comic', 'silent_film', 'label_maker', 'ink', 'board',
        'editorial', 'swiss_stack', 'decode', 'ransom'}
# These colour each key word where it stands, so a second one may sit apart from the first.
APART = {'ink', 'board', 'editorial', 'swiss_stack', 'decode', 'ransom'}

# Orbit's ring is centred this far above the frame's centre (its preset's offset), in composition px.
ORBIT_CENTRE_Y = -260
# Everything but the person goes. Where no such mask runs (the Apple apps) an inverted mask removes
# the whole copy, and the look's own person mask puts the words behind the person instead.
PERSON_ONLY = {'provider': 'scene', 'segments': ['person'], 'invert': True}

SHOUT, WHISPER, SOFT = 'tone:shout', 'tone:whisper', 'tone:soft'
TAG_LABELS = {
    SHOUT: 'shouted', WHISPER: 'whispered', SOFT: 'said softly or drawn out',
    'tone:emphatic': 'a punch beat', 'tone:lilting': 'a lifted stressed word',
    'tone:mechanical': 'a word said by rote', 'role:finale': 'the last line',
}

LOUDNESS_STEP = 0.05
BREATH_PAUSE = 0.6
MIN_CUE = 0.1
FLOOR_POWER = 1e-10
SHOUT_RISE, WHISPER_DROP, SOFT_DROP, LOUD_RISE, LOUD_CAP = 6.0, 9.0, 3.0, 3.0, 1.5
STRETCH_RATIO, STRETCH_MINIMUM, HERO_TIE, MINIMUM_MEASURED = 1.8, 0.45, 1.0, 4
VOICE_MINIMUM, SECOND_MINIMUM = 0.35, 0.5
PUNCH_MAX_WORDS, PUNCH_SPACING, RIPPLE_SPACING, OPENING_MAX = 3, 6.0, 4.0, 2

IGNORED = {
    'a', 'an', 'the', 'and', 'but', 'or', 'so', 'nor', 'yet', 'if', 'as', 'than',
    'i', 'you', 'he', 'she', 'it', 'we', 'they', 'me', 'him', 'her', 'us', 'them',
    'my', 'your', 'its', 'our', 'their', 'this', 'that',
    'of', 'to', 'in', 'on', 'at', 'for', 'by', 'with', 'from', 'up',
    'is', 'am', 'are', 'was', 'were', 'be', 'been', 'has', 'have', 'had', 'do', 'does', 'did',
    'will', 'would', 'can', 'could', 'should', 'may', 'might', 'must', 'not', 'no', 'just',
}
DETERMINERS = {
    'a', 'an', 'the', 'this', 'that', 'these', 'those', 'what', 'which', 'any', 'every', 'each',
    'my', 'your', 'our', 'their', 'his', 'her', 'its', 'all', 'some', 'same', 'other',
}
FUNCTION = IGNORED | DETERMINERS | {
    'about', 'into', 'onto', 'over', 'under', 'after', 'before', 'through', 'between', 'out',
    'off', 'down', 'around', 'without', 'within', 'who', 'whom', 'whose', 'when', 'where', 'why',
    'how', 'there', 'here', 'shall', 'being', 'having', 'myself', 'yourself', 'itself', 'mine',
    'yours', 'his', 'hers', 'ours', 'theirs', 'because', 'while', 'though', 'although', 'until',
}
DELIVERY = {
    'whisper': {'whisper', 'whispers', 'whispered', 'quietly', 'softly'},
    'shout': {'shout', 'shouts', 'shouted', 'scream', 'screams', 'screamed', 'yell', 'yells', 'yelled'},
    'slow': {'slow', 'slowly'},
    'punch': {'punch', 'punches', 'hit', 'hits', 'land', 'lands'},
    'mechanical': {'transcribe', 'transcribes', 'transcribed', 'type', 'typed', 'types',
                   'robotic', 'mechanical'},
}
MECHANICAL_NOUNS = {'type', 'types'}
HERO_MODIFIERS = {'never', 'always', 'so', 'too', 'very', 'really', 'not'}
PAYOFF_MODIFIERS = {'never', 'always', 'not'}
ROLE_TAG = {'plain': None, 'ripple': 'tone:lilting', 'whisper': WHISPER, 'shout': SHOUT,
            'slow': SOFT, 'punch': 'tone:emphatic', 'mechanical': 'tone:mechanical',
            'finale': 'role:finale'}


class InputError(Exception):
    pass


# ---------------------------------------------------------------------------------------- words

def bare(token):
    """A word lowercased, without the punctuation and symbols around it."""
    word = token.lower()
    edge = lambda c: unicodedata.category(c)[0] in 'PS'  # noqa: E731
    start, end = 0, len(word)
    while start < end and edge(word[start]):
        start += 1
    while end > start and edge(word[end - 1]):
        end -= 1
    return word[start:end]


def tokens(text):
    return text.split()


def is_english(language, text):
    if language:
        return language.replace('_', '-').split('-')[0].lower() == 'en'
    words = [bare(t) for t in tokens(text)]
    return bool(words) and sum(w in IGNORED for w in words) * 5 >= len(words)


def ignored_word(token):
    word = bare(token.replace('’', "'"))
    if word in IGNORED:
        return True
    if word.endswith("n't"):
        base = word[:-3]
        return {'ca': 'can', 'wo': 'will', 'sha': 'shall'}.get(base, base) in IGNORED
    if "'" in word:
        head, _, tail = word.partition("'")
        return tail in ('s', 're', 've', 'll', 'd', 'm') and head in IGNORED
    return False


def ignored_indices(text, language):
    words = tokens(text)
    if not words or not is_english(language, text):
        return set()
    return {i for i, w in enumerate(words) if ignored_word(w)}


def is_function_word(index, text, language):
    words = tokens(text)
    return is_english(language, text) and 0 <= index < len(words) and bare(words[index]) in FUNCTION


def grammar_word(text, language):
    """The word the words alone set apart: in English the last that is not a function word (where a
    line's stress falls), else the longest, the later on a tie. Never an ignored word."""
    words = tokens(text)
    ignored = ignored_indices(text, language)
    eligible = [i for i in range(len(words)) if i not in ignored]
    if not eligible:
        return None
    if is_english(language, text):
        content = [i for i in eligible if not is_function_word(i, text, language)]
        return (content or eligible)[-1]
    longest = max(len(bare(words[i])) for i in eligible)
    return [i for i in eligible if len(bare(words[i])) == longest][-1]


# ------------------------------------------------------------------------------------- grouping

def ends_with(word, marks):
    stripped = word.rstrip('"\'”’»)]')
    return bool(stripped) and stripped[-1] in marks


def wrap(words, line_length, max_lines):
    lines, line = [], ''
    for word in words:
        if not line:
            line = word
        elif len(line) + 1 + len(word) <= line_length or len(lines) == max_lines - 1:
            line += ' ' + word
        else:
            lines.append(line)
            line = word
    if line:
        lines.append(line)
    return '\n'.join(lines)


GROUPING = {
    'phrase': dict(line_length=22, max_lines=2, min_duration=1.0, max_duration=5.0, pause=0.6,
                   max_words=10 ** 6, clauses=False, lead_in=0.0),
    'punch': dict(line_length=16, max_lines=1, min_duration=0.4, max_duration=2.0, pause=0.3,
                  max_words=3, clauses=True, lead_in=0.0),
    'line': dict(line_length=32, max_lines=1, min_duration=0.6, max_duration=3.5, pause=0.45,
                 max_words=6, clauses=True, lead_in=0.12),
}


def cues(words, p, floor=0.0):
    """Words grouped into captions: a break on overflow, a full caption, a pause, a caption grown
    too long, a sentence end once a line is full, a clause end (`clauses`) or a new speaker."""
    groups, current, length = [], [], 0
    for word in words:
        if current:
            last = current[-1]
            if (length + 1 + len(word['text']) > p['line_length'] * p['max_lines']
                    or len(current) >= p['max_words']
                    or word['start'] - last['end'] > p['pause']
                    or word['end'] - current[0]['start'] > p['max_duration']
                    or (last['text'][-1] in '.?!' and length >= p['line_length'])
                    or (p['clauses'] and last['text'][-1] in '.?!,;:…')
                    or word['speaker'] != last['speaker']):
                groups.append(current)
                current, length = [], 0
        length = len(word['text']) if not current else length + 1 + len(word['text'])
        current.append(word)
    if current:
        groups.append(current)

    captions = []
    for i, group in enumerate(groups):
        bound = groups[i - 1][-1]['end'] if i else floor
        start = min(group[0]['start'], max(group[0]['start'] - p['lead_in'], bound))
        end = max(group[-1]['end'], start + p['min_duration'])
        if i + 1 < len(groups):
            end = min(end, groups[i + 1][0]['start'])
        captions.append({'text': wrap([w['text'] for w in group], p['line_length'], p['max_lines']),
                         'start': start, 'end': max(end, start + MIN_CUE), 'words': group})
    return captions


def settle(captions):
    """Every caption, timed and untimed, in start order with no overlap: an earlier one ends where
    the next starts. One that would be left under MIN_CUE keeps MIN_CUE and pushes the next one
    back, unless it is a handoff (its voice done, its start as measured). Run once, over all."""
    shifted = set()
    for n, (prev, cur) in enumerate(zip(captions, captions[1:])):
        if cur['start'] < prev['end']:
            spoken = prev['words'][-1]['end'] if prev.get('words') else prev['end']
            gap = cur['start'] - prev['start']
            handoff = spoken <= cur['start'] + 1e-9 and gap >= 0.001 and n not in shifted
            prev['end'] = cur['start'] if gap >= MIN_CUE - 1e-9 or handoff else prev['start'] + MIN_CUE
            if cur['start'] < prev['end']:
                cur['start'] = prev['end']
                cur['end'] = max(cur['end'], cur['start'] + MIN_CUE)
                shifted.add(n + 1)
    return captions


def breath_groups(words):
    groups, rest = [], list(words)
    while rest:
        if len(rest) <= 4:
            groups.append(rest)
            break
        comma = [n for n in range(min(6, len(rest) - 2), 1, -1) if ends_with(rest[n - 1]['text'], ',;')]
        if comma:
            groups.append(rest[:comma[0]])
            rest = rest[comma[0]:]
            continue
        if len(rest) <= 6:
            groups.append(rest)
            break
        pieces = (len(rest) + 5) // 6
        size = (len(rest) + pieces - 1) // pieces
        groups.append(rest[:size])
        rest = rest[size:]
    return groups


def breath_phrases(words, floor=0.0):
    """Breath's phrases: at most six words, ending where a sentence, a speaker or a breath (a
    pause of 0.6 s) does; a longer stretch breaks after a comma, else into even pieces. Each
    opens 0.14 s ahead of its voice."""
    sentences, sentence = [], []
    for word in words:
        if sentence and (word['speaker'] != sentence[-1]['speaker']
                         or word['start'] - sentence[-1]['end'] > BREATH_PAUSE - 1e-6):
            sentences.append(sentence)
            sentence = []
        sentence.append(word)
        if ends_with(word['text'], '.!?…'):
            sentences.append(sentence)
            sentence = []
    if sentence:
        sentences.append(sentence)
    captions = []
    for group in (g for s in sentences for g in breath_groups(s)):
        start = min(group[0]['start'], max(group[0]['start'] - 0.14, floor))
        end = max(group[-1]['end'], start + MIN_CUE)
        captions.append({'text': ' '.join(w['text'] for w in group), 'start': start, 'end': end,
                         'words': group})
        floor = end
    return captions


# ---------------------------------------------------------------------------------------- voice

def median(values):
    ordered = sorted(values)
    mid = len(ordered) // 2
    return ordered[mid] if len(ordered) % 2 else (ordered[mid - 1] + ordered[mid]) / 2


def level_reader(curve, rate):
    """The voice's mean level over [start, end) seconds, in dBFS: the mean power of the frames the
    span touches. None outside the curve."""
    power = [10 ** (db / 10) for db in curve]

    def level(start, end):
        first = max(0, int(math.floor(start * rate + 1e-9)))
        last = min(len(power), int(math.ceil(end * rate - 1e-9)))
        if last <= first:
            return None
        return 10 * math.log10(max(sum(power[first:last]) / (last - first), FLOOR_POWER))
    return level


def pace(word):
    letters = len(bare(word['text']))
    span = word['end'] - word['start']
    return span / letters if letters and span > 0 else None


def loudness_curve(word, baseline, level):
    if word['end'] <= word['start']:
        return None
    count = int((word['end'] - word['start']) / LOUDNESS_STEP + 1e-3) + 1
    samples = []
    for n in range(count):
        t = word['start'] + n * LOUDNESS_STEP
        lo, hi = max(word['start'], t - LOUDNESS_STEP / 2), min(word['end'], t + LOUDNESS_STEP / 2)
        samples.append(level(lo, hi) if hi > lo else None)
    held = next((s for s in samples if s is not None), None)
    if held is None:
        return None
    out = []
    for s in samples:
        held = held if s is None else s
        value = round((held - baseline) * 10) / 10
        out.append(0 if value == 0 else value)
    return out


def run_of(ranked):
    vouched = [w for w in ranked if w[1] >= VOICE_MINIMUM]
    if not vouched:
        return []
    top = vouched[0][0]
    neighbour = next((w[0] for w in vouched[1:] if abs(w[0] - top) == 1), None)
    return [top] if neighbour is None else sorted([top, neighbour])


def key_word(caption, language):
    """The one word to set big: its first stressed word, else the voice's strongest, else the
    grammar's. Never an ignored word."""
    count = len(tokens(caption['text']))
    ignored = ignored_indices(caption['text'], language)
    for i in caption['emphasize']:
        if 0 <= i < count and i not in ignored:
            return i
    for i, confidence in caption['stress']:
        if confidence >= VOICE_MINIMUM and 0 <= i < count and i not in ignored:
            return i
    return grammar_word(caption['text'], language)


def extreme_word(levels, text, language, louder, qualifies):
    ignored = ignored_indices(text, language)
    measured = [i for i, v in enumerate(levels) if v is not None and qualifies(v) and i not in ignored]
    meaningful = [i for i in measured if not is_function_word(i, text, language)]
    candidates = meaningful or measured
    if not candidates:
        return None
    values = [levels[i] for i in candidates]
    extreme = max(values) if louder else min(values)
    return [i for i in candidates if abs(levels[i] - extreme) <= HERO_TIE][-1]


def tag_tones(captions, level, language):
    """Each caption's tone, stressed words and the voice's ranking of its words, and every word's
    loudness, judged against its speaker's median. False when too little speech was measured."""
    levels = [[level(w['start'], w['end']) if w['end'] > w['start'] else None for w in c['words']]
              for c in captions]
    measured = [v for row in levels for v in row if v is not None]
    if not measured:
        return False
    if len(measured) < MINIMUM_MEASURED:
        overall = median(measured)
        for c in captions:
            for w in c['words']:
                curve = loudness_curve(w, overall, level)
                if curve is not None:
                    w['loudness'] = curve
        return False
    by_speaker = {}
    for c, row in zip(captions, levels):
        for w, v in zip(c['words'], row):
            if v is not None:
                by_speaker.setdefault(w['speaker'], []).append(v)
    overall = median(measured)
    baselines = {s: median(v) if len(v) >= MINIMUM_MEASURED else overall for s, v in by_speaker.items()}
    paces = [p for c in captions for p in map(pace, c['words']) if p is not None]
    usual = median(paces) if paces else None

    def drawn_out(word):
        p = pace(word)
        return (usual is not None and p is not None and word['end'] - word['start'] >= STRETCH_MINIMUM
                and p >= usual * STRETCH_RATIO)

    for c, row in zip(captions, levels):
        if not c['words']:
            continue
        base = baselines.get(c['words'][0]['speaker'], overall)
        for w in c['words']:
            curve = loudness_curve(w, baselines.get(w['speaker'], overall), level)
            if curve is not None:
                w['loudness'] = curve
        if all(v is None for v in row):
            continue
        heard = [v for v in row if v is not None]
        shouted = sum(v >= base + SHOUT_RISE for v in heard)
        whispered = sum(v <= base - WHISPER_DROP for v in heard)
        tags = []
        if shouted and (shouted * 2 >= len(heard) or len(heard) <= 3):
            tags.append(SHOUT)
        elif whispered * 5 >= len(heard) * 3:
            tags.append(WHISPER)
        line_median = median(heard)
        scored = []
        for i, w in enumerate(c['words']):
            score = 0.0
            if row[i] is not None:
                rise = row[i] - base
                if rise >= SHOUT_RISE:
                    score += 2
                if rise >= LOUD_RISE and (row[i] > line_median or len(heard) == 1):
                    score += min((rise - LOUD_RISE) / 4, LOUD_CAP)
            if drawn_out(w):
                score += 1
            if score > 0:
                scored.append((i, score / (score + 1)))
        ranked = sorted(scored, key=lambda s: (-s[1], -s[0]))
        aligned = len(tokens(c['text'])) == len(c['words'])
        ignored = ignored_indices(c['text'], language)
        c['stress'] = [s for s in ranked if s[0] not in ignored] if aligned else []
        c['emphasize'] = run_of(c['stress'])
        if aligned and tags:
            shout = tags[0] == SHOUT
            hero = extreme_word(row, c['text'], language, shout,
                                (lambda v: v >= base + SHOUT_RISE) if shout else (lambda v: True))
            if hero is not None:
                c['emphasize'] = [hero]
        if not tags and aligned:
            keyword = key_word(c, language)
            if keyword is not None and row[keyword] is not None:
                quiet = row[keyword] <= base - WHISPER_DROP
                if quiet or (drawn_out(c['words'][keyword]) and row[keyword] <= base - SOFT_DROP):
                    tags.append(SOFT)
        c['tags'] = tags
        c['tone'] = [t for t in tags if t in (SHOUT, WHISPER)]
    return True


# ------------------------------------------------------------------------------------- the cast

def meaning(text, language=None):
    """The delivery the caption's words name, and the index of the word that names it; none for a
    transcript that states another language than English."""
    if language and not str(language).lower().startswith('en'):
        return None
    words = [bare(t) for t in tokens(text)]
    for i in range(len(words) - 1, -1, -1):
        for role, names in DELIVERY.items():
            if words[i] not in names:
                continue
            last = i == len(words) - 1
            if role == 'punch' and not last:
                continue
            if role == 'mechanical' and (last or (words[i] in MECHANICAL_NOUNS and i and words[i - 1] in DETERMINERS)):
                continue
            return role, i
    return None


def ends_sentence(text):
    stripped = text.strip()
    return bool(stripped) and stripped[-1] in '.?!…'


def is_payoff(text, language):
    words = tokens(text)
    if len(words) < 2:
        return False
    return (bare(words[-2]) in PAYOFF_MODIFIERS and not is_function_word(len(words) - 1, text, language)
            and bare(words[-1]) not in HERO_MODIFIERS)


def voice_role(caption, meant=None):
    tags = caption['tags']
    voice = 'shout' if SHOUT in tags else 'whisper' if WHISPER in tags else 'slow' if SOFT in tags else None
    return 'whisper' if voice == 'slow' and meant and meant[0] == 'whisper' else voice


def hero(caption, role, meant, language):
    text, count = caption['text'], len(tokens(caption['text']))
    stressed = sorted(i for i in caption['emphasize'] if 0 <= i < count)
    if meant and (meant[0] == role or (meant[0] == 'punch' and role == 'ripple')):
        return [meant[1]]
    if role == 'plain':
        return []
    if role == 'ripple':
        words = tokens(text)
        if count >= 2 and (count - 1 in stressed or count - 2 in stressed):
            both = count - 1 in stressed and count - 2 in stressed
            phrase = bare(words[-2]) in HERO_MODIFIERS and not is_function_word(count - 1, text, language)
            if both or phrase:
                return [count - 2, count - 1]
        if not stressed and is_payoff(text, language):
            return [count - 2, count - 1]
        return stressed[-1:]
    if role != 'slow' and stressed:
        return [stressed[-1]]
    keyword = key_word(caption, language)
    return [] if keyword is None else [keyword]


def direct(captions, language, ends_untimed=False):
    """Each caption's role in the cut: the voice's shouts, whispers and soft words first; the
    opening plain; the last caption the finale; a word that names its delivery performed so; short
    stressed beats punch and longer stressed lines lift (ripple), each kept apart in time; every
    performed beat followed by a plain caption. Sets `role`."""
    n = len(captions)
    if not n:
        return
    opening = set()
    for i in range(min(OPENING_MAX, n)):
        if i and ends_sentence(captions[i - 1]['text']):
            break
        opening.add(i)
    build = set()
    for i in range(1, n):
        a, b = tokens(captions[i - 1]['text']), tokens(captions[i]['text'])
        if a and b and len(a) == len(b) and bare(a[0]) and bare(a[0]) == bare(b[0]):
            build |= {i - 1, i}
    meant = [meaning(c['text'], language) for c in captions]
    voices = []
    for i, c in enumerate(captions):
        if i in opening:
            v = voice_role(c)
            voices.append(v if v in ('shout', 'whisper') else None)
        else:
            voices.append(voice_role(c, meant[i]))
    finale = n - 1 if voices[-1] is None and not ends_untimed else None
    asked = []
    for i in range(n):
        if voices[i]:
            asked.append(voices[i])
        elif i in opening or i == finale or not meant[i] or meant[i][0] in ('punch', 'mechanical'):
            asked.append(None)
        else:
            asked.append(meant[i][0])

    def asks_to_punch(i):
        return 0 <= i < n and i not in opening and bool(meant[i]) and meant[i][0] == 'punch'

    roles = [None] * n
    last = {'punch': -math.inf, 'ripple': -math.inf, 'mechanical': -math.inf}

    def clear(i, role, spacing):
        return captions[i]['start'] - last[role] >= spacing - 1e-9

    def shouted(i):
        return 0 <= i < n and (roles[i] == 'shout' or asked[i] == 'shout')

    for i, c in enumerate(captions):
        breathes = i > 0 and roles[i - 1] in ('punch', 'ripple', 'mechanical', 'finale')
        rests_before_beat = breathes or asks_to_punch(i + 1) or i in opening or i in build
        rests = rests_before_beat or (finale is not None and i + 1 == finale)
        punch_word = asks_to_punch(i)
        stressed = any(0 <= x < len(tokens(c['text'])) for x in c['emphasize'])
        payoff_only = (not punch_word and not stressed and i > 0
                       and not ends_sentence(captions[i - 1]['text']) and ends_sentence(c['text'])
                       and is_payoff(c['text'], language))
        if asked[i]:
            roles[i] = asked[i]
        elif i == finale:
            roles[i] = 'finale'
        elif meant[i] and meant[i][0] == 'mechanical' and not rests_before_beat and clear(i, 'mechanical', RIPPLE_SPACING):
            roles[i] = 'mechanical'
        elif rests or not (punch_word or stressed or payoff_only):
            roles[i] = 'plain'
        elif (not payoff_only and len(tokens(c['text'])) <= PUNCH_MAX_WORDS and not shouted(i - 1)
              and not shouted(i + 1) and clear(i, 'punch', PUNCH_SPACING)):
            roles[i] = 'punch'
        elif clear(i, 'ripple', RIPPLE_SPACING):
            roles[i] = 'ripple'
        else:
            roles[i] = 'plain'
        if roles[i] in last:
            last[roles[i]] = c['start']
    for i, c in enumerate(captions):
        c['hero'] = hero(c, roles[i], meant[i], language)
        tag = ROLE_TAG[roles[i]]
        c['tags'] = [tag] if tag else []


def marks(caption, language, apart):
    """The stressed words a look that marks them sets: a measured shout's or whisper's own word,
    else the voice's run, else the grammar's word; with `apart`, a second word the voice is sure
    of, away from that run."""
    ignored = ignored_indices(caption['text'], language)
    count = len(tokens(caption['text']))
    if caption.get('tone'):
        held = [i for i in caption['emphasize'] if 0 <= i < count and i not in ignored]
        if held:
            return held
    voice = [s for s in caption['stress'] if 0 <= s[0] < count and s[0] not in ignored]
    run = run_of(voice)
    if not run:
        word = grammar_word(caption['text'], language)
        return [] if word is None else [word]
    if apart:
        second = next((s[0] for s in voice if s[1] >= SECOND_MINIMUM
                       and (s[0] < run[0] - 1 or s[0] > run[-1] + 1)), None)
        if second is not None:
            return sorted(run + [second])
    return run


# -------------------------------------------------------------------------------------- reading

def load(value, what):
    if isinstance(value, str):
        try:
            with open(value, encoding='utf-8') as f:
                return json.load(f)
        except (OSError, ValueError) as err:
            raise InputError(f'{what}: cannot read {value}: {err}')
    return value


def read_transcript(value):
    data = load(value, 'transcript')
    transcript = data.get('transcript', data) if isinstance(data, dict) else None
    if not isinstance(transcript, dict) or not isinstance(transcript.get('segments'), list):
        raise InputError('transcript: expected a picsart_media_transcribe result with transcript.segments')
    language = data.get('language') or transcript.get('language')
    words, untimed = [], []
    for seg in transcript['segments']:
        speaker = next((t for t in seg.get('tags') or [] if str(t).startswith('speaker:')), None)
        text_tokens = tokens(seg.get('text') or '')
        seg_words = seg.get('words') or []
        timed = [w for w in seg_words if isinstance(w.get('start'), (int, float))
                 and isinstance(w.get('end'), (int, float))]
        if not timed or len(timed) < len(seg_words) or (text_tokens and len(text_tokens) != len(timed)):
            text = ' '.join(text_tokens) or ' '.join(str(w.get('text') or '').strip() for w in seg_words).strip()
            if text:
                untimed.append({'text': text, 'start': seg['start'], 'end': seg['end'], 'speaker': speaker})
            continue
        for i, w in enumerate(timed):
            text = (text_tokens[i] if text_tokens else w.get('text') or '').strip()
            if text:
                words.append({'text': text, 'start': w['start'], 'end': w['end'], 'speaker': speaker})
    words.sort(key=lambda w: w['start'])
    return words, untimed, language


def read_level(value):
    if value is None:
        return None
    if not isinstance(value, dict) or 'curve' not in value:
        raise InputError('level: expected {"curve": <file or array>, "frameRateHz": <number>}')
    curve = load(value['curve'], 'level.curve')
    rate = value.get('frameRateHz')
    if not isinstance(curve, list) or not all(isinstance(v, (int, float)) for v in curve):
        raise InputError('level.curve: expected an array of dB values')
    if not isinstance(rate, (int, float)) or rate <= 0:
        raise InputError('level.frameRateHz: expected the analysis result\'s frameRateHz')
    return level_reader(curve, float(rate))


# -------------------------------------------------------------------------------------- writing

def segment(caption, emphasize, tags):
    out = {'start': round(caption['start'], 3), 'end': round(caption['end'], 3), 'text': caption['text']}
    if caption.get('words'):
        out['words'] = [dict({'text': w['text'], 'start': w['start'], 'end': w['end']},
                             **({'loudness': w['loudness']} if 'loudness' in w else {}))
                        for w in caption['words']]
    if tags:
        out['tags'] = tags
    if emphasize:
        out['emphasize'] = emphasize
    return out


def layer(layer_id, look, segments, language, offset, loud):
    used = {t for s in segments for t in s.get('tags', [])}
    tags = {t: TAG_LABELS[t] for t in sorted(used)}
    transcript = {'segments': segments}
    if tags:
        transcript['tags'] = tags
    if loud:
        transcript['loudnessStep'] = LOUDNESS_STEP
    if language:
        transcript['language'] = language
    content = {'kind': 'captions', 'stylePreset': look, 'transcript': transcript}
    if offset:
        content['timeOffset'] = offset
    return {'id': layer_id, 'content': content}


def mute(content):
    """Silence a copied layer's content: a track has no `muted`, so each of its clips is muted."""
    if content.get('kind') == 'track':
        for clip in content.get('clips') or []:
            if isinstance(clip, dict) and isinstance(clip.get('content'), dict):
                mute(clip['content'])
    elif content.get('kind') in ('media', 'audio', 'composition', 'scene_ref'):
        content['muted'] = True


def shared_layers(layer):
    """Track clips and masks share their host's ID scope. Composition children have their own."""
    yield layer
    mask = layer.get('mask')
    if isinstance(mask, dict) and isinstance(mask.get('clip'), dict):
        yield from shared_layers(mask['clip'])
    content = layer.get('content')
    if isinstance(content, dict) and content.get('kind') == 'track':
        for clip in content.get('clips') or []:
            if isinstance(clip, dict):
                yield from shared_layers(clip)


def person_copy(footage):
    """The footage again, muted, showing only the person: a layer beneath it stands behind them."""
    if not isinstance(footage, dict) or not isinstance(footage.get('content'), dict):
        raise InputError('footage: expected the video layer, an object with `content`')
    copy = json.loads(json.dumps(footage))
    taken = {part['id'] for part in shared_layers(footage) if isinstance(part.get('id'), str)}
    for part in shared_layers(copy):
        if part is not copy and not isinstance(part.get('id'), str):
            continue
        base = 'captions-person' if part is copy else f"captions-person-{part['id']}"
        name, suffix = base, 2
        while name in taken:
            name = f'{base}-{suffix}'
            suffix += 1
        part['id'] = name
        taken.add(name)
    mute(copy['content'])
    copy['effects'] = list(copy.get('effects') or []) + [{'id': 'remove_segment', 'mask': dict(PERSON_ONLY)}]
    return copy


def ring_half(captions, front):
    """The ring shown only below its centre (its front half, over the person) or above it (its back half,
    beneath them), so no part of it is drawn twice."""
    edge = {'type': 'rect', 'position': [0, ORBIT_CENTRE_Y + (2000 if front else -2000)], 'size': [20000, 4000]}
    return {'id': 'captions-front' if front else captions['id'],
            'content': {'kind': 'composition', 'layers': [{'id': 'ring', 'content': json.loads(json.dumps(captions['content']))}]},
            'mask': {'clip': {'content': {'kind': 'shape', 'items': [edge, {'type': 'fill', 'color': '#FFFFFF'}]}}}}


def dress(spec):
    if not isinstance(spec, dict):
        raise InputError('input: expected one JSON object')
    look = spec.get('look')
    if look not in LOOKS:
        raise InputError(f'look: {look!r} is not a caption look; one of {", ".join(LOOKS)}')
    words, untimed, language = read_transcript(spec.get('transcript'))
    stated = spec.get('language') or language
    # The grammar's language: the stated one, else English when the words read as English.
    language = stated or ('en' if is_english(None, ' '.join(w['text'] for w in words)) else None)
    level = read_level(spec.get('level'))
    if look == 'breath' and level is None:
        raise InputError('level: `breath` sets each word at its loudness; without the level curve its '
                         'words stay faint. Measure it with picsart_media_analyze_audio, or pick another look.')
    offset = spec.get('timeOffset', 0)
    notes = []

    chunking = CHUNKING.get(look, 'phrase')
    group = breath_phrases if chunking == 'breath' else (lambda ws, floor: cues(ws, GROUPING[chunking], floor))
    untimed.sort(key=lambda u: u['start'])
    runs = {}
    for w in words:
        runs.setdefault(sum(u['start'] <= w['start'] for u in untimed), []).append(w)
    captions = [c for k in sorted(runs) for c in group(runs[k], untimed[k - 1]['end'] if k else 0.0)]
    settle(sorted(captions + untimed, key=lambda c: c['start']))
    for c in captions:
        c.update(tags=[], emphasize=[], stress=[])
    measured = level is not None and tag_tones(captions, level, language)
    if level is None:
        notes.append('No level curve: no caption is judged from the voice; the marks come from the words alone.')
    elif not measured:
        notes.append('Too little measured speech to judge the voice by: no tone or voice stress is marked.')

    cast = look == 'directors_cut' or look in CAST
    if cast:
        direct(captions, language, bool(captions and untimed and untimed[-1]['start'] > captions[-1]['start']))
    rows = []
    for c in captions:
        if look == 'directors_cut':
            emphasize = c['hero']
        elif look in CAST:
            emphasize = marks(c, language, look in APART)
        else:
            emphasize = c['emphasize']
        rows.append((c['start'], segment(c, emphasize, c['tags'])))
    for u in untimed:
        rows.append((u['start'], segment(u, [], [])))
        notes.append(f'"{u["text"][:40]}" has no word times: one caption over its span, unmarked.')
    rows.sort(key=lambda r: r[0])
    segments = [r[1] for r in rows]
    if not segments:
        raise InputError('transcript: no spoken words to caption')

    loud = any('loudness' in w for s in segments for w in s.get('words', []))
    if look == 'breath' and not loud:
        raise InputError('transcript: `breath` sets each word at its loudness and needs word timings; '
                         'this transcript has none the level curve can measure. Pick another look.')
    layers = [layer('captions', look, segments, stated, offset, loud)]
    if look == 'depth':
        keywords = []
        for c in captions:
            word = key_word(c, language)
            if word is None:
                continue
            soft = [t for t in c['tags'] if t in (SOFT, WHISPER)]
            keywords.append(segment(c, [word], soft))
        if keywords:
            layers.insert(0, layer('captions-keywords', 'depth_words', keywords, stated, offset, loud))
    if look in ('depth', 'orbit'):
        footage = spec.get('footage')
        if footage is None:
            notes.append(f'No footage: in an exported video the {"keyword" if look == "depth" else "ring"} draws in front of the person.')
        else:
            layers.insert(len(layers) - 1 if look == 'depth' else 1, person_copy(footage))
            if look == 'orbit':
                layers[:] = [ring_half(layers[0], front=False), layers[1], ring_half(layers[0], front=True)]
    return {'layers': layers, 'notes': notes}


def main(argv):
    try:
        if len(argv) > 1:
            with open(argv[1], encoding='utf-8') as f:
                spec = json.load(f)
        else:
            spec = json.load(sys.stdin)
        result = dress(spec)
    except (InputError, OSError, ValueError) as err:
        print(str(err), file=sys.stderr)
        return 1
    print(json.dumps(result, ensure_ascii=False, separators=(',', ':')))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
