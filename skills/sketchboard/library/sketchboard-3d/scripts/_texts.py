"""What each character does in a clip, as the board shows it on the timeline: from the lines of the list, the texts of the version before and what the user wrote."""
from __future__ import annotations

import math
import re
from typing import Any, Dict, List, Optional

import _acts as A
import _said as said

Doc = Dict[str, Any]


def wrote(edits: List[Doc]) -> List[Doc]:
    """The texts the user changed, the newest last. `on`: at which 3D."""
    docs = [{**x, **(x['data'] if isinstance(x.get('data'), dict) else {})} for x in edits if isinstance(x, dict)]
    return sorted(({**x, 'on': x.get('on') or x.get('scene')} for x in docs if x.get('who') and isinstance(x.get('text'), str) and x.get('askedAt') and not x.get('gone')), key=lambda x: x['askedAt'])


def lost(edits: List[Doc], on: str, me: str, acts: Dict[str, List[Doc]]) -> List[Doc]:
    """All that the user wrote at another 3D of the clip `me`, and `on` does not have it. `acts`: the texts of each 3D."""
    has = lambda name, x: any(a.get('mine') and (a['who'], a['text']) == (x['who'], x['text'].strip()) for a in acts.get(name, []))
    act = lambda x: x.get('act') or f"{x['who']}-t{x['askedAt']}"
    last = list({(x['on'], act(x)): x for x in wrote(edits)}.values())   # of a text changed twice the newer one counts
    again = lambda x: any(act(y) == act(x) and y['askedAt'] > x['askedAt'] and has(y['on'], x) for y in last)   # they changed it once more where it had been taken up
    return [x for x in last if x['text'].strip() and x['on'] != on and str(x['on']).startswith(me + '-') and not has(on, x) and not again(x)]


def by_user(acts: List[Doc], edits: List[Doc], me: str, names: Dict[str, str]) -> List[Doc]:
    """A line written back with the words of the user is theirs again, else the next build would lose it."""
    same = lambda who, text: (who, A.plain(text, names).strip(' .').lower())
    own = {same(x['who'], x['text']): x['text'].strip() for x in wrote(edits) if x['text'].strip() and str(x['on']).startswith(me + '-')}
    return [{**x, 'text': own[same(x['who'], x['text'])], 'mine': True} if not x.get('mine') and same(x['who'], x['text']) in own else x for x in acts]


def owned(acts: List[Doc], edits: List[Doc], on: str) -> int:
    """Lays what the user wrote at the 3D `on` over its texts, the newest last. How many there are."""
    mine = [x for x in wrote(edits) if x['on'] == on]
    for e in mine:
        full = e['text'].strip()
        short = (e.get('say') or ' '.join(full.split()[:5]))[:A.MOST].strip()
        hit = next((x for x in acts if x['id'] == e.get('act')), None)
        if hit:
            hit.update(say=short, text=full, mine=True, open=not e.get('say'))
        elif full:
            acts.append({'id': e.get('act') or f"{e['who']}-t{e['askedAt']}", 'who': e['who'], 'from': e['from'], 'to': e['to'], 'say': short, 'text': full, 'mine': True, 'open': not e.get('say')})
    return len(mine)


def sentence(text: str, names: Dict[str, str], bad: List[str], long: float) -> Optional[str]:
    """The line `what: …`: clean sentences, names as @key. The longer the clip, the more it may tell."""
    most = max(240, round(25 * long))
    for key, n in sorted(names.items(), key=lambda x: -len(x[1])):
        text = re.sub(rf'(?<![@\w]){re.escape(n)}(?!\w)', '@' + key, text)
    if re.search('[“”„«»「」"]', text):
        bad.append('what: no quotes in it. What somebody says stands in their own line')
    elif len(text) > most:
        bad.append(f'what: {len(text)} letters, {most} at most')
    else:
        return text
    return None


def elsewhere(d: Doc, was: Doc, who: str, a: float, b: float) -> bool:
    """Is somebody somewhere else from a to b than in the version before?"""
    B, C = A.folk(d), A.folk(was)
    if who not in B or who not in C:
        return False
    P, Q = (A.track(x[who][0]['at'], y.get('inSteps')) for x, y in ((B, d), (C, was)))
    return any(math.dist(A.spot(P, t * d['hz']), A.spot(Q, t * was['hz'])) > 30 for t in (a + (b - a) * i / 6 for i in range(7)))


def moves(d: Doc, ends: Doc) -> Dict[str, str]:
    """What the figures do in the 3D, roughly, to write the lines by."""
    B, C = A.folk(d), A.cuts(d)
    first = {who: how for _, _, _, who, _, how, _ in A.starts(d, B, C, True, ends)}
    return {who: (f'{first[who]} at the start, ' if who in first else '') + m for who, m in A.moves(d, B, *C[0][1:])}


def own_key(d: Doc) -> Optional[str]:
    """The key of the place a 3D shows, as the project has it: the room `kitchen-2` is the kitchen, changed."""
    key = (d.get('place') or {}).get('key')
    return re.sub(r'-\d+$', '', key) if key else None


