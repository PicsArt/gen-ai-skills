"""What each person does in a finished 3D, as short texts: reads the lines, lays them on what was there, and finds what they leave out.
Ported from another source: change it there and port it again, not here. Fixed here since, keep it in the next port: an action that stays keeps its text before and after a new one."""
import math, re
import _said as said
LOOSE = set('a an the and or but to at in on of with from by for into onto as her his their he she they it is then while'.split())   # no short text ends with one
MOST, LEAST = 28, 1.0   # letters of a short text, names as the board shows them; the shortest action in seconds
def folk(d):   # a head is the only block with more than one ball
    B = {}; [B.setdefault(b['name'], []).append(b) for b in d['moving']]; return {n: l for n, l in B.items() if any(sum('ball' in p for p in b['parts']) > 1 for b in l)}
def cuts(d): return [(c['shot'], c['from'], c['to']) for c in d['cameras']] if d.get('cameras') else [(None, 0, d['part']['to'] - d['part']['from'])]

# ---- what the board can't know: how somebody is at the start, and who moved the small thing
def track(l, n):   # the places or turns of a block. n: they are kept as steps
    if not l: return [(0, 0, 0)]
    if n: s = [0, 0, 0]; l = [s.__setitem__(i % 3, s[i % 3] + x) or s[i % 3] / n for i, x in enumerate(l)]
    return list(zip(l[::3], l[1::3], l[2::3]))
def spot(L, t):
    k = max(0, min(len(L) - 1, t)); i = int(k); j = min(i + 1, len(L) - 1); return [a + (b - a) * (k - i) for a, b in zip(L[i], L[j])]
def size(p): return p.get('box') or ([2 * p['can'][1], p['can'][2], 2 * p['can'][1]] if 'can' in p else [2 * p.get('ball', 0)] * 3)
def kind(name): return re.sub(r'\s+\d+$', '', name)
POSE = {'kneel': ('kneels', r'kneel|knees?\b'), 'crouch': ('crouches', r'crouch|squat|duck'), 'floor': ('sits', r'\b(?:sits?|sitting|sat|seated)\b'), 'cross': ('sits cross-legged', r'\b(?:sits?|sitting|sat|seated)\b|cross-legged'), 'sit': ('sits', r'\b(?:sits?|sitting|sat|seated)\b'), 'rides': ('rides', r'\b(?:rides?|riding|rode)\b|on horseback|\bon (?:the|a|his|her|their) (?:horse|pony|donkey)'), 'lies': ('lies', r"\b(?:lies?|lying|lays?|asleep|sleep\w*|wak(?:es?|ing))\b|in(?:to)? bed|out of bed|on(?:to)? (?:his|her|their|its) (?:back|front|side|stomach|belly)|held down")}
UP = r'\b(?:gets?|stands?|sits?|jumps?|climbs?|helped|pulled) up\b|\b(?:rises?|rolls?|crawls?)\b'   # says at least that they are down
def pose(q): return None if q.get('change') or q.get('jump') else 'rides' if 'rides' in q else 'lies' if 'lies' in q or q.get('flat') else q['low'][0] if 'low' in q else 'sit' if q.get('sit') else None
def under(d, q, is_):
    """What they sit, kneel or lie on: " on the bed". Empty if that isn't clear."""
    if is_ == 'rides': return f" @{q['rides']}"
    x, z = q['at']; level = q.get('y', 0) + (q['lies'].get('y', 0) if 'lies' in q else q['low'][1] if 'low' in q else q.get('high') or 0)
    if is_ == 'sit' and 'animal' not in q: a = math.radians(q['face']); x, z = x - 44 * math.sin(a), z - 44 * math.cos(a)   # `at` is where the feet are
    names = [r['name'] for r in d.get('room', [])]; B = folk(d)
    if (is_ != 'sit' or 'animal' in q) and level < 12: return ' on the floor' if 'room' in names else ' on the ground'
    best = None
    for r in d.get('room', []) + [{'name': m['name'], 'parts': [{**p, 'at': [a + b for a, b in zip(p.get('at') or (0, 0, 0), track(m.get('at'), d.get('inSteps'))[0])]} for p in m['parts']]} for m in d['moving'] if m['name'] not in B]:
        if r['name'] in ('room', 'ground'): continue
        for p in r['parts']:
            w, h, l = size(p); c = p.get('at') or (0, 0, 0); a = math.radians((p.get('turn') or (0, 0, 0))[1]); dx, dz = x - c[0], z - c[2]; far = abs(c[1] + h / 2 - level)
            if far < 16 and abs(dx * math.cos(a) - dz * math.sin(a)) < w / 2 + 12 and abs(dx * math.sin(a) + dz * math.cos(a)) < l / 2 + 12 and (not best or far < best[0]): best = far, r['name']
    return f" on {'a' if sum(kind(n) == kind(best[1]) for n in names) > 1 else 'the'} {kind(best[1])}" if best else ''
