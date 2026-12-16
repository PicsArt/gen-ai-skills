"""Read a QC inspector's report: check its shape, keep only critical and major findings, and
recompute its verdict, so nothing passes that was not checked.

    python3 scripts/inspection.py qc-v3-r1.json [--record edit-footage.json]

Prints {verdict, blocking, findings, conflicts, open, checked, problems, dropped}. Exits 0 on a
pass, 1 when there is anything to fix or check, 2 when the report itself is malformed.
"""
from __future__ import annotations

import argparse
import json
import sys

CHECKS = ['steadiness', 'lips', 'cut-word', 'shot-length', 'jump-cut', 'upright', 'legible-text', 'captions', 'audio', 'end-card', 'unasked-label', 'meaning', 'keepers']
# Checks owed only when the record holds what they check: the reference's format.
FORMAT_CHECKS = ['reference-match']
# The cold watch and physical interactions apply only to edits that include them.
OPTIONAL_CHECKS = ['gaps', 'interaction']
KNOWN = CHECKS + FORMAT_CHECKS + OPTIONAL_CHECKS
SEVERITIES = ['critical', 'major']
BELOW = ['minor', 'nit']  # left out of the report on purpose: dropped and counted
CONFIDENCES = ['high', 'low']


def _frame_range(pair: object) -> bool:
    return (isinstance(pair, list) and len(pair) == 2
            and all(type(n) is int for n in pair) and 0 <= pair[0] <= pair[1])


def _interaction_gaps(plan: dict, report: dict) -> list[dict]:
    """Verify declared coverage, never infer visual success from frame numbers."""
    def gap(why: str) -> dict:
        return {'check': 'interaction', 'why': why}

    if not isinstance(plan, dict) or not plan.get('version') or plan['version'] != report.get('version'):
        return [gap('missing interaction plan or render version mismatch')]
    windows = plan.get('frames')
    if not isinstance(windows, dict) or not windows:
        return [gap('missing interaction windows for this render')]
    evidence = report.get('interactions')
    missing = []
    for name, window in windows.items():
        item = evidence.get(name) if isinstance(evidence, dict) else None
        if not _frame_range(window):
            missing.append(gap(f'{name}: invalid planned frame range'))
            continue
        if not isinstance(item, dict) or not isinstance(item.get('observed'), str) or not item['observed'].strip():
            missing.append(gap(f'{name}: no visual observation for this action'))
            continue
        runs = item.get('seen')
        if not isinstance(runs, list) or not all(_frame_range(run) for run in runs):
            missing.append(gap(f'{name}: invalid inspected frame ranges'))
            continue
        # Runs may overlap or arrive out of order. Never fill holes between stills.
        cursor, last = window
        for start, end in sorted(runs):
            if start > cursor:
                break
            cursor = max(cursor, end + 1)
        if cursor <= last:
            missing.append(gap(f'{name}: coverage missing at frame {cursor}'))
    return missing


def read(report: dict, locked: list[str] | None = None, has_format: bool = False,
         interaction_windows: dict | None = None) -> dict:
    problems: list[str] = []
    findings, dropped = [], 0
    for i, f in enumerate(report.get('findings') or []):
        if not isinstance(f, dict):
            problems.append(f'findings[{i}] is not an object')
            continue
        severity = str(f.get('severity', '')).lower()
        if severity in BELOW:
            dropped += 1
            continue
        if severity not in SEVERITIES:
            problems.append(f'findings[{i}] severity "{f.get("severity")}" is not critical or major')
            continue
        for field in ('check', 'at', 'what', 'method', 'confidence'):
            if field not in f:
                problems.append(f'findings[{i}] is missing "{field}"')
        if not isinstance(f.get('check'), str) or f.get('check') not in KNOWN:
            problems.append(f'findings[{i}] check "{f.get("check")}" is not one of {", ".join(KNOWN)}')
        if f.get('confidence') not in CONFIDENCES:
            problems.append(f'findings[{i}] confidence must be high or low')
        if not (f.get('fix') or f.get('alternative')):
            problems.append(f'findings[{i}] offers no fix or alternative: a check flags and offers, it never just drops')
        findings.append({**f, 'severity': severity})
    opened = []
    for i, o in enumerate(report.get('open') or []):
        if not isinstance(o, dict):
            problems.append(f'open[{i}] is not an object with check and why: {o!r}')
            opened.append({'check': None, 'why': str(o)})  # kept open, never dropped
            continue
        if not o.get('why'):
            problems.append(f'open[{i}] does not say why it could not be checked')
        opened.append(o)
    checked_input = report.get('checked', [])
    if not isinstance(checked_input, list):
        problems.append('checked must be a list')
        checked_input = []
    checked = [c for c in checked_input if isinstance(c, str) and c in KNOWN]
    if interaction_windows is not None or 'interaction' in checked or report.get('interactions'):
        opened.extend(_interaction_gaps(interaction_windows, report))
        if any(o.get('check') == 'interaction' for o in opened):
            checked = [c for c in checked if c != 'interaction']
    accounted = set(checked) | {o.get('check') for o in opened if isinstance(o.get('check'), str)} \
        | {f.get('check') for f in findings if isinstance(f.get('check'), str)}
    required = CHECKS + (FORMAT_CHECKS if has_format else [])
    if interaction_windows is not None:
        required.append('interaction')
    for check in required:
        if check not in accounted:
            opened.append({'check': check, 'why': 'the report neither ran it nor said why not'})
    locked_phrases = set(locked or [])
    conflicts = []
    for f in findings:
        phrase = f.get('locked')
        if phrase or f.get('check') == 'meaning':
            conflicts.append(f)
            if phrase and locked is not None and phrase not in locked_phrases:
                problems.append(f'a finding names the locked phrase "{phrase}", which the record does not lock')
    verdict = 'fix' if findings else ('open' if opened else 'pass')
    return {
        'version': report.get('version'),
        'verdict': verdict,
        'blocking': [f for f in findings if f['severity'] == 'critical'],
        'findings': [f for f in findings if f not in conflicts],
        'conflicts': conflicts,
        'open': opened,
        'checked': checked,
        'problems': problems,
        'dropped': dropped,
    }


def main(argv: list[str]) -> int:
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('report')
    p.add_argument('--record')
    args = p.parse_args(argv)
    try:
        with open(args.report, encoding='utf-8') as f:
            text = f.read()
        if '```' in text:
            text = text.split('```json', 1)[-1].split('```', 1)[0] if '```json' in text else text.split('```')[1]
        report = json.loads(text)
    except (OSError, ValueError, IndexError) as err:
        print(json.dumps({'verdict': 'open', 'problems': [f'the report is not JSON: {err}']}))
        return 2
    locked, has_format, interaction_windows = None, False, None
    if args.record:
        with open(args.record, encoding='utf-8') as f:
            record = json.load(f)
        locked = [row.get('phrase') for row in record.get('locked', []) if isinstance(row, dict)]
        has_format = isinstance(record.get('format'), dict)
        if 'interactionWindows' in record:
            interaction_windows = record['interactionWindows'] or {}
    out = read(report, locked, has_format, interaction_windows)
    print(json.dumps(out, indent=1, ensure_ascii=False))
    if out['problems']:
        return 2
    return 0 if out['verdict'] == 'pass' else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
