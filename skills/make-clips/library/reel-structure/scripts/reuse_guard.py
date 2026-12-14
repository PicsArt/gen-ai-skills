#!/usr/bin/env python3
"""Report every run of 4 or more words the user's script shares with the reference.

    python3 scripts/reuse_guard.py reference script.md [--n 4]

The reference is the reference's words in any of these forms:
- picsart_media_transcribe's result (or its `transcript`);
- a JSON list of {start, end, text} entries;
- a structure sheet, JSON or Markdown: its Voice and On screen cells;
- plain text.
The script is Markdown or plain text. Table content columns are matched as separate streams,
with source line numbers retained. Quotes are straightened, case and punctuation dropped, and
whitespace collapsed before comparing. Each shared run is reported once, at its longest, with the script line it
starts on.

Exits 1 for any shared run, 0 for none, 2 for bad input. Standard library only.
Ported from the channel team's tools/reuse_guard.py at commit 3f064f0.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from collections import defaultdict
from typing import Any, Dict, List, Optional, Set, Tuple

import sheet as sheets

# Four shared consecutive words are the channel team's reuse limit.
DEFAULT_N = 4
# Apostrophes are dropped after straightening, so curly and straight contractions agree.
QUOTES = str.maketrans({"‘": "'", "’": "'", "ʼ": "'", "“": '"', "”": '"'})
# The sheet fields that hold the reference's own words. Caption is a style and timing, the
# pattern a copy may keep, so it is not compared.
WORD_FIELDS = ("voice", "on_screen")


def normalise(text: str) -> str:
    text = unicodedata.normalize("NFKC", text).translate(QUOTES).lower().replace("'", "")
    return " ".join("".join(c if c.isalnum() or c.isspace() else " " for c in text).split())


def sheet_words(sheet: Dict[str, Any], fields: Tuple[str, ...] = WORD_FIELDS) -> str:
    """The reference's words in a sheet, field by field and a cell per line, so consecutive Voice
    cells stay one stream of speech with no on-screen text between them; a `?` or "none" cell is
    no words. A NUL separates fields so a shared run cannot cross between them."""
    return "\n\0\n".join("\n".join(b[f] for b in sheet["beats"] if sheets.said(b.get(f))) for f in fields)


def reference_text(value: Any) -> str:
    """The reference's words from a transcript, a transcript list, a sheet or text."""
    if isinstance(value, str):
        return value
    if isinstance(value, dict) and isinstance(value.get("beats"), list):
        return sheet_words(value)
    try:
        return " ".join(w["text"] for w in sheets.read_words(value))
    except sheets.InputError:
        raise ValueError("the reference must be a transcript, a list of {start, end, text}, a sheet or text")


def read_reference(path: str) -> str:
    with open(path, encoding="utf-8-sig") as handle:
        text = handle.read()
    if path.lower().endswith(".json"):
        return reference_text(json.loads(text))
    if path.lower().endswith((".md", ".markdown")):
        try:
            return sheet_words(sheets.parse_markdown(text))
        except sheets.InputError:
            return text
    return text


def find_hits(reference: str, script: str, n: int = DEFAULT_N) -> List[Dict[str, Any]]:
    if n < 1:
        raise ValueError("n must be at least 1")
    # A NUL is a field boundary, kept as a token that no normalised script word can match.
    original = [word for field in reference.split("\0") for word in normalise(field).split() + ["\0"]]
    words, lines = [], []
    for line, text in enumerate(script.splitlines(), 1):
        tokens = normalise(text).split()
        words.extend(tokens)
        lines.extend([line] * len(tokens))
    positions: Dict[Tuple[str, ...], List[int]] = defaultdict(list)
    for i in range(len(original) - n + 1):
        positions[tuple(original[i:i + n])].append(i)
    spans: Set[Tuple[int, int]] = set()
    sources: Dict[Tuple[int, int], List[int]] = {}
    for i in range(len(words) - n + 1):
        for j in positions.get(tuple(words[i:i + n]), ()):
            # A matching predecessor means this alignment was already extended from its start.
            if i and j and words[i - 1] == original[j - 1]:
                continue
            length = n
            while (i + length < len(words) and j + length < len(original)
                   and words[i + length] == original[j + length]):
                length += 1
            spans.add((i, i + length))
            sources.setdefault((i, i + length), []).append(j)
    hits, furthest = [], 0
    for start, end in sorted(spans, key=lambda span: (span[0], -span[1])):
        # A shorter run inside one already reported comes from another occurrence in the reference.
        if end <= furthest:
            continue
        furthest = end
        pieces: Dict[int, List[str]] = {}
        for k in range(start, end):
            pieces.setdefault(lines[k], []).append(words[k])
        hits.append({"line": lines[start], "end_line": lines[end - 1], "words": end - start,
                     "text": " ".join(words[start:end]), "pieces": [" ".join(p) for p in pieces.values()],
                     "start": start, "ref_starts": sources[(start, end)]})
    return hits