def seen(d, body, a, b):
    """Is somebody in the picture of the 3D's own camera, at any time from a to b? The middle of their body."""
    c = d.get('camera'); w, h = d.get('size') or (9, 16)
    if not c or 'fov' not in c: return False
    y, n, P = math.radians(c['yaw']), math.radians(c['down']), track(body['at'], d.get('inSteps')); k = math.tan(math.radians(c['fov'] / 2)); u = (-math.sin(y) * math.cos(n), -math.sin(n), -math.cos(y) * math.cos(n))
    for i in range(13):
        q = spot(P, (a + (b - a) * i / 12) * d['hz']); v = (q[0] - c['at'][0], q[1] - c['high'], q[2] - c['at'][1]); z = sum(s * t for s, t in zip(u, v)); x = v[0] * math.cos(y) - v[2] * math.sin(y); up = v[1] * math.cos(n) - (v[0] * math.sin(y) + v[2] * math.cos(y)) * math.sin(n)
        if z > 5 and abs(x) < z * k * w / h and abs(up) < z * k: return True
    return False
def there(m, hz, n, a, b):
    """From when to when a thing is in sight. The 3D puts what is gone 500 below the floor; between two steps the farther one counts, as in isAway of the board."""
    L = track(m['at'], n); T = [a + (b - a) * i / 24 for i in range(25)]; away = [any(L[max(0, min(len(L) - 1, k))][1] < -400 for k in (math.floor(t * hz), math.ceil(t * hz))) for t in T]; out = []
    for i, t in enumerate(T):
        if away[i]: continue
        if not i or away[i - 1]: out.append([t, t])
        out[-1][1] = t
    return [x for x in out if x[1] > x[0]]
def alone(d, B, a, b):
    """The things for which the board writes a sentence of its own ("The phone moves away"), as things1 in films.js finds them: { name, t: from, when: it leaves or comes to a hand, who: is beside it or None, does: with it, says: the sentence, small, big: no line can take its place }."""
    hz, n = d['hz'], d.get('inSteps'); out = []; things = {}
    for m in d['moving']:
        if m['name'] not in B and len(m.get('at') or ()) > 3: things.setdefault(m['name'], m)
    lean = lambda r: math.degrees(math.acos(math.cos(math.radians(r[1])) * math.cos(math.radians(r[2])))); mid = lambda p: p.get('at') or (0, 0, 0)
    for name, m, at, to in [(name, m, *x) for name, m in things.items() for x in there(m, hz, n, a, b - 0.05)]:
        T = [at + (to - at) * i / 24 for i in range(25)]; F = {w: [spot(track(l[0]['at'], n), t * hz) for t in T] for w, l in B.items()}; low = min(mid(p)[1] - size(p)[1] / 2 for p in m['parts'])
        wide = sorted(max(mid(p)[j] + size(p)[j] / 2 for p in m['parts']) - min(mid(p)[j] - size(p)[j] / 2 for p in m['parts']) for j in range(3))
        W = [spot(track(m['at'], n), t * hz) for t in T]; R = [spot(track(m.get('turn'), n), t * hz) for t in T]; near = {w: [math.dist(p, q) for p, q in zip(W, f)] for w, f in F.items()}; held = 25
        for l in near.values() if wide[2] <= 220 and wide[1] <= 120 else ():   # from when on somebody has it in their hands
            k = 25
            while k and l[k - 1] < 150 and abs(l[k - 1] - l[-1]) < 25: k -= 1
            j = k
            while 0 < j < 25 and (k - j) * (T[1] - T[0]) < 1 and math.dist(W[j], W[j - 1]) > 3: j -= 1
            held = min(held, j + 1 if j < k and (k - j) * (T[1] - T[0]) < 1 else k)
        W = W[:max(1, held)]; e = len(W) - 1; high = [p[1] for p in W]; way, go, top = [], 0, 0
        if near and all(min(l[i] for l in near.values()) < 70 for i in range(len(W))): continue
        def ends():
            up = high[top] - high[go]
            if abs(up) > 35: way.append('sinks into the ground' if up < 0 and -60 < high[go] + low < 25 else ('takes off' if high[go] + low < 25 else 'rises') if up > 0 else 'comes down' + (' and lands' if high[top] + low < 25 else ''))
        for i in range(1, len(high)):
            up = high[top] - high[go] or high[i] - high[go]; up = (up > 0) - (up < 0)
            if (high[i] - high[top]) * up > 0: top = i
            elif (high[top] - high[i]) * up > 35: ends(); go, top = top, i
        ends()
        if held == 25 and -60 < high[0] + low < 25 and lean(R[0]) < 20 and lean(R[-1]) > 45: way = ['falls over']
        if not way and math.dist(W[0][::2], W[e][::2]) > 60:
            c = lambda i: [sum(f[i][j] for f in F.values()) / len(F) for j in (0, 2)]; k = math.dist(W[e][::2], c(e)) / max(1, math.dist(W[0][::2], c(0))) if F else 1; way = ['comes closer' if k < 0.8 else 'moves away' if k > 1.25 else 'moves past']
        if not way and any(abs(p - q) > 20 for p, q in zip(R[e], R[0])): way = ['turns']
        if not way: continue
        i = max(0, next((i for i, p in enumerate(W) if math.dist(p, W[0]) > 5), 0) - 1); who = min(near, key=lambda w: near[w][i], default=None); it = {'name': name, 't': T[i], 'when': T[i], 'who': None, 'does': '', 'says': (f'A {kind(name)} ' if kind(name) != name else f'The {name} ') + ', then '.join(way) + '.', 'small': wide[2] < 60, 'big': any(sorted(size(p))[1] > 120 for p in m['parts'])}; out.append(it)
        if who is None or near[who][i] > 120 or wide[2] > 220: continue
        l = near[who][:len(W)]; had = near[who][0] < 70; k = kind(name)
        it.update(who=who, when=T[next((j for j in range(i, len(l)) if l[j] > l[0] + 20), i + 1) - 1 if had else i], does=f'opens the {k}' if re.search(r'(door|gate|lid|drawer|window)$', k) else f'throws the {k}' if max(high) - high[0] > 35 and it['small'] else f'puts the {k} down' if had or held == 25 else f'takes the {k}')
    return out
