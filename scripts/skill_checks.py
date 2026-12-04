#!/usr/bin/env python3
"""
Skill checks: run the compliance check and the security scan on the skills a
change touches, and render their results for a terminal, a CI job summary and
one pull-request comment.

The checks themselves live in check-skill-compliance.py and scan-skill.py; this
file only picks the targets and reports. It imports both, so each skill is
read once.

Usage:
    python3 scripts/skill_checks.py                       # both checks, every skill
    python3 scripts/skill_checks.py security --base main  # skills changed since main
    python3 scripts/skill_checks.py compliance --json out/compliance.json
    python3 scripts/skill_checks.py comment out/ --run-url URL > comment.md

Scope: with --base (and --head, default HEAD) only skills with a changed file
under skills/<name>/ are checked; without it, every skill is.

Exit codes:
    0  passed (warnings and advisories never fail)
    1  a compliance error or a blocked security finding
    2  usage error

Standard library only.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
import pathlib
import subprocess
import sys
from typing import Any

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
MARKER = "<!-- skill-checks -->"
# Comments the old per-check workflows left; the report job takes them over.
LEGACY_MARKERS = ("gen-ai-skills Security Scan Results", "Skill Compliance Check Failed")


def _load(name: str, filename: str):
    spec = importlib.util.spec_from_file_location(name, REPO_ROOT / "scripts" / filename)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    sys.modules[name] = module  # dataclasses resolve their module by name
    spec.loader.exec_module(module)
    return module


# ─── Targets ─────────────────────────────────────────────────────────────────


def changed_skills(base: str, head: str = "HEAD") -> list[pathlib.Path]:
    """SKILL.md of every skill with a changed file between base and head (merge base)."""
    out = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=d", f"{base}...{head}", "--", "skills/"],
        cwd=REPO_ROOT, capture_output=True, text=True, check=True,
    ).stdout
    names = sorted({p.split("/")[1] for p in out.splitlines() if p.count("/") >= 2})
    return [SKILLS_DIR / n / "SKILL.md" for n in names if (SKILLS_DIR / n / "SKILL.md").is_file()]


def all_skills() -> list[pathlib.Path]:
    return sorted(SKILLS_DIR.glob("*/SKILL.md"))


def rel(path: pathlib.Path) -> str:
    try:
        return str(path.resolve().relative_to(REPO_ROOT))
    except ValueError:
        return str(path)


def skill_name(file: str) -> str:
    parts = pathlib.PurePosixPath(file).parts
    return parts[-2] if len(parts) >= 2 else file


# ─── Checks ──────────────────────────────────────────────────────────────────


def run_compliance(targets: list[pathlib.Path], scope: str) -> dict[str, Any]:
    checker = _load("check_skill_compliance", "check-skill-compliance.py")
    skills = []
    for t in targets:
        r = checker.check_skill(t)
        skills.append({"skill": skill_name(rel(t)), "file": rel(t), "errors": list(r.errors), "warnings": list(r.warnings)})
    failed = sum(1 for s in skills if s["errors"])
    return {
        "check": "compliance", "scope": scope, "checked": len(skills), "failed": failed,
        "warnings": sum(len(s["warnings"]) for s in skills),
        "passed": failed == 0, "skills": skills,
    }


def run_security(targets: list[pathlib.Path], scope: str) -> dict[str, Any]:
    scanner = _load("scan_skill", "scan-skill.py")
    skills = []
    for t in targets:
        r = scanner.scan_content(t.read_text(encoding="utf-8"), rel(t))
        findings = [
            {"severity": f.severity.value, "rule": f.rule_id, "message": f.message, "line": f.line_number}
            for f in r.findings if f.severity.value != "info"
        ]
        skills.append({"skill": skill_name(rel(t)), "file": rel(t), "status": r.status, "findings": findings})
    counts = {s: sum(1 for x in skills if x["status"] == s) for s in ("verified", "advisory", "warning", "blocked")}
    return {
        "check": "security", "scope": scope, "checked": len(skills), **counts,
        "passed": counts["blocked"] == 0, "skills": skills,
    }


# ─── Rendering ───────────────────────────────────────────────────────────────


def _cell(text: Any) -> str:
    return str(text).replace("|", "\\|").replace("\n", " ")


def _scope_note(result: dict[str, Any]) -> str:
    n = result["checked"]
    noun = "skill" if n == 1 else "skills"
    return f"{n} {noun}" + (" changed" if result["scope"] == "changed" else "")


def compliance_verdict(r: dict[str, Any]) -> str:
    if r["checked"] == 0:
        return "➖ No skills changed"
    if r["failed"]:
        return f"❌ {r['failed']} of {_scope_note(r)} {'fails' if r['failed'] == 1 else 'fail'}"
    extra = f", {r['warnings']} {'warning' if r['warnings'] == 1 else 'warnings'}" if r["warnings"] else ""
    return f"✅ Passed · {_scope_note(r)}{extra}"


def security_verdict(r: dict[str, Any]) -> str:
    if r["checked"] == 0:
        return "➖ No skills changed"
    if r["blocked"]:
        return f"❌ {r['blocked']} blocked · {_scope_note(r)}"
    if r["warning"]:
        return f"⚠️ {r['warning']} to review · {_scope_note(r)}"
    extra = f", {r['advisory']} with reviewed APIs" if r["advisory"] else ""
    return f"✅ No findings · {_scope_note(r)}{extra}"


def compliance_rows(r: dict[str, Any], include_warnings: bool) -> list[str]:
    rows = []
    for s in r["skills"]:
        for e in s["errors"]:
            rows.append(f"| `{s['skill']}` | ❌ error | {_cell(e)} |")
        if include_warnings:
            for w in s["warnings"]:
                rows.append(f"| `{s['skill']}` | ⚠️ warning | {_cell(w)} |")
    return rows


def security_rows(r: dict[str, Any], include_advisory: bool) -> list[str]:
    icon = {"critical": "❌ critical", "warning": "⚠️ warning", "advisory": "ℹ️ advisory"}
    rows = []
    for s in r["skills"]:
        for f in s["findings"]:
            if f["severity"] == "advisory" and not include_advisory:
                continue
            line = f["line"] if f["line"] else "–"
            rows.append(f"| `{s['skill']}` | {icon.get(f['severity'], f['severity'])} | `{f['rule']}` {_cell(f['message'])} | {line} |")
    return rows


def summary_markdown(r: dict[str, Any]) -> str:
    """One check's section for the CI job summary: verdict, then only what needs a look."""
    if r["check"] == "compliance":
        lines = ["### Agent Skills compliance", "", compliance_verdict(r)]
        rows = compliance_rows(r, include_warnings=True)
        if rows:
            lines += ["", "| Skill | Level | Finding |", "|---|---|---|", *rows]
        if r["failed"]:
            lines += ["", "Run it locally: `python3 scripts/skill_checks.py compliance`. The rules are in [CONTRIBUTING.md](../CONTRIBUTING.md)."]
    else:
        lines = ["### Security scan", "", security_verdict(r)]
        rows = security_rows(r, include_advisory=True)
        if rows:
            lines += ["", "| Skill | Level | Finding | Line |", "|---|---|---|---|", *rows]
        if not r["passed"]:
            lines += ["", "Run it locally: `python3 scripts/skill_checks.py security`."]
    return "\n".join(lines) + "\n"


