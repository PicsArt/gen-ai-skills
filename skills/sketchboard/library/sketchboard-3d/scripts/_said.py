"""What somebody says stands in quotes, and how long it takes. Ported from another source: change it there and port it again, not here."""
import math, re
CLOSES = {'"': '"”', '“': '”"', '„': '“”"', '«': '»', '「': '」'}
VERB = r'(?:(?:say|ask|answer|shout|call|whisper|tell|talk|yell|scream|mutter|murmur|speak|add|repl(?:y|ie))(?:s|es|ed|d|ing)?|said|told|spoke)(?![a-z])'
WHO = r'(?:(?:he|she|they|it|@\w+)\s+)'
SPEAKS = re.compile(rf'^{WHO}?(?:[a-z]+ly\s+)?{VERB}', re.I | re.A)
HOW = r'(?:\s+(?:out|[a-z]+ly|(?:in|with)\s+an?\s+(?:[a-z]+\s+){0,2}(?:voice|tone|whisper|smile|grin|sigh|laugh|frown)|(?:(?:to|at)\s+)?(?:@\w+|him|her|them)))*'   # "says sadly to @ada", "says in a low voice"
LAST = re.compile(rf'(?:[\s,;]*\b(?:and|then|while|but)\b|\s*[,;.])\s*(?:then\s+)?{WHO}?(?:[a-z]+ly\s+)?{VERB}{HOW}$', re.I | re.A)
FIRST = re.compile(rf'^{WHO}?(?:[a-z]+ly\s+)?{VERB}[^,.;]*?\s(?:and|then)\s+(?=\S)', re.I | re.A)
SIGN = re.compile('[\u1100-\u11ff\u3040-\u30ff\u3400-\u4dbf\u4e00-\u9fff\uac00-\ud7af\uf900-\ufaff]')
# Words that say that somebody talks, without what they say. Not that a spoon can talk, nor a talking spoon
TALK = re.compile(rf'\b(?:(?!add)(?<!can )(?<!could )(?<!cannot )(?<!can.t )(?<!able to )(?<!\ba )(?<!\bthe ){VERB}|add(?:s|ed|ing)?\s+that\b|discuss\w*|argu\w+|chat\w*|explain\w*|convers\w*|speech|joke\w*|quarrel\w*)', re.I)
OPEN = re.compile(r'\b(?:talk\w*|discuss\w*|argu\w+|chat\w*|quarrel\w*|convers\w*)', re.I)
tidy = lambda x: re.sub(r'\s+', ' ', x).strip()
bare = lambda x: re.sub(r'^[\s,;:.!?]+|[\s,;:.]+$', '', tidy(x))
def pieces(text):
    """(from, to, words) of everything in quotes; a mark that is never closed goes to the end."""
    out, k = [], 0
    while k < len(text):
        ends = CLOSES.get(text[k])
        if not ends or (text[k] == '"' and k and text[k - 1] in '0123456789'): k += 1; continue
        end = min((i for i in (text.find(x, k + 1) for x in ends) if i > 0), default=len(text)); out.append((k, end + 1, tidy(text[k + 1:end]))); k = end + 1
    return out
def split(text):
    P = pieces(text); rest, a = [], 0
    for f, t, _ in P: rest.append(text[a:f]); a = t
    rest.append(text[a:]); said = [w for *_, w in P if w]
    return {'said': said, 'rest': rest}
def has(text): return bool(split(text)['said'])
def deed(text):
    """What they do besides speaking: 'runs up to @ada and says …' is 'runs up to @ada'."""
    head, *tail = map(bare, split(text)['rest']); first = LAST.sub('', head)
    if first: return ' '.join(x for x in (first, *tail) if x)
    return FIRST.sub('', ' '.join(x for x in tail if x))
def only(say): return not say.strip() or bool(SPEAKS.search(say.strip())) or has(say)
def secs(line): x = tidy(line).replace('@', ''); n = len(SIGN.findall(x)); return max(1, (len(x) - n) / 14 + n / 5.5)
def total(lines): return sum(map(secs, lines)) + 0.25 * max(0, len(lines) - 1)
def over(need, have, what):
    if not need > have + 0.3: return ''
    near = lambda x: max(0.5, math.floor(x * 2 + 0.5) / 2) if x < 3 else math.floor(x + 0.5); b = near(have); a = max(near(need), b + (0.5 if b < 3 else 1))
    return f'This takes about {a:g} second{"" if a == 1 else "s"}, the {what} has {b:g}.'