HANDLES = re.compile(r'\b(hold|carr[iy]|throw|toss|pull|push|grab|take|pick|swing|catch|drop|lift|raise|lower|wave|draw|kick|hit|put|give|pass|hand|drag|spin|roll|open|close|shake|lay|lean|tie|cut|fold|unfold)(s|es|ies)?\b[^.;]*$', re.I)   # as in films.js
PART = set('top bottom left right front back side end part piece half corner edge lid upper lower middle'.split())   # which part it is, not what it is
word = lambda x: re.findall(r'[^\W\d_]+', x.lower())
def handled(it, text, since):
    """Does the board leave its own sentence out because of this line? handled1 in films.js."""
    at = re.search(rf'\b{re.escape((word(kind(it["name"])) or [" "])[-1])}', text.lower()); return bool(not it['big'] and at and at.start() and it['t'] > since - 0.5 and HANDLES.search(text[:at.start()]))
def starts(d, B, C, clip, ends):
    """Who doesn't stand at the start of the clip or of a shot: (shot, from, to, who, which, "sits on the bed", the same at the end)."""
    out = []
    for (n, a, b), q in zip(C, [ends] if clip else (ends or {}).get('filmed') or []):
        if not q or not q.get('start') or not clip and n is not None and q['shot'] != n: continue
        last = {p['key']: pose(p) for p in (q if clip else q['end'])['people']}
        for p in q['start']['people']:
            is_ = p['key'] in B and pose(p)
            if is_: out.append((n, a, b, p['key'], is_, POSE[is_][0] + (' face down' if is_ == 'lies' and (p.get('lies') or {}).get('on') == 'front' else ' on its side' if p.get('flat') in ('left', 'right') else '') + under(d, p, is_), last.get(p['key']) == is_))
    return out
