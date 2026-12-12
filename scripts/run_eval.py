#!/usr/bin/env python3
"""
Iterative evaluation & regression harness for the HarmonyOS 7 UI Design Skill.

Modes:
1. --list [filters]
   Lists benchmark cases and prints coverage counts by framework, category, tier, and difficulty.

2. --check-skill [filters] [--save-baseline <name>]
   Checks whether SKILL.md + references/ + tokens/ contain every required knowledge
   token & guardrail needed to solve the selected cross-framework/multi-device eval cases.

3. --export-prompts <out_dir> [--blind] [filters]
   Exports prompt files (HUI-01.md ..) with checklists for reviewers.
   Use --blind to export only the original requests for the model.

4. --score <responses_dir> [filters] [--save-baseline <name>]
   Scores agent responses deterministically against required design tokens, quantitative
   guardrails, and forbidden anti-patterns, emitting a machine-readable report.

5. --diff <baseline_a.json> <baseline_b.json>
   Prints per-case score deltas between two skill iteration baselines.

Filters (combinable):
   --framework React,Flutter   Filter by target UI framework(s)
   --category immersive-light  Filter by benchmark category
   --tier core|extended        Filter by benchmark tier
   --difficulty adversarial    Filter by difficulty (standard|advanced|adversarial)
   --ids HUI-01,HUI-14         Filter by explicit case IDs

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
from collections import Counter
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


def parse_csv_set(values: list[str] | None) -> set[str]:
    if not values:
        return set()
    out: set[str] = set()
    for item in values:
        for part in item.split(","):
            s = part.strip()
            if s:
                out.add(s)
    return out


def filter_cases(
    cases: list[dict[str, Any]],
    frameworks: set[str] | None = None,
    categories: set[str] | None = None,
    tiers: set[str] | None = None,
    difficulties: set[str] | None = None,
    ids: set[str] | None = None,
) -> list[dict[str, Any]]:
    fw_lower = {f.lower() for f in (frameworks or set())}
    cat_lower = {c.lower() for c in (categories or set())}
    tier_lower = {t.lower() for t in (tiers or set())}
    diff_lower = {d.lower() for d in (difficulties or set())}
    id_upper = {i.upper() for i in (ids or set())}

    selected = []
    for c in cases:
        if id_upper and c.get("id", "").upper() not in id_upper:
            continue
        if fw_lower:
            case_fws = {f.lower() for f in c.get("frameworks", [])}
            if not (case_fws & fw_lower):
                continue
        if cat_lower and c.get("category", "").lower() not in cat_lower:
            continue
        if tier_lower and c.get("tier", "core").lower() not in tier_lower:
            continue
        if diff_lower and c.get("difficulty", "standard").lower() not in diff_lower:
            continue
        selected.append(c)
    return selected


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
        "category": case.get("category", "general"),
        "tier": case.get("tier", "core"),
        "difficulty": case.get("difficulty", "standard"),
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


def run_list_cases(cases: list[dict[str, Any]]) -> int:
    print(f"=== HarmonyOS 7 UI Benchmark Catalog ({len(cases)} cases) ===")
    fw_counts: Counter[str] = Counter()
    cat_counts: Counter[str] = Counter()
    tier_counts: Counter[str] = Counter()
    diff_counts: Counter[str] = Counter()
    for c in cases:
        for fw in c.get("frameworks", []):
            fw_counts[fw] += 1
        cat_counts[c.get("category", "general")] += 1
        tier_counts[c.get("tier", "core")] += 1
        diff_counts[c.get("difficulty", "standard")] += 1
        fws = ",".join(c.get("frameworks", []))
        print(
            f"  {c['id']} [{c.get('tier', 'core'):8s} | {c.get('difficulty', 'standard'):11s} | "
            f"{c.get('category', 'general'):20s}] ({fws}) {c['title']}"
        )
    print("\nSummary Breakdown:")
    print("  Frameworks :", dict(sorted(fw_counts.items())))
    print("  Categories :", dict(sorted(cat_counts.items())))
    print("  Tiers      :", dict(sorted(tier_counts.items())))
    print("  Difficulty :", dict(sorted(diff_counts.items())))
    return 0


def run_check_skill(save_name: str | None, selected_cases: list[dict[str, Any]] | None = None) -> int:
    suite = load_cases()
    cases = selected_cases if selected_cases is not None else suite["cases"]
    corpus = build_skill_corpus()
    results = [evaluate_corpus_against_case(corpus, c, check_forbidden=False) for c in cases]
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


def export_prompts(
    out_dir: Path, selected_cases: list[dict[str, Any]] | None = None, *, blind: bool = False
) -> int:
    cases = selected_cases if selected_cases is not None else load_cases()["cases"]
    out_dir.mkdir(parents=True, exist_ok=True)
    for c in cases:
        output = out_dir / f"{c['id']}.md"
        if blind:
            output.write_text(c["prompt"].strip() + "\n", encoding="utf-8")
            continue
        md = [
            f"# Eval Case {c['id']}: {c['title']}",
            "",
            f"- **Category**: `{c.get('category', 'general')}` · **Tier**: `{c.get('tier', 'core')}` · **Difficulty**: `{c.get('difficulty', 'standard')}`",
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
        visual_checks = c.get("visual_checks", [])
        if visual_checks:
            md.extend(
                [
                    "## Visual & Interactive Verification Checks (For Live UI Prototypes)",
                    "",
                    "Reuse matching checked-in images from `evals/assets/images/`. See `evals/assets/README.md` for their intended uses and provenance.",
                    "",
                    "For each applicable check, record the entry point, input and state, expected and observed results, and a screenshot or trace. Use the L2/L3 verdicts in `evals/rubric.md`.",
                    "",
                    *[f"- [ ] {chk}" for chk in visual_checks],
                    "",
                ]
            )
        output.write_text("\n".join(md), encoding="utf-8")
    print(f"Exported {len(cases)} eval prompt files to {out_dir}")
    return 0


def run_score_responses(resp_dir: Path, save_name: str | None, selected_cases: list[dict[str, Any]] | None = None) -> int:
    suite = load_cases()
    cases = selected_cases if selected_cases is not None else suite["cases"]
    results = []
    for c in cases:
        f = resp_dir / f"{c['id']}.md"
        answer = f.read_text(encoding="utf-8", errors="ignore") if f.is_file() else ""
        if not answer.strip():
            results.append(
                {
                    "id": c["id"],
                    "title": c["title"],
                    "category": c.get("category", "general"),
                    "tier": c.get("tier", "core"),
                    "difficulty": c.get("difficulty", "standard"),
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
        res = evaluate_corpus_against_case(answer, c, check_forbidden=True)
        results.append(res)

    avg = round(sum(r["score"] for r in results) / len(results), 2) if results else 0.0
    print(f"=== Live Agent Response Eval ({resp_dir}) ===")
    for r in results:
        print(f"  [{r['status']:7s}] {r['id']} ({r['score']:5.1f}%) {r['title']}")
        if r["missed_tokens"]:
            print(f"            Missed: {r['missed_tokens']}")
        if r["forbidden_hits"]:
            print(f"            FORBIDDEN HITS: {r['forbidden_hits']}")
    missing = sum(r["status"] == "MISSING" for r in results)
    print(f"\nResponses: {len(results) - missing}/{len(results)} · Average Score: {avg:.2f}%")

    if save_name:
        save_report(save_name, f"live-responses:{resp_dir.name}", avg, results)
    return 0 if not missing and avg >= 85.0 and not any(r["forbidden_hits"] for r in results) else 1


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
    common = sorted(map_a.keys() & map_b.keys())
    if len(common) == len(map_a) == len(map_b) and common:
        delta_avg = b["average_score"] - a["average_score"]
        print(f"Overall Delta: {delta_avg:+.2f}%\n")
    elif common:
        delta_avg = sum(map_b[c]["score"] - map_a[c]["score"] for c in common) / len(common)
        print(f"Matched Case Delta ({len(common)} cases): {delta_avg:+.2f}%\n")
    else:
        print("No common cases. Score delta unavailable.\n")
    for cid in sorted(map_a.keys() | map_b.keys()):
        if cid not in map_a:
            print(f"  {cid}: [ADDED] {map_b[cid].get('title', '')}")
            continue
        if cid not in map_b:
            print(f"  {cid}: [REMOVED] {map_a[cid].get('title', '')}")
            continue
        sa = map_a[cid]["score"]
        sb = map_b[cid]["score"]
        d = round(sb - sa, 1)
        marker = "IMPROVED" if d > 0 else ("REGRESSED" if d < 0 else "SAME")
        title = map_b[cid].get("title", "")
        print(f"  {cid}: {sa:5.1f}% -> {sb:5.1f}% ({d:+5.1f}%) [{marker}] {title}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Iterative evaluation harness for harmony-ui-design skill.")
    parser.add_argument("--list", action="store_true", help="List benchmark cases and coverage breakdown")
    parser.add_argument("--check-skill", action="store_true", help="Verify Skill corpus covers selected eval cases")
    parser.add_argument("--export-prompts", type=Path, help="Export standalone prompt files to directory")
    parser.add_argument("--blind", action="store_true", help="Export only the original requests, without checklists")
    parser.add_argument("--score", type=Path, help="Score agent output Markdown files in directory")
    parser.add_argument("--save-baseline", type=str, help="Save report into evals/baselines/<name>.json")
    parser.add_argument("--diff", nargs=2, type=Path, metavar=("BASELINE_A", "BASELINE_B"), help="Compare two baselines")
    parser.add_argument("--framework", action="append", help="Filter by framework(s), comma-separated or repeatable")
    parser.add_argument("--category", action="append", help="Filter by benchmark category")
    parser.add_argument("--tier", action="append", help="Filter by tier (core|extended)")
    parser.add_argument("--difficulty", action="append", help="Filter by difficulty (standard|advanced|adversarial)")
    parser.add_argument("--ids", action="append", help="Filter by explicit case IDs (e.g. HUI-01,HUI-14)")
    args = parser.parse_args()
    if args.blind and not args.export_prompts:
        parser.error("--blind requires --export-prompts")

    if args.diff:
        return run_diff(args.diff[0], args.diff[1])

    suite = load_cases()
    selected = filter_cases(
        suite["cases"],
        frameworks=parse_csv_set(args.framework),
        categories=parse_csv_set(args.category),
        tiers=parse_csv_set(args.tier),
        difficulties=parse_csv_set(args.difficulty),
        ids=parse_csv_set(args.ids),
    )
    if not selected:
        print("ERROR: No benchmark cases matched the specified filters.", file=sys.stderr)
        return 1

    if args.list:
        return run_list_cases(selected)
    if args.export_prompts:
        return export_prompts(args.export_prompts, selected, blind=args.blind)
    if args.score:
        return run_score_responses(args.score, args.save_baseline, selected)
    return run_check_skill(args.save_baseline, selected)


if __name__ == "__main__":
    raise SystemExit(main())