def needs_comment(compliance: dict[str, Any] | None, security: dict[str, Any] | None) -> bool:
    """Comment only when someone has to act: a compliance error, or a security warning or block."""
    return bool(
        (compliance and compliance["failed"])
        or (security and (security["blocked"] or security["warning"]))
    )


def comment_markdown(compliance: dict[str, Any] | None, security: dict[str, Any] | None, run_url: str = "") -> str:
    run_link = f" · [Details]({run_url})" if run_url else ""
    if not needs_comment(compliance, security):
        return f"{MARKER}\n**Skill checks** ✅ All clear. The findings from an earlier run are fixed{run_link}.\n"

    failing = bool((compliance and compliance["failed"]) or (security and security["blocked"]))
    title = "❌ Changes needed before merge" if failing else "⚠️ Please review before merge"
    lines = [MARKER, f"### Skill checks: {title}", "", "| Check | Result |", "|---|---|"]
    if compliance:
        lines.append(f"| Agent Skills compliance | {compliance_verdict(compliance)} |")
    if security:
        lines.append(f"| Security scan | {security_verdict(security)} |")

    rows = (compliance_rows(compliance, include_warnings=False) if compliance else [])
    sec_rows = security_rows(security, include_advisory=False) if security else []
    if rows or sec_rows:
        lines += ["", "<details open><summary><b>Findings</b></summary>", ""]
        if rows:
            lines += ["| Skill | Level | Finding |", "|---|---|---|", *rows, ""]
        if sec_rows:
            lines += ["| Skill | Level | Finding | Line |", "|---|---|---|---|", *sec_rows, ""]
        lines += ["</details>"]
    lines += ["", f"<sub>Run them locally with `python3 scripts/skill_checks.py`{run_link}</sub>"]
    return "\n".join(lines) + "\n"