def untold(d, B, C, clip, ends, acts, what, facts, place=None):
    """What the lines leave out and the AI could not know: (refused, the finished lines, only to look at, what the board adds by itself). facts: the things of each shot that the video shows moving."""
    new, why, look, adds = {}, [], [], []; at = lambda t: f'{t:.2f}'.rstrip('0').rstrip('.')
    def line(x, n, off, **k): return new.setdefault((x['who'], x['from']), {'x': x, 'n': n, 'off': off, 'first': [], 'text': x.get('text', ''), 'then': [], 'from': x['from'], 'to': x['to']})
    def put(x, text):
        if x.get('mine'): look.append(f'the user wrote "{x["text"][:50]}", and that stays. It doesn\'t say: {x["who"]} {text}')
        return not x.get('mine')
    for n, a, b, who, is_, how, stays in starts(d, B, C, clip, ends):
        on = re.search(r' on (?:the|a) (.+)$', how); ok = POSE[is_][1] + (rf'|\bon (?:the|a) {re.escape(on[1])}\b' if on else ''); mine = sorted((x for x in acts if x['who'] == who), key=lambda x: x['from']); here = [x for x in mine if x['to'] > a + 0.3 and x['from'] < b - 0.05]
        if not here:
            if clip and seen(d, B[who][0], a, b): line({'who': who, 'from': 0, 'to': b if stays else min(b, 1.5)}, n, a)['first'].append(how); why.append(f'{who} {how}, and has no line')
            continue
        x = here[0]
        if re.search(ok, x['text'] + ' ' + x['say'], re.I) or re.search(rf'@{who}\b[^.@]*(?:{ok})', what or '', re.I): continue
        if not clip and (x['from'] > a + 1 or re.search(UP, x['text'], re.I) or any(re.search(ok, y['text'], re.I) for y in mine if y['from'] < x['from'])): continue
        if not clip and (is_ == 'sit' or not stays): look.append(f'shot {n or d.get("shot")}: {who} {how} at first, no line says so' if n or d.get('shot') else f'{who} {how} at first, no line says so'); continue
        if clip and x.get('mine') and x['from'] >= a + LEAST: x = {'who': who, 'from': a, 'to': x['from'], 'say': 'does nothing before that'}   # before what the user wrote
        if put(x, how): line(x, n, a)['first'].append(how); why.append(f'{who} {how}' + (f' at the start of shot {n}' if n else ' at the start') + f', and "{x["say"]}" doesn\'t say so')
    for n, a, b in C:
        for it in alone(d, B, a, b):
            name, t, who = it['name'], it['t'], it['who']; its = set(word(kind(name))) - PART; part = not its or word(name)[-1] in PART or re.match(r'(\w+) of ', name) and word(name)[0] in PART
            if any(x['who'] == place and (word(kind(name)) or [' '])[-1] in word(x['text']) and x['from'] <= t + 1 and x['to'] > t for x in acts): continue   # a line of the place says it, then the board doesn't
            if any(handled(it, x['text'], x['from']) for x in acts) or any(its & set(word(str(f))) for f in facts.get(n or d.get('shot'), [])): continue
            x = min((x for x in acts if x['who'] != place and its & set(word(x['text'])) and x['from'] < it['when'] + 2.5 and x['to'] > t - 1), key=lambda x: (x['who'] != who, abs(x['from'] - t)), default=None)
            if part and clip and not it['big']: why.append(f'the board adds "{it["says"]}", and "{name}" is only a part. Give it the name of the whole thing in the list, and build it again'); continue
            if it['big'] or not x and not (who and it['small']): adds.append((n, it['says'], it['big'])); continue
            if not clip: look.append(f'the {name} moves at {it["when"] - a:.1f} s{f" of shot {n}" if n else ""}, and no line says who does it: {who + " " + it["does"] if who else x["who"]}?'); adds.append((n, it['says'], False)); continue
            why.append(f'the {name} moves at {it["when"]:.1f} s, and no line says who does it' if not x else f'the board adds "{it["says"]}", though "{x["say"]}" is meant')
            if x and not x.get('mine'):   # their own line, with the whole name and early enough
                since = x['from'] if t > x['from'] - 0.5 else math.floor((t + 0.4) * 10) / 10; L = line(x, n, a); w = next(w for w in word(L['text']) if w in its); text = L['text'] if word(kind(name))[-1] in word(L['text']) else re.sub(rf'\b{re.escape(w)}\b', kind(name).lower(), L['text'], count=1, flags=re.I)
                if handled(it, text, min(since, L['from'])):
                    L.update({'text': text, 'from': min(since, L['from'])}); z = max((y for y in acts if y['who'] == x['who'] and y['from'] < x['from']), key=lambda y: y['from'], default=None)
                    if z and z['to'] > L['from'] and put(z, 'less long'): q = line(z, n, a); q['to'] = min(q['to'], L['from'])
                    continue
                if L == {**L, 'first': [], 'then': [], 'text': x['text'], 'from': x['from'], 'to': x['to']}: del new[x['who'], x['from']]
            if not who: why[-1] += f'. Begin that line by {t + 0.4:.1f} s, with a word such as pulls, takes or puts before "{kind(name)}"'; continue
            x = max((x for x in acts if x['who'] == who and x['from'] < min(t + 0.45, it['when'] + 0.1) and x['to'] > t - 0.3), key=lambda x: x['from'], default=None)   # one that begins later: the board would say it once more
            if not x: line({'who': who, 'from': round(t, 1), 'to': min(b, round(max(t, it['when'] - 0.5), 1) + 1)}, n, a)['then'].append(it['does'])
            elif put(x, it['does']): line(x, n, a)['first' if it['does'].startswith('opens') else 'then'].append(it['does'])
    L = []
    for who in dict.fromkeys(k[0] for k in new):
        L.append(who)
        for k in sorted(k for k in new if k[0] == who):
            q = new[k]; full = ', '.join(y for y in (*q['first'], q['text']) if y); then = ', '.join(q['then']); full += (', then ' if ' and ' in full or ',' in full else ' and ' if full else '') + then if then else ''
            L.append((f"{q['n']} " if len(C) > 1 else '') + at(q['from'] - q['off']) + '-' + at(q['to'] - q['off']) + ' ' + (f"{q['x']['say']} | {full}" if q['text'] and full != q['x']['say'] else full))
    return why, L, look, adds