def same(x, names={}):
    """For comparing: names as they are shown, without marks at the ends, big or small letters."""
    x = re.sub(r'@(\w+)', lambda m: names.get(m[1], m[1]), x).replace('@', '').replace('’', "'").replace('…', '...'); return bare(re.sub(r'[!?]+$', '', tidy(x))).casefold()
def spoken(text, names):
    """[(who or None, words)] in a clip's words: quotes, and `Jon: Wait!`. `who` only where the words make it clear."""
    keys = {**{k: k for k in names}, **{n: k for k, n in names.items() if n not in names}}; [keys.setdefault(n.casefold(), k) for n, k in [*keys.items()]]; key = lambda x: next(k for n, k in keys.items() if re.fullmatch(re.escape(n), x, re.I)); one = '|'.join(re.escape(n) for n in sorted(keys, key=len, reverse=True)); out, P = [], pieces(text)
    if not one: return [(None, w) for *_, w in P if w]
    find = lambda rx, x: re.search(rx, x, re.I); name = rf'@?(?<!\w)({one})(?!\w)'
    for i, (f, t, w) in enumerate(P):
        if not w: continue
        before = re.split(r'[.!?]\s|\n', text[P[i - 1][1] if i else 0:f])[-1]; after = re.split(r'[.!?\n]', text[t:P[i + 1][0] if i + 1 < len(P) else len(text)])[0]
        m = None
        if before.strip(' ,'):   # Jon (…) says "…", Jon: "…"
            near = list(re.finditer(name, before, re.I)); verb = [x for x in re.finditer(VERB, before, re.I)]
            if before.rstrip().endswith(':') and len({key(x[1]) for x in near}) == 1: m = near[0]
            elif verb:   # "Ada says", else the first name of the sentence, if no "he" or "who" comes between
                near = [x for x in near if x.start() < verb[-1].start()]; to = before[near[-1].end():verb[-1].start()] if near else ''
                m = near and (near[-1] if re.fullmatch(r'\s+(?:\w+ly\s+)?', to) else near[0] if not re.search(r'\b(?:he|she|they|it|who)\b', before[near[0].end():verb[-1].start()], re.I) else None) or None
        else: m = find(rf'^[\s,]*{name}\s+(?:\w+ly\s+)?{VERB}', after) or find(rf'^[\s,]*{VERB}\s+{name}', after)
        out.append((f, m and key(m[1]), w))
    blank = list(text)
    for f, t, _ in P: blank[f:t] = '\0' * (min(t, len(text)) - f)
    for m in re.finditer(rf'(?:^|(?<=[\s.!?\0]))@?({one}):[ \t]*([^\n\0]+?)(?=\s*(?:\n|$|\0|@?(?:{one}):))', ''.join(blank), re.I):
        w = m[2]
        if ''.join(blank)[m.end():].lstrip()[:1] == '\0': w = re.sub(rf'(?<=[.!?…])\s+[^.!?…]*(?<!\w)(?:{one}|he|she|they)\s[^.!?…]*?\b{VERB}[^.!?…]*$', '', w, flags=re.I)   # `Jon: Wait! Then Ada says "No."`: the last sentence only brings in the quote
        out.append((m.start(), key(m[1]), tidy(w)))
    return [(who, w) for _, who, w in sorted(out, key=lambda x: x[0]) if bare(w)]
def tell(text, have, names):
    """What a job prints about the lines of a clip."""
    L = spoken(text, names)
    if not L: return ['Somebody talks, and the words don\'t say what: two to four short lines of yours that fit into it (letters / 14 = seconds), and `note` says that they are yours'] if TALK.search(text) else []
    need = total([w for _, w in L]); return ['Said, word for word:'] + [f'  {w_ or "who?"}: "{w}"  {secs(w):.1f} s' for w_, w in L] + [f'  together about {need:.1f} s, there are {have:g} s' + ('. More words than time: do it all the same, the board has told them' if need > have + 0.3 else '')]