# Format labels nobody owns, shared by a genre: allowed on screen, and reported as such, never
# silently (channel team, 2026-11-02). Anything else a caption shares with the reference fails.
GENRE_PHRASES = ("get ready with me", "grwm", "pov", "storytime", "story time", "day in my life",
                 "what i eat in a day", "come with me")


def genre(hit: Dict[str, Any]) -> bool:
    """A hit that lies inside one of GENRE_PHRASES."""
    return allowed(hit, list(GENRE_PHRASES))


def allowed(hit: Dict[str, Any], phrases: List[str]) -> bool:
    """A hit that lies inside a phrase the user allowed (a genre's ritual line, say), word for word.

    A whole hit may lie inside one allowed phrase, or consist of complete allowed phrases."""
    wanted = [normalise(p).split() for p in phrases if normalise(p)]
    words = hit["text"].split()
    # A partial phrase may be used only when the complete hit fits that same phrase.
    if any(" " + hit["text"] + " " in " " + " ".join(p) + " " for p in wanted):
        return True
    # Multiple complete allowed phrases can follow one another across rows.
    reachable = {0}
    for i in range(len(words)):
        if i in reachable:
            reachable.update(i + len(p) for p in wanted if words[i:i + len(p)] == p)
    return len(words) in reachable


# Where a spoken line can end: any punctuation mark but a comma, or a row break; a kept line
# stands between two of these (or the text's edges). A comma is not one, so a kept line's words
# inside another sentence are that sentence's words.
COMMAS = set(",\u060c\u3001\uff0c\ufe50\ufe51\uff64")


def clause_end(c: str) -> bool:
    category = unicodedata.category(c)
    return c in "\n|" or (category.startswith("P") and category != "Pc" and c not in COMMAS)


def clause_edges(text: str) -> List[Tuple[bool, bool]]:
    """For each word of `text`, as `normalise` splits it, whether a line can start before it and
    end after it: a punctuation mark other than a comma, a row break, or the text's own edge."""
    text = unicodedata.normalize("NFKC", text).translate(QUOTES).lower().replace("'", "")
    words: List[List[bool]] = []
    gap_ends, inside = True, False
    for c in text:
        if c.isalnum():
            if not inside:
                if words and gap_ends:
                    words[-1][1] = True
                words.append([gap_ends, False])
                inside, gap_ends = True, False
        else:
            inside = False
            gap_ends = gap_ends or clause_end(c)
    if words:
        words[-1][1] = True
    return [(a, b) for a, b in words]