# ---- without lines: what is there
def moves(d, B, a, b):
    """What the figures do from a to b, roughly: walks, lies, is in the air, turns."""
    hz, n = d['hz'], d.get('inSteps'); out = []; four = {w: l[0] for w, l in B.items() if not any(p.get('box') == [12, 10, 1.4] for p in l[0]['parts']) and len(l[0]['parts']) > 1}   # the animals
    for who, l in B.items():
        body = l[0]; P, W = track(body['at'], n), track(body['turn'], n); at = lambda L, t: L[max(0, min(len(L) - 1, round(t * hz)))]; low = min(p[1] for p in P if p[1] > 60) if any(p[1] > 60 for p in P) else 0; spans = []
        t = a
        while t < b - 0.05:
            u = min(b, t + 0.2); p, q, w = at(P, t), at(P, u), at(W, t); up = math.cos(math.radians(w[1])) * math.cos(math.radians(w[2])); v = math.hypot(p[0] - q[0], p[2] - q[2]) / (u - t); turn = abs((at(W, u)[0] - w[0] + 180) % 360 - 180) / (u - t)
            on = next((w for w, x in four.items() if w != who for o, y in [(at(track(x['at'], n), t), math.radians(at(track(x['turn'], n), t)[0]))] for i, j in [(p[0] - o[0], p[2] - o[2])] for wide, _, long in [x['parts'][0].get('box') or (0, 0, 0)]   # a thing of balls has no back
                       if abs(i * math.cos(y) - j * math.sin(y)) < wide / 2 and abs(i * math.sin(y) + j * math.cos(y)) < long / 2 and p[1] > o[1] + 25), None)   # over its back: who stands beside it doesn't ride it
            is_ = f'rides {on}' if on else 'lies' if up < 0.92 and len(l) < 6 and not any(p.get('box') == [12, 10, 1.4] for p in body['parts']) else 'sits' if who in four and 0.45 < up < 0.92 else 'lies' if up < 0.45 else 'in the air' if low and p[1] > low + 45 and p[1] > 125 else 'runs' if v > 220 else 'walks' if v > 45 else 'turns' if turn > 70 else 'leans' if up < 0.9 else ''
            if spans and spans[-1][0] == is_: spans[-1][2] = u
            else: spans.append([is_, t, u])
            t = u
        out.append((who, ', '.join(f'{k} {f - a:.1f}-{z - a:.1f}' for k, f, z in spans if k and z - f > 0.25) or 'stays'))
    return out

# ---- the lines
def plain(x, names):
    """As the middle of a sentence, the board puts the name in front of it: a small letter unless it is a name, no full stop."""
    x = x if x.endswith(('..', '…')) else x.removesuffix('.'); w = re.match(r"[A-Z][a-z]*(?![\w'’])", x)
    return x[0].lower() + x[1:] if w and w[0] != 'I' and not any(w[0] in q.split() for q in names.values()) else x
