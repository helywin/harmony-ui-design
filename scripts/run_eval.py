#!/usr/bin/env python3
"""
Iterative evaluation & regression harness for the HarmonyOS 7 UI Design Skill.

Modes:
1. --check-skill [--save-baseline <name>]
   Checks whether SKILL.md + references/ + tokens/ contain every required knowledge
   token & guardrail needed to solve all 12 cross-framework/multi-device eval cases.
   Great for instant regression testing after editing the Skill.

2. --export-prompts <out_dir>
   Exports standalone prompt files (HUI-01.md .. HUI-12.md) + scoring sheet to run
   against any LLM / agent with `.agents/skills/harmony-ui-design` enabled.

3. --score <responses_dir> [--save-baseline <name>]
   Scores agent responses (HUI-01.md .. HUI-12.md) deterministically against required
   design tokens, quantitative guardrails, and forbidden anti-patterns, emitting a
   machine-readable report for iteration tracking.

4. --diff <baseline_a.json> <baseline_b.json>
   Prints per-case score deltas between two skill iteration baselines.

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / ".agents" / "skills" / "harmony-ui-design"
TOKENS_DIR = REPO_ROOT / "tokens"
EVALS_DIR = REPO_ROOT / "evals"
CASES_PATH = EVALS_DIR / "cases.json"
BASELINES_DIR = EVALS_DIR / "baselines"


def load_cases() -> dict[str, Any]:
    return json.loads(CASES_PATH.read_text(encoding="utf-8"))


def normalize_for_match(text: str) -> str:
    # Normalize spaces/dashes/case for resilient token matching (e.g. "32 vp" vs "32vp")
    s = text.lower().replace("–", "-").replace("—", "-")
    s = re.sub(r"\s+", " ", s)
    return s


def token_present(haystack_norm: str, haystack_compact: str, token: str) -> bool:
    t_norm = normalize_for_match(token)
    t_compact = t_norm.replace(" ", "")
    return (t_norm in haystack_norm) or (t_compact in haystack_compact)


def evaluate_corpus_against_case(corpus_text: str, case: dict[str, Any], check_forbidden: bool) -> dict[str, Any]:
    h_norm = normalize_for_match(corpus_text)
    h_compact = h_norm.replace(" ", "")

    req_tokens = case.get("required_knowledge_tokens", [])
    matched = [t for t in req_tokens if token_present(h_norm, h_compact, t)]
    missed = [t for t in req_tokens if t not in matched]

    forbidden_hits: list[str] = []
    if check_forbidden:
        for pat in case.get("forbidden_patterns", []):
            if token_present(h_norm, h_compact, pat):
                forbidden_hits.append(pat)

    coverage = (len(matched) / len(req_tokens)) if req_tokens else 1.0
    score = round(coverage * 100.0, 1)
    if forbidden_hits:
        score = max(0.0, round(score - 25.0 * len(forbidden_hits), 1))

    status = "PASS" if (not missed and not forbidden_hits) else ("WARN" if score >= 80.0 and not forbidden_hits else "FAIL")
    return {
        "id": case["id"],
        "title": case["title"],
        "frameworks": case.get("frameworks", []),
        "devices": case.get("devices", []),
        "score": score,
        "status": status,
        "matched_count": len(matched),
        "total_required": len(req_tokens),
        "missed_tokens": missed,
        "forbidden_hits": forbidden_hits,
    }


def build_skill_corpus() -> str:
    parts = []
    for p in [
        SKILL_DIR / "SKILL.md",
        *sorted((SKILL_DIR / "references").glob("*.md")),
        *sorted(TOKENS_DIR.glob("*.json")),
    ]:
        if p.exists():
            parts.append(p.read_text(encoding="utf-8", errors="ignore"))
    return "\n\n".join(parts)


def run_check_skill(save_name: str | None) -> int:
    suite = load_cases()
    corpus = build_skill_corpus()
    results = [evaluate_corpus_against_case(corpus, c, check_forbidden=False) for c in suite["cases"]]
    avg = round(sum(r["score"] for r in results) / len(results), 2) if results else 0.0

    print("=== Skill Knowledge Coverage Eval (SKILL.md + references/ + tokens/) ===")
    for r in results:
        fw = ",".join(r["frameworks"])
        print(f"  [{r['status']:4s}] {r['id']} ({r['score']:5.1f}%) [{fw}] {r['title']}")
        if r["missed_tokens"]:
            print(f"         Missing tokens: {r['missed_tokens']}")
    print(f"\nOverall Knowledge Coverage Score: {avg:.2f}% ({sum(1 for r in results if r['status'] == 'PASS')}/{len(results)} PASS)")

    if save_name:
        save_report(save_name, "skill-knowledge-coverage", avg, results)

    return 0 if all(r["status"] == "PASS" for r in results) else 1


def export_prompts(out_dir: Path) -> int:
    suite = load_cases()
    out_dir.mkdir(parents=True, exist_ok=True)
    for c in suite["cases"]:
        md = [
            f"# Eval Case {c['id']}: {c['title']}",
            "",
            f"- **Target Frameworks**: {', '.join(c['frameworks'])}",
            f"- **Target Devices**: {', '.join(c['devices'])}",
            f"- **Focus**: {', '.join(c['focus'])}",
            "",
            "## Prompt",
            "",
            c["prompt"],
            "",
            "## Expected Coverage Checklist",
            "",
            *[f"- [ ] `{tok}`" for tok in c["required_knowledge_tokens"]],
            "",
        ]
        (out_dir / f"{c['id']}.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Exported {len(suite['cases'])} eval prompt files to {out_dir}")
    return 0


def run_score_responses(resp_dir: Path, save_name: str | None) -> int:
    suite = load_cases()
    results = []
    for c in suite["cases"]:
        f = resp_dir / f"{c['id']}.md"
        if not f.exists():
            results.append(
                {
                    "id": c["id"],
                    "title": c["title"],
                    "frameworks": c.get("frameworks", []),
                    "devices": c.get("devices", []),
                    "score": 0.0,
                    "status": "MISSING",
                    "matched_count": 0,
                    "total_required": len(c.get("required_knowledge_tokens", [])),
                    "missed_tokens": c.get("required_knowledge_tokens", []),
                    "forbidden_hits": [],
                }
            )
            continue
        res = evaluate_corpus_against_case(f.read_text(encoding="utf-8", errors="ignore"), c, check_forbidden=True)
        results.append(res)

    avg = round(sum(r["score"] for r in results) / len(results), 2) if results else 0.0
    print(f"=== Live Agent Response Eval ({resp_dir}) ===")
    for r in results:
        print(f"  [{r['status']:7s}] {r['id']} ({r['score']:5.1f}%) {r['title']}")
        if r["missed_tokens"]:
            print(f"            Missed: {r['missed_tokens']}")
        if r["forbidden_hits"]:
            print(f"            FORBIDDEN HITS: {r['forbidden_hits']}")
    print(f"\nAverage Score: {avg:.2f}%")

    if save_name:
        save_report(save_name, f"live-responses:{resp_dir.name}", avg, results)
    return 0 if avg >= 85.0 and not any(r["forbidden_hits"] for r in results) else 1


def save_report(name: str, mode: str, avg: float, results: list[dict[str, Any]]) -> None:
    BASELINES_DIR.mkdir(parents=True, exist_ok=True)
    payload = {
        "baseline": name,
        "mode": mode,
        "evaluated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "average_score": avg,
        "pass_count": sum(1 for r in results if r["status"] == "PASS"),
        "total_cases": len(results),
        "results": results,
    }
    out_json = BASELINES_DIR / f"{name}.json"
    out_json.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Saved baseline report -> {out_json.relative_to(REPO_ROOT).as_posix()}")


def run_diff(path_a: Path, path_b: Path) -> int:
    a = json.loads(path_a.read_text(encoding="utf-8"))
    b = json.loads(path_b.read_text(encoding="utf-8"))
    map_a = {r["id"]: r for r in a["results"]}
    map_b = {r["id"]: r for r in b["results"]}

    print(f"=== Baseline Diff: {a['baseline']} ({a['average_score']}%) -> {b['baseline']} ({b['average_score']}%) ===")
    delta_avg = round(b["average_score"] - a["average_score"], 2)
    print(f"Overall Delta: {delta_avg:+.2f}%\n")
    for cid in sorted(set(map_a) | set(map_b)):
        sa = map_a.get(cid, {}).get("score", 0.0)
        sb = map_b.get(cid, {}).get("score", 0.0)
        d = round(sb - sa, 1)
        marker = "IMPROVED" if d > 0 else ("REGRESSED" if d < 0 else "SAME")
        title = map_b.get(cid, map_a.get(cid, {})).get("title", "")
        print(f"  {cid}: {sa:5.1f}% -> {sb:5.1f}% ({d:+5.1f}%) [{marker}] {title}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Iterative evaluation harness for harmony-ui-design skill.")
    parser.add_argument("--check-skill", action="store_true", help="Verify Skill corpus covers all eval cases")
    parser.add_argument("--export-prompts", type=Path, help="Export standalone prompt files to directory")
    parser.add_argument("--score", type=Path, help="Score agent output Markdown files in directory")
    parser.add_argument("--save-baseline", type=str, help="Save report into evals/baselines/<name>.json")
    parser.add_argument("--diff", nargs=2, type=Path, metavar=("BASELINE_A", "BASELINE_B"), help="Compare two baselines")
    args = parser.parse_args()

    if args.diff:
        return run_diff(args.diff[0], args.diff[1])
    if args.export_prompts:
        return export_prompts(args.export_prompts)
    if args.score:
        return run_score_responses(args.score, args.save_baseline)
    return run_check_skill(args.save_baseline)


if __name__ == "__main__":
    raise SystemExit(main())