def terminal_text(r: dict[str, Any]) -> str:
    verdict = compliance_verdict(r) if r["check"] == "compliance" else security_verdict(r)
    out = [f"{'Compliance' if r['check'] == 'compliance' else 'Security'}: {verdict}"]
    for s in r["skills"]:
        items = (
            [f"error   {e}" for e in s["errors"]] + [f"warning {w}" for w in s["warnings"]]
            if r["check"] == "compliance"
            else [f"{f['severity']:<8} [{f['rule']}] {f['message']}" + (f" (line {f['line']})" if f["line"] else "") for f in s["findings"]]
        )
        if items:
            out.append(f"  {s['skill']}")
            out += [f"      {i}" for i in items]
    return "\n".join(out)


# ─── CLI ─────────────────────────────────────────────────────────────────────


def _targets(args: argparse.Namespace) -> tuple[list[pathlib.Path], str]:
    if args.base:
        return changed_skills(args.base, args.head), "changed"
    return all_skills(), "all"


def _emit(result: dict[str, Any], args: argparse.Namespace) -> None:
    print(terminal_text(result))
    if args.json:
        path = pathlib.Path(args.json)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write(summary_markdown(result) + "\n")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="cmd")
    for name in ("compliance", "security", "all"):
        p = sub.add_parser(name, help=f"run the {name} check" if name != "all" else "run both checks")
        p.add_argument("--base", help="check only skills changed since this ref (merge base)")
        p.add_argument("--head", default="HEAD", help="the head ref for --base (default HEAD)")
        p.add_argument("--json", help="also write the result as JSON to this path")
    c = sub.add_parser("comment", help="render the pull-request comment from a folder of JSON results")
    c.add_argument("results", help="folder holding compliance.json and/or security.json")
    c.add_argument("--run-url", default="", help="link to the CI run")
    args = parser.parse_args(argv)

    if args.cmd == "comment":
        folder = pathlib.Path(args.results)
        loaded = {}
        for name in ("compliance", "security"):
            matches = sorted(folder.rglob(f"{name}.json"))
            loaded[name] = json.loads(matches[0].read_text(encoding="utf-8")) if matches else None
        if not any(loaded.values()):
            print("error: no results found", file=sys.stderr)
            return 2
        sys.stdout.write(comment_markdown(loaded["compliance"], loaded["security"], args.run_url))
        return 0

    cmd = args.cmd or "all"
    if args.cmd is None:
        args = parser.parse_args(["all", *(argv or [])])
    try:
        targets, scope = _targets(args)
    except subprocess.CalledProcessError as e:
        print(f"error: git diff failed: {e.stderr.strip()}", file=sys.stderr)
        return 2

    ok = True
    for check in (("compliance", "security") if cmd == "all" else (cmd,)):
        result = run_compliance(targets, scope) if check == "compliance" else run_security(targets, scope)
        if cmd == "all":
            json_path = args.json
            args.json = str(pathlib.Path(json_path) / f"{check}.json") if json_path else None
            _emit(result, args)
            args.json = json_path
        else:
            _emit(result, args)
        ok = ok and result["passed"]
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