def lines(text, k, B, C, v, own=None, cut=None, wrote=None, place=None):
    """The lines as acts in seconds of the 3D, and what is wrong with them. `wrote`: in a shot of the video, all that the user wrote; None in a clip. `place`: the key of the scene's place, which has lines too."""
    names = {p['key']: p['name'] for p in v.get('people', [])}; swap = sorted(((n, key) for key, n in names.items() if key in B), key=lambda x: -len(x[0])); who, out, bad = own, [], []; cut = [] if cut is None else cut; span = {n: (a, b) for n, a, b in C}; one = len(C) == 1 or own
    def words(x):   # names become @key, so that a new name shows by itself
        for n, key in swap: x = re.sub(rf"(?<![@\w]){re.escape(n)}(?!\w|\s\d)", '@' + key, x)
        return x.strip()
    def bare(x):   # "The mouse stands at …", "She stands at …": the board puts the name in front by itself
        y = re.sub(rf"^(?:(?:the\s+)?@?(?:{re.escape(names.get(who, who))}|{re.escape(who)})(?![\w'’]|\s*,|\s+(?:and|or|with)\b)|(?:he|she|it)(?=\s))\s*", '', x, flags=re.I); return y or x
    for i, raw in enumerate(text.splitlines(), 1):
        L = raw.strip(); say = lambda x: bad.append(f'"{L[:60]}": {x}')
        if not L or L in ('same', 'new'): continue
        m = re.fullmatch(r'(?:shot\s*)?(?:(\d+)\s+)?(\d+(?:\.\d+)?)\s*(?:-|to)\s*(\d+(?:\.\d+)?)\s*s?[:\s]\s*(.+)', L)
        if not m:
            key = L.strip('@: '); key = place if place and re.fullmatch(re.escape(place) + r'-\d+', key) else key   # the room `kitchen-2` is the kitchen
            if key in B or key == own or place and key == place: who = key
            else: say(f'neither a line (shot from-to words) nor somebody in this 3D: {", ".join(B)}' + (f', nor its place: {place}' if place else ', and its place has no key: write keep(\'…\') in the list')); who = None if not re.match(r'\d', L) else who
            continue
        n, a, b, rest = m[1] and int(m[1]), float(m[2]), float(m[3]), m[4]
        if not who: say('whose line is it? Their key stands alone above it'); continue
        if one: off, end = 0, C[-1][2]
        elif n not in span: say(f'shot {n} is not in it, there are {", ".join(str(x) for x in span)}' if n else f'the shot is missing: {", ".join(str(x) for x in span)}'); continue
        else: off, end = span[n][0], span[n][1] - span[n][0]
        if b > end + 0.35 or a >= b: say(f'the time is outside, {"shot " + str(n) if n and not one else "it"} lasts {end:.1f} s' if b > a else 'it ends before it begins'); continue
        its = who == place and who not in B; clean = (lambda x: plain(words(x), names)) if its else lambda x: plain(bare(words(x)), names)   # what the place does has a subject of its own: "it rains"
        short, _, full = rest.partition('|'); short = clean(short.strip().rstrip('.')); full = clean(full)
        wrong = [x for x in re.findall(r'@(\w+)', short + ' ' + full) if x not in B and x not in names and x != own]
        if wrong: say(f'@{wrong[0]} is nobody here: ' + ', '.join('@' + x for x in B)); continue
        if its and (said.has(short) or said.has(full)): say('a place says nothing, and no quotes in its lines. What a character says stands in their own line'); continue
        mine = {}
        if said.has(short) or said.has(full):   # the words are in the full text, the short one says what else they do
            if not said.has(full): full = f'{short} {full}'.strip()
            if wrote is not None:
                alien = [w for w in said.split(full)['said'] if said.same(w, names) not in wrote]
                if alien: say(f'the user did not write "{alien[0]}". A shot of the video has its own sound: "talks to @…"'); continue
                mine = {'mine': True}
            short = (said.deed(short) if said.has(short) else short) or 'says something'
            if said.only(short) and len(short.split()) < 2: short = 'says something'
        seen = re.sub(r'@(\w+)', lambda q: names.get(q[1], q[1]), short)
        if len(seen) > MOST:   # too long: the first words, all of it as the full text
            full = full or short; w = short.split()
            while w and (len(re.sub(r'@(\w+)', lambda q: names.get(q[1], q[1]), ' '.join(w))) > MOST or w[-1].strip(',').lower() in LOOSE): w.pop()
            k = max((i for i, q in enumerate(w[:-1]) if q.endswith(',')), default=None)
            if k is not None and not w[-1].endswith(','): w = w[:k + 1]   # one whole action, not a second one cut in the middle
            short = ' '.join(w).strip(','); cut.append(short)
        out.append({'who': who, 'from': round(off + a, 2), 'to': round(off + min(b, end), 2), 'say': short, 'text': full or short, **mine, 'line': L})
    return out, bad