def anew(text: str) -> bool:
    """Do these lines begin the texts from scratch? Only the line `new` does, not the word in a line of the story."""
    lines = [x.strip() for x in text.splitlines() if x.strip() and not re.match(r'\s*what:', x, re.I)]
    return lines[:1] == ['new']


def write(text: str, d: Doc, ends: Doc, me: str, people: List[Doc], words: str = '', before: Optional[Doc] = None, edits: Optional[List[Doc]] = None, what_was: Optional[str] = None) -> Doc:
    """{acts, what, bad, look, put_in}. `before`: {name, acts, scene} of the version before. bad: lines that can not be used, nothing else is right then."""
    names = {p['key']: p.get('name') or p['key'] for p in people}
    B, C = A.folk(d), A.cuts(d)
    place = own_key(d)
    place = None if place in B else place   # a character counts first
    long, look, cut = C[-1][2], [], []
    told = re.search(r'^\s*what:[ \t]*(\S.*)$', text, re.M | re.I)
    text = re.sub(r'^\s*what:.*$', '', text, flags=re.M | re.I)
    fresh = anew(text)
    old = [dict(x) for x in before['acts']] if before else []
    mine = owned(old, edits or [], before['name']) if before else 0
    if fresh:   # begun anew, only what the user wrote themselves stays
        old = [x for x in old if x.get('mine')]
    there = {x['id'] for x in old}
    v = {'people': [{'key': k, 'name': n} for k, n in names.items()]}

    def lay(was: List[Doc], lines: str, used: set, cut: List[str]) -> Any:
        was = [{**x, 'to': min(x['to'], long)} for x in was if (x['who'] in B or x['who'] == place) and x['from'] < long - 0.3 and x['text']]
        new, bad = A.lines(lines, me, B, C, v, cut=cut, place=place)
        acts, _ = A.lay(was, new, place, look, names)
        acts = A.numbered(A.tidy(acts, long, bad, place), used | {x['id'] for x in was})
        return [x if x.get('mine') else {**x, 'say': A.plain(x['say'], names), 'text': A.plain(x['text'], names)} for x in acts], new, bad
    acts, new, bad = lay(old, text, there, cut)
    what = sentence(told[1].strip(), names, bad, long) if told else None if fresh else what_was
    if not told and not what:   # without it the AI video would get the user's words as typed
        bad.append("the line `what: …` is missing: the user's words as one clean English sentence, for the AI video")
    if bad:
        return {'acts': acts, 'what': what, 'bad': bad, 'look': [], 'put_in': []}
    if not told:
        look.append(f'the sentence for the AI video is the one from before. Still true? what: {what}')
    why, more, only_look, adds = A.untold(d, B, C, True, ends, acts, what, {}, place)
    look += A.heard([a for a in acts if a['who'] != place and any(n['who'] == a['who'] and A.over(n, a) > 0 for n in new)], C, True, words, names) + only_look
    kept = [x for x in acts if not x.get('mine') and not any(n['who'] == x['who'] and A.over(n, x) > 0 for n in new)] if before and not fresh else []
    still = [f'{x["who"]} {x["from"]:.1f}-{x["to"]:.1f} "{x["say"]}"' for x in kept if elsewhere(d, before['scene'], x['who'], x['from'], x['to'])]  # type: ignore[index]
    gone = [x for x in old if x.get('mine') and x['who'] == own_key((before or {}).get('scene', {})) != place and x['who'] not in B]
    if gone:
        look.append('it plays in another place now, and what the user wrote for the one before is left out: ' + ', '.join(f'"{x["text"][:50]}"' for x in gone))
    own = [x for x in acts if fresh and x.get('mine')]
    if own:
        look.append('the user wrote these themselves, so they stay word for word: ' + '; '.join(f'{x["who"]} {x["from"]:.1f}-{x["to"]:.1f} "{x["text"][:60]}"' for x in own) + '. One of them is not true any more with the new words of the clip? `-` at its time takes it out')
    if still:
        look.append(f'they are somewhere else than in {before["name"]} there, and the text is the old one. Still true? ' + '; '.join(still[:8]))  # type: ignore[index]
    if more:   # the AI gets only the words, so what the lines leave out goes in at once
        acts, _, bad = lay(acts, '\n'.join(more), set(), [])
        why, _, _, adds = A.untold(d, B, C, True, ends, acts, what, {}, place)
    bad += why
    acts = by_user(acts, edits or [], me, names)
    if adds:
        look.append('the board adds by itself: ' + ' '.join(f'"{x}"' for _, x, _ in adds) + (' Wrong? Then it moves wrongly in the list: no line of a character takes its place, it is big.' if all(x[2] for x in adds) else ' Wrong? Name it in a line of who does it.') + (f' It moves by itself? A line of {place} that names it and begins with it says it instead.' if place else ''))
    if cut:
        look.append('too long, shortened: ' + ', '.join(f'"{x}"' for x in cut))
    return {'acts': acts, 'what': what, 'bad': bad, 'look': look, 'put_in': more, 'mine': mine, 'quiet': [n for n in B if n not in {x['who'] for x in acts}]}
