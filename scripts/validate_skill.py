#!/usr/bin/env python3
"""
Automated integrity & compliance validator for the harmony-ui-design skill repository.

Checks:
1. Skill frontmatter & progressive-disclosure budget (.agents/skills/harmony-ui-design/SKILL.md)
2. Zero broken relative Markdown links across Skill, references, tokens, resources, evals, README
3. Official Huawei docs archive completeness (168 UX guides + 29 Immersive Light/HDS specs, 0 missing)
4. Core official design resources integrity (HarmonyOS Sans, HarmonyOS Symbol, Brand icons)
5. Design tokens & Immersive Light JSON spec schema + official value assertions
6. Repository purity: zero framework-specific demo implementation files (.tsx/.jsx/.dart/.kt/.ets)
7. Evaluation suite coverage across React, KMP, KuiklyUI, ArkTS, Flutter

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_DIR = REPO_ROOT / ".agents" / "skills" / "harmony-ui-design"
SKILL_MD = SKILL_DIR / "SKILL.md"

LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#\s]+)(?:#[^)\s]*)?\)")
FORBIDDEN_CODE_EXTS = {".tsx", ".jsx", ".dart", ".kt", ".kts", ".ets", ".swift", ".vue"}
REQUIRED_FRAMEWORKS = {"React", "KMP", "KuiklyUI", "ArkTS", "Flutter"}


class ValidationReport:
    def __init__(self) -> None:
        self.passed: list[str] = []
        self.warnings: list[str] = []
        self.errors: list[str] = []

    def ok(self, msg: str) -> None:
        self.passed.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)

    def fail(self, msg: str) -> None:
        self.errors.append(msg)


def check_skill_frontmatter(rep: ValidationReport) -> None:
    if not SKILL_MD.exists():
        rep.fail(f"Missing main skill file: {SKILL_MD}")
        return
    text = SKILL_MD.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not text.startswith("---\n"):
        rep.fail("SKILL.md must start with YAML frontmatter '---'")
        return
    end_idx = text.find("\n---\n", 4)
    if end_idx == -1:
        rep.fail("SKILL.md YAML frontmatter is not closed")
        return
    fm = text[4:end_idx]
    if not re.search(r"^name:\s*harmony-ui-design\s*$", fm, re.M):
        rep.fail("SKILL.md frontmatter must declare 'name: harmony-ui-design'")
    if not re.search(r"^description:", fm, re.M):
        rep.fail("SKILL.md frontmatter missing 'description'")
    if len(lines) > 250:
        rep.warn(f"SKILL.md is {len(lines)} lines (>250); consider tightening progressive disclosure")
    else:
        rep.ok(f"SKILL.md frontmatter valid & concise ({len(lines)} lines, {len(text.encode('utf-8'))} bytes)")

    expected_refs = [
        "philosophy.md",
        "visual-foundations.md",
        "immersive-light.md",
        "components.md",
        "layout-and-devices.md",
        "motion-and-hmi.md",
        "system-features.md",
        "cross-framework-bridge.md",
        "ux-audit-rubric.md",
    ]
    missing_refs = [r for r in expected_refs if not (SKILL_DIR / "references" / r).exists()]
    if missing_refs:
        rep.fail(f"Missing skill reference files: {missing_refs}")
    else:
        rep.ok(f"All {len(expected_refs)} curated skill reference files exist")


def check_markdown_links(rep: ValidationReport) -> None:
    targets = [
        REPO_ROOT / "README.md",
        REPO_ROOT / "README.en.md",
        REPO_ROOT / "tokens" / "README.md",
        REPO_ROOT / "resources" / "README.md",
        REPO_ROOT / "evals" / "README.md",
        REPO_ROOT / "evals" / "assets" / "README.md",
        REPO_ROOT / "evals" / "rubric.md",
        SKILL_MD,
        *sorted((SKILL_DIR / "references").glob("*.md")),
    ]
    broken: list[str] = []
    checked = 0
    for md in targets:
        if not md.exists():
            broken.append(f"Missing expected doc: {md.relative_to(REPO_ROOT)}")
            continue
        content = md.read_text(encoding="utf-8", errors="ignore")
        for m in LINK_RE.finditer(content):
            href = m.group(1).strip()
            if not href or href.startswith(("http://", "https://", "mailto:", "file://")):
                continue
            checked += 1
            resolved = (md.parent / href).resolve()
            if not resolved.exists():
                broken.append(f"{md.relative_to(REPO_ROOT).as_posix()} -> {href}")
    if broken:
        rep.fail(f"Broken relative Markdown links ({len(broken)}): " + "; ".join(broken[:10]))
    else:
        rep.ok(f"Zero broken relative Markdown links ({checked} links verified)")


def check_docs_archive(rep: ValidationReport) -> None:
    mpath = REPO_ROOT / "docs" / "manifest.json"
    if not mpath.exists():
        rep.fail("Missing docs/manifest.json")
        return
    m = json.loads(mpath.read_text(encoding="utf-8"))
    counts = m.get("counts", {})
    if counts.get("missing", 1) != 0:
        rep.fail(f"docs/manifest.json reports missing docs: {counts}")
    if counts.get("design_guides", 0) < 168:
        rep.fail(f"Expected >=168 UX design guides, found {counts.get('design_guides')}")
    if counts.get("immersive_light_specs", 0) < 29:
        rep.fail(f"Expected >=29 Immersive Light/HDS/API specs, found {counts.get('immersive_light_specs')}")

    missing_files = []
    for rec in m.get("design_guides", []) + m.get("immersive_light_specs", []):
        p = REPO_ROOT / rec["relative_path"]
        if not p.exists() or p.stat().st_size < 50:
            missing_files.append(rec["relative_path"])
    if missing_files:
        rep.fail(f"{len(missing_files)} archived doc files missing/empty: {missing_files[:5]}")
    else:
        rep.ok(
            f"Official docs archive complete: {counts.get('design_guides')} UX guides + "
            f"{counts.get('immersive_light_specs')} Immersive Light/HDS specs (0 missing)"
        )

    # Verify the two anchor official docs specifically requested
    for oid_file in [
        "docs/design-guides/01-general-foundations/design-concepts.md",
        "docs/design-guides/01-general-foundations/visual-style/immersivelight.md",
    ]:
        p = REPO_ROOT / oid_file
        if not p.exists() or len(p.read_text(encoding="utf-8")) < 500:
            rep.fail(f"Core anchor official doc invalid: {oid_file}")


def check_resources_archive(rep: ValidationReport) -> None:
    mpath = REPO_ROOT / "resources" / "manifest.json"
    if not mpath.exists():
        rep.fail("Missing resources/manifest.json")
        return
    m = json.loads(mpath.read_text(encoding="utf-8"))
    required_files = [
        "resources/symbols/HMSymbol.ttf",
        "resources/symbols/name_map_new.json",
        "resources/symbols/layer_config.json",
        "resources/symbols/symbols-summary.json",
        "resources/fonts/harmonyos-sans/HarmonyOS_Sans.ttf",
        "resources/fonts/harmonyos-sans/HarmonyOS_Sans_SC.ttf",
    ]
    missing = [f for f in required_files if not (REPO_ROOT / f).exists() or (REPO_ROOT / f).stat().st_size == 0]
    if missing:
        rep.fail(f"Missing core design resource files: {missing}")
    else:
        rep.ok(
            f"Core official resources archived ({m.get('archived_core_packages')} core packs + "
            f"HarmonyOS Symbol [{m.get('harmonyos_symbol', {}).get('symbol_count')} symbols] + "
            f"{m.get('total_packages')} official packs indexed in manifest)"
        )


def check_tokens(rep: ValidationReport) -> None:
    tpath = REPO_ROOT / "tokens" / "harmonyos-7.tokens.json"
    ipath = REPO_ROOT / "tokens" / "immersive-light.spec.json"
    if not tpath.exists() or not ipath.exists():
        rep.fail("Missing token spec files under tokens/")
        return
    t = json.loads(tpath.read_text(encoding="utf-8"))
    im = json.loads(ipath.read_text(encoding="utf-8"))

    # Assert critical official values
    assert_checks = [
        (t["color"]["semantic"]["brand"]["light"] == "#0A59F7", "brand.light != #0A59F7"),
        (t["color"]["semantic"]["brand"]["dark"] == "#317AF7", "brand.dark != #317AF7"),
        (t["color"]["background"]["background_secondary"]["light"] == "#F1F3F5", "snow gray != #F1F3F5"),
        (t["color"]["contrast_guardrails"]["dark_mode_text_glare_ceiling"] == 17.6, "dark glare ceiling != 17.6"),
        (len(t["typography"]["scale"]) == 15, "typography scale must have 15 official tiers"),
        (t["layout"]["component_width_ceilings_vp"]["overlay_max_width"] == 400, "overlay max != 400vp"),
        (t["layout"]["component_width_ceilings_vp"]["button_and_segment_max_width"] == 448, "button max != 448vp"),
        (t["layout"]["component_width_ceilings_vp"]["bindsheet_centered_width"] == 480, "bindsheet != 480vp"),
        (
            set(im["material_thickness_tiers"].keys())
            == {"ULTRA_THIN", "THIN", "REGULAR", "THICK", "ULTRA_THICK"},
            "Immersive Light must define all 5 official thickness tiers",
        ),
        (
            set(im["user_intensity_tiers"].keys()) == {"STRONG", "BALANCED", "WEAK"},
            "Immersive Light must define all 3 user intensity tiers",
        ),
        (
            set(im["compute_material_levels"].keys()) == {"EXQUISITE", "GENTLE", "SMOOTH"},
            "Immersive Light must define all 3 compute material levels",
        ),
        (
            im.get("official_shader_math", {}).get("official_immersive_shadow", {}).get("blur_radius_vp") == 26,
            "Immersive Light must declare official Rosen shadow blur_radius_vp == 26",
        ),
        (
            "apple_liquid_glass_differentiation" in im or "aesthetic_positioning_vs_apple_liquid_glass" in im,
            "Immersive Light spec must explicitly differentiate HarmonyOS 7 from Apple Liquid Glass",
        ),
        (
            "source_of_truth_priority" in im,
            "Immersive Light spec must declare source_of_truth_priority",
        ),
    ]
    failed = [msg for cond, msg in assert_checks if not cond]

    # Check the displayed blur values and Web calibration in their own table columns.
    im_md_path = SKILL_DIR / "references" / "immersive-light.md"
    if im_md_path.exists():
        im_md_lines = im_md_path.read_text(encoding="utf-8").splitlines()
        for tier in ["ULTRA_THIN", "THIN", "REGULAR", "THICK", "ULTRA_THICK"]:
            thickness = im["material_thickness_tiers"][tier]
            row = next((ln for ln in im_md_lines if f"**`{tier}`**" in ln and ln.strip().startswith("|")), "")
            cells = [cell.strip() for cell in row.strip().strip("|").split("|")]
            if len(cells) != 6:
                failed.append(f"references/immersive-light.md missing a complete table row for {tier}")
                continue

            rosen = thickness["rosen_grounded_params"]
            blur_values = " / ".join(
                str(rosen[mode]["blur_vp"]["bg"]) for mode in ("strong_T3", "balanced_T4", "weak_T5")
            )
            native_edge = rosen["balanced_T4"]["blur_vp"]["edge"]
            expected_rosen = (f"`{blur_values} vp`", f"均衡边缘 `{native_edge} vp`")
            for value in expected_rosen:
                if value not in cells[2]:
                    failed.append(f"{tier} Rosen blur table drifted (expected {value})")

            web = thickness["cross_engine_balanced_reference"]
            expected_web = [
                f"`blur {web['blur_radius_vp']}px`",
                f"`saturate {web['backdrop_saturate']:g}`",
                f"亮提 `{web['backdrop_brightness_light']:.2f}`",
                f"`{web['luminous_veil_light'].replace(' ', '')}`",
                f"`{web['luminous_veil_dark'].replace(' ', '')}`",
            ]
            if "edge_blur_radius_vp" in web:
                expected_web.append(f"边缘缓冲 `{web['edge_blur_radius_vp']} px`")
            for value in expected_web:
                if value not in cells[5]:
                    failed.append(f"{tier} Web material table drifted (expected {value})")

    if failed:
        rep.fail("Token assertions failed: " + "; ".join(failed))
    else:
        rep.ok("Token assertions and displayed Rosen blur and Web calibration checks passed")


def check_repo_purity(rep: ValidationReport) -> None:
    """Enforce user constraint: repo must NOT ship language-specific UI implementation examples."""
    offending_files: list[str] = []
    for p in REPO_ROOT.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(REPO_ROOT).as_posix()
        if rel.startswith((".git/", "docs/", "resources/")):
            continue
        if p.suffix.lower() in FORBIDDEN_CODE_EXTS:
            offending_files.append(rel)

    # Also ensure SKILL.md and references/ do not embed framework demo code blocks
    code_fence_re = re.compile(r"```(?:tsx|jsx|typescript|ts|dart|kotlin|kt|arkts|ets|swift|html|css)\b", re.I)
    offending_fences: list[str] = []
    for md in [SKILL_MD, *sorted((SKILL_DIR / "references").glob("*.md"))]:
        if md.exists():
            if code_fence_re.search(md.read_text(encoding="utf-8")):
                offending_fences.append(md.relative_to(REPO_ROOT).as_posix())

    if offending_files or offending_fences:
        rep.fail(
            f"Repo purity violation (language-specific implementation examples found): "
            f"files={offending_files}, code_fences={offending_fences}"
        )
    else:
        rep.ok("Repo purity verified: zero language-specific demo files or framework code blocks in Skill")


def check_eval_suite(rep: ValidationReport) -> None:
    cpath = REPO_ROOT / "evals" / "cases.json"
    if not cpath.exists():
        rep.fail("Missing evals/cases.json")
        return
    data = json.loads(cpath.read_text(encoding="utf-8"))
    cases = data.get("cases", [])
    fw_counts: dict[str, int] = {fw: 0 for fw in REQUIRED_FRAMEWORKS}
    seen_ids: set[str] = set()
    dup_ids: list[str] = []
    missing_visual: list[str] = []
    for c in cases:
        cid = c.get("id", "")
        if cid in seen_ids:
            dup_ids.append(cid)
        seen_ids.add(cid)
        for fw in c.get("frameworks", []):
            if fw in fw_counts:
                fw_counts[fw] += 1
        if not c.get("visual_checks"):
            missing_visual.append(cid)
    missing_fw = [fw for fw, cnt in fw_counts.items() if cnt == 0]
    low_fw = {fw: cnt for fw, cnt in fw_counts.items() if cnt < 10}
    if dup_ids:
        rep.fail(f"Duplicate eval case IDs: {dup_ids}")
    elif missing_fw:
        rep.fail(f"Eval cases missing required frameworks: {sorted(missing_fw)}")
    elif len(cases) < 30:
        rep.warn(f"Only {len(cases)} eval cases defined; recommend >=30")
    elif low_fw:
        rep.warn(f"Some frameworks have <10 bench cases: {low_fw}")
    elif missing_visual:
        rep.warn(f"Cases missing visual_checks: {missing_visual[:5]}")
    else:
        summary_fw = ", ".join(f"{fw}:{cnt}" for fw, cnt in sorted(fw_counts.items()))
        rep.ok(f"Eval benchmark valid: {len(cases)} cases with visual_checks ({summary_fw})")


def main() -> int:
    rep = ValidationReport()
    check_skill_frontmatter(rep)
    check_markdown_links(rep)
    check_docs_archive(rep)
    check_resources_archive(rep)
    check_tokens(rep)
    check_repo_purity(rep)
    check_eval_suite(rep)

    print("=== HarmonyOS 7 UI Design Skill Validation ===")
    for msg in rep.passed:
        print(f"  [PASS] {msg}")
    for msg in rep.warnings:
        print(f"  [WARN] {msg}")
    for msg in rep.errors:
        print(f"  [FAIL] {msg}")

    print(f"\nSummary: {len(rep.passed)} passed, {len(rep.warnings)} warnings, {len(rep.errors)} failed.")
    return 1 if rep.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