def tidy(acts, long, bad, place=None):
    """One at a time for each person, but not for the `place`, where it rains while a lamp goes out: the same one across a cut is one; a small overlap ends the first; a very short one gets the free time beside it."""
    out = []
    for who in dict.fromkeys(a['who'] for a in acts):
        l = []
        for a in sorted((a for a in acts if a['who'] == who), key=lambda a: a['from']):
            z = l[-1] if l else None
            if z and z['say'].lower() == a['say'].lower() and (a['text'] == z['text'] or any(x['text'] == x['say'] for x in (a, z))) and a['from'] - z['to'] < 0.3 and not (a.get('mine') or z.get('mine')) and said.split(a['text'])['said'] == said.split(z['text'])['said']: z['to'] = max(z['to'], a['to']); z['text'] = max(z['text'], a['text'], key=len); continue
            if z and who != place and a['from'] < z['to']:
                if a['from'] - z['from'] < 0.5: bad.append(f'"{a.get("line", a["say"])}": {who} does "{z["say"]}" at the same time. One line for both'); continue
                z['to'] = a['from']
            l.append(a)
        for i, a in enumerate(l):   # shorter than a second
            if who == place: a['to'] = round(min(long, max(a['to'], a['from'] + LEAST)), 2); a['from'] = round(max(0, min(a['from'], a['to'] - LEAST)), 2); continue
            if a['to'] - a['from'] < LEAST - 0.01: a['to'] = round(min(a['from'] + LEAST, l[i + 1]['from'] if i + 1 < len(l) else long), 2)
            if a['to'] - a['from'] < LEAST - 0.01: a['from'] = round(max(a['to'] - LEAST, l[i - 1]['to'] if i else 0), 2)
        out += l
    return out
def over(a, b): return min(a['to'], b['to']) - max(a['from'], b['from'])
def rest(a, n):
    """What stays of the line `a` before and after the new line `n`. Nothing if `n` takes it away or only gives it another time; what they say is said once."""
    if a.get('mine') or n['say'] == '-' or n['say'].lower() == a['say'].lower(): return []
    out = [{**{k: v for k, v in a.items() if k != 'id'}, 'from': f, 'to': t} for f, t in ((a['from'], n['from']), (n['to'], a['to'])) if t - f >= LEAST - 0.01]
    return out if not said.has(a['text']) else [] if said.has(n['text']) else out[:1]
def again(left, n):
    """The lines of the place that `n` is anew. Two things may happen there at once, so only the same words or nearly the same time say it; `-` takes away the one it fits best."""
    fits = lambda a: over(a, n) / (max(a['to'], n['to']) - min(a['from'], n['from'])); l = [a for a in left if a['who'] == n['who']]
    return sorted((a for a in l if fits(a) > 0), key=fits)[-1:] if n['say'] == '-' else [a for a in l if n['say'].lower() == a['say'].lower() or fits(a) > 0.7]
def on_line(a, n): return a['who'] == n['who'] and (over(a, n) > min(0.5, (a['to'] - a['from']) / 2) or not a.get('mine') and a['from'] < n['from'] and n['to'] < a['to'])
def ends(n, a): return n['say'] == '-' and n['who'] == a['who'] and n['from'] <= a['from'] and a['to'] <= n['to']   # a "-" over the whole line takes it away, whatever new rows stand there
def one_each(old, new, place=None, look=None, names={}):
    """What the user wrote, split by the new lines: [(their line, the only new line that has it)]. The one that says what they say, else the one with most of their words, else the first. A line takes the words of one only."""
    words = lambda x: {w for w in re.findall(r"\w+", re.sub(r'@(\w+)', lambda q: names.get(q[1], q[1]), x['text']).lower()) if len(w) > 3}; heard_in = lambda x: {said.same(w, names) for w in said.split(x['text'])['said']}; out = []; taken = []
    split = [(a, [n for n in new if n['say'] != '-' and on_line(a, n)]) for a in old if a.get('mine') and a['who'] != place]
    for a, l in sorted(split, key=lambda x: len(x[1])):
        free = [n for n in l if not any(n is t for t in taken)] or l
        if not l: continue
        its = max(free, key=lambda n: (len(heard_in(n) & heard_in(a)), len(words(n) & words(a)))); taken.append(its)
        if len(l) < 2: continue
        out.append((a, its))
        if look is not None and its['text'] != a['text']: look.append(f'{a["who"]}: the user\'s own words "{a["text"][:50]}" stand whole in {its["from"]:.1f}-{its["to"]:.1f} only. Another of the new lines is meant? Write their words there, exactly')
        twice = [n for n in l if n is not its and heard_in(n) & heard_in(a)]
        if look is not None and twice: look.append(f'{a["who"]} says the same again in {twice[0]["from"]:.1f}-{twice[0]["to"]:.1f}: leave it out there')
    return out