def kept_speech(hit: Dict[str, Any], phrases: List[str], script: Optional[str] = None,
                labels: Optional[List[bool]] = None, ref_labels: Optional[List[bool]] = None,
                n: int = DEFAULT_N) -> bool:
    """A spoken hit that is the user's kept lines plus fewer than `n` other words beside them.

    A kept line beside a renamed one shares a run that crosses into the renamed line ('try it free
    today meet'): every place an allowed phrase occurs is taken out, and each run of words left
    must be shorter than the words rule's own minimum. The phrases are found in the whole
    `script` the hit came from, so a hit that starts or ends partway into a kept line still has
    that part taken out; a phrase only part of which is in the script takes nothing out, and so do
    its words inside another sentence: a kept line starts and ends where a line can. `labels`
    marks the script's words that are a speaker's label ('Host:'), skipped when a phrase is found, so
    a kept line split across two labelled rows is still one phrase. A label word in the run counts
    as nothing only where the reference has a label there too (`ref_labels`, by the reference's
    words as `find_hits` reads them, at every place the run matches it); where it matches the reference's speech ('She said: "…"'
    against 'She said …'), it is copied speech and counts."""
    whole = script is not None and "start" in hit
    # Without the script, a hit wholly inside a kept line is all that can be told apart.
    if not whole:
        return allowed(hit, phrases)
    wanted = [normalise(p).split() for p in phrases if normalise(p)]
    if not wanted:
        return False
    words = normalise(script).split()
    offset = hit["start"]
    edges = clause_edges(script)
    if len(edges) != len(words):
        edges = [(True, True)] * len(words)
    # A run that is all inside one kept line, and stands as a line of its own, is that line.
    if edges[offset][0] and edges[offset + hit["words"] - 1][1] and allowed(hit, phrases):
        return True
    skip = labels if labels is not None and len(labels) == len(words) else [False] * len(words)
    # A label is not speech only where the reference has a label at the same place; inside the
    # run that is known word for word, and a label word matching the reference's speech counts.
    # Where the run matches the reference in more than one place, a label is one in all of them.
    theirs = ref_labels if ref_labels is not None else []
    starts = hit.get("ref_starts") or []
    skip = list(skip)
    for k in range(hit["words"]):
        if offset + k < len(skip):
            skip[offset + k] = (skip[offset + k] and bool(starts)
                                and all(j + k < len(theirs) and theirs[j + k] for j in starts))
    spoken = [i for i, label in enumerate(skip) if not label]
    said = [words[i] for i in spoken]
    covered = [False] * len(words)
    for p in wanted:
        for i in range(len(said) - len(p) + 1):
            first, last = spoken[i], spoken[i + len(p) - 1]
            # Only the kept line itself, standing whole, is taken out: the same words inside
            # another copied sentence ('subscribe now' in 'never miss out, subscribe now or …') are not.
            if said[i:i + len(p)] == p and edges[first][0] and edges[last][1]:
                covered[first:last + 1] = [True] * (last + 1 - first)
    # A label neither counts toward a run of other words nor ends one.
    covered = [c for c, label in zip(covered[offset:offset + hit["words"]], skip[offset:offset + hit["words"]])
               if not label]
    if not any(covered):
        return False
    run = 0
    for flag in covered + [True]:
        if flag:
            if run >= n:
                return False
            run = 0
        else:
            run += 1
    return True


def positive_int(value: str) -> int:
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("n must be at least 1")
    return number


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("reference")
    parser.add_argument("script")
    parser.add_argument("--n", type=positive_int, default=DEFAULT_N)
    args = parser.parse_args(argv)
    try:
        reference = read_reference(args.reference)
        with open(args.script, encoding="utf-8-sig") as handle:
            script = handle.read()
        tables = sheets.tables(script)
        streams = []
        continuations = []
        lines = script.splitlines()
        prose = list(lines)
        for start, header, body in tables:
            keys = [sheets.column_key(h) for h in header]
            if not any(f in keys for f in ("voice", "on_screen", "caption", "picture")):
                continue  # no content column: its rows stay in the prose stream, read whole
            prose[start:start + 2 + len(body)] = [""] * (2 + len(body))
            for index in range(len(header)):  # every column is its own stream, so none is dropped
                stream = [""] * len(lines)
                for offset, row in enumerate(body):
                    if index < len(row):
                        stream[start + 2 + offset] = re.sub(r"<br\s*/?>", " ", row[index], flags=re.I)
                streams.append("\n".join(stream))
                # Continue this column into the prose before the next table, without
                # mixing in other table cells or reporting prose-only hits twice.
                end = start + 2 + len(body)
                next_table = next((t[0] for t in tables if t[0] >= end), len(lines))
                stream[end:next_table] = lines[end:next_table]
                continuations.append(("\n".join(stream), end))
        if streams:
            streams.append("\n".join(prose))
        hits = [hit for stream in (streams or [script]) for hit in find_hits(reference, stream, args.n)]
        for stream, end in continuations:
            hits.extend(hit for hit in find_hits(reference, stream, args.n)
                        if hit["line"] <= end < hit["end_line"])
        hits.sort(key=lambda hit: (hit["line"], hit["text"]))
    except (OSError, ValueError) as exc:
        print("error: " + " ".join(str(exc).splitlines()), file=sys.stderr)
        return 2
    for hit in hits:
        print(f'{args.script}:{hit["line"]}: {hit["words"]} words: {hit["text"]}')
    if not hits:
        print(f"No shared runs of {args.n} or more words.")
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main())