def lay(old, new, place=None, look=None, names={}):
    """New lines on what is there: they take its place at their time, and what was there goes on before and after them. What the user wrote keeps their words and gets the new time."""
    gone = [a for a in old if a.get('mine') and a['who'] != place and any(ends(n, a) for n in new)]   # before anything else, so that it doesn't matter where the "-" is written
    left = [dict(a) for a in old if not any(a is x for x in gone)]; out = []; kept = [a['say'] for a in gone]; whose = one_each(left, new, place, look, names)
    has_row = [a for a in left if a.get('mine') and a['who'] != place and any(n['say'] != '-' and on_line(a, n) for n in new)]
    for n in new:
        near = again(left, n) if n['who'] == place else [a for a in left if on_line(a, n)]; hit = [a for a in near if not any(x is a and its is not n for x, its in whose)]
        if n['say'] == '-': hit = [a for a in hit if not any(a is x for x in has_row) and not (a.get('mine') and any(ends(n, x) for x in gone))]   # a line that has a new row is only shorter; and one "-" takes no neighbour besides
        mine = max((a for a in (near if n['say'] == '-' else hit) if a.get('mine')), key=lambda a: over(a, n), default=None); mine = mine if any(a is mine for a in hit) else None   # a "-" that is about a line with a new row takes no other one instead
        newer = bool(n.get('mine') and not (mine and {said.same(w) for w in said.split(n['text'])['said']} <= {said.same(w) for w in said.split(mine['text'])['said']}))   # `newer`: the user said other words since then, these count
        if newer: mine = None
        if n['say'] != '-': out.append({**n, 'id': next((a['id'] for a in ([mine] if mine else hit) if a.get('id') and a['id'] not in {o.get('id') for o in out}), None), **({q: mine[q] for q in ('say', 'text', 'mine') if q != 'say' or not mine.get('open')} if mine else {})})   # `open`: nobody has made their words short yet, then the new line does
        left = [a for a in left if a not in hit or (a.get('mine') and a is not mine and not newer)] + [x for a in hit if a['who'] != place for x in rest(a, n)]
        if mine: kept.append(mine['say'])
    for n in new:   # what only touches a new line gives way to it
        for a in left:
            if a['who'] == n['who'] != place and not a.get('mine') and over(a, n) > 0: a.update({'to': n['from']} if a['from'] < n['from'] else {'from': n['to']})
    return left + out, kept
def numbered(acts, used):
    for a in acts:
        if not a.get('id'):
            n = 1
            while f"{a['who']}-{n}" in used: n += 1
            a['id'] = f"{a['who']}-{n}"
        used.add(a['id'])
    return [{q: a[q] for q in ('id', 'who', 'from', 'to', 'say', 'text', 'mine') if q in a} for a in sorted(acts, key=lambda a: (a['from'], a['who']))]

def heard(acts, C, clip, asked, names):
    """What to look at once about what is said: words that nobody asked for, and words that need more time than there is."""
    out = []; given = said.spoken(asked, names); talk = said.OPEN if given else said.TALK   # lines are given: only "they talk about …" besides them leaves room for others
    for a in acts:
        W = said.split(a['text'])['said']
        if not W: continue
        if clip and asked and not a.get('mine') and not talk.search(re.sub('[“„«「"][^”“»」"]*[”“»」"]', '', asked)) and not all(said.same(w, names) in said.same(asked, names) for w in W): out.append(f'{a["who"]} says "{W[0][:40]}": the words of the clip don\'t have that, and nobody talks in them')
        line = re.sub(r'@(\w+)', lambda q: names.get(q[1], q[1]), ' '.join(W)); end = min([next((t for _, f, t in reversed(C) if f <= a['from'] + 0.05), C[-1][2]), *(b['from'] for b in acts if b['who'] == a['who'] and b['from'] > a['from'])])
        if said.secs(line) > end - a['from'] + 0.3: out.append(f'{a["who"]} says "{line[:40]}": it takes about {said.secs(line):.1f} s, there are {end - a["from"]:.1f}. Begin earlier if you can')
    return out
