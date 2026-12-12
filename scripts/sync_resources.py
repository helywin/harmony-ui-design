#!/usr/bin/env python3
"""
Sync official Huawei HarmonyOS Design Resources into local archives.

Sources:
1. https://developer.huawei.com/consumer/cn/design/resource/ (all 63 official resource ZIPs)
2. https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/ (HMSymbol.ttf + JSON maps)

Default (--core): archives directly dev/design-usable core assets (~30 MB):
  - HarmonyOS Sans official font family (extracted)
  - HarmonyOS Symbol official font + name_map_new.json + layer_config.json + data_versions.json
  - Brand & Product official SVG/PNG icon packs (extracted)
  - Full manifest of all 63+ official packages for on-demand download (--category / --all)

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import io
import json
import re
import shutil
import sys
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
RESOURCES_DIR = REPO_ROOT / "resources"
OPTIONAL_DIR = RESOURCES_DIR / "optional-packs"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Referer": "https://developer.huawei.com/consumer/cn/design/resource/",
}

RESOURCE_PORTAL_URL = "https://developer.huawei.com/consumer/cn/design/resource/"
SYMBOL_BASE_URL = (
    "https://developer.huawei.com/allianceCmsResource/resource/"
    "HUAWEI_Developer_VUE/template/resources/hm-symbol/"
)

CATEGORY_MAP = {
    "设计组件": ("design-components", "设计组件（Sketch / PIX）"),
    "系统能力特征": ("system-features", "系统能力特征（Sketch / PIX）"),
    "产品机框": ("device-frames", "产品机框（Photoshop / PNG）"),
    "品牌与产品": ("brand-and-product", "品牌与产品（SVG / PNG / Sketch / PIX）"),
    "字体与图标": ("fonts-and-icons", "字体与图标（HarmonyOS Sans / 应用图标）"),
}

SLUG_MAP = {
    "手机/折叠屏/平板/电脑": "phone-fold-pad-pc",
    "穿戴": "wearable",
    "智慧屏": "vision-tv",
    "通知": "notification",
    "实况窗": "live-view",
    "闪控球和闪控窗": "float-view",
    "服务卡片": "service-widget",
    "播控中心": "broadcasting-control",
    "分享": "share",
    "启动页": "launch-page",
    "碰一碰": "onehop-knock",
    "靠近发现": "i-connect-nearby",
    "华为品牌资源": "huawei-brand",
    "华为分享图标": "huawei-share-icon",
    "使用华为账号登录": "huawei-id-login",
    "华为支付图标": "huawei-pay-icon",
    "元服务静默登录默认头像": "atomic-service-default-avatar",
    "华为应用市场图标": "appgallery-icon",
    "HarmonyOS Sans 字体": "harmonyos-sans",
    "HarmonyOS 应用图标": "harmonyos-app-icons",
}

SIZE_RE = re.compile(r"^[\d.]+\s*(?:KB|MB|GB|B)$", re.I)
DATE_RE = re.compile(r"^\d{4}/\d{2}/\d{2}$")


def http_get_bytes(url: str, timeout: int = 120, retries: int = 3) -> bytes:
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read()
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"Failed to fetch {url}")


def slugify_name(name: str) -> str:
    if name in SLUG_MAP:
        return SLUG_MAP[name]
    s = re.sub(r"[^a-zA-Z0-9]+", "-", name).strip("-").lower()
    return s or hashlib.md5(name.encode("utf-8")).hexdigest()[:8]


def parse_resource_portal() -> list[dict[str, Any]]:
    html = http_get_bytes(RESOURCE_PORTAL_URL, timeout=30).decode("utf-8", "ignore")
    matches = re.findall(r'atob\("([^"]+)"\)', html)
    if not matches:
        raise RuntimeError("Could not find embedded CMS JSON in /design/resource/")

    data = json.loads(base64.b64decode(matches[0]).decode("utf-8", "ignore"))

    def extract_tokens(obj: Any) -> list[tuple[str, ...]]:
        out: list[tuple[str, ...]] = []
        if isinstance(obj, dict):
            t = obj.get("_type")
            if t == "TextItem" and obj.get("value"):
                val = obj["value"].strip()
                if val and not val.startswith("rgba("):
                    out.append(("T", val))
            elif t == "AlinkItem" and obj.get("href"):
                txt = obj.get("text", {}).get("value", "").strip() if isinstance(obj.get("text"), dict) else ""
                out.append(("A", txt, obj["href"].strip()))
            else:
                for v in obj.values():
                    out.extend(extract_tokens(v))
        elif isinstance(obj, list):
            for it in obj:
                out.extend(extract_tokens(it))
        return out

    records: list[dict[str, Any]] = []
    for child in data.get("children", []):
        tokens = extract_tokens(child.get("vueAppComponentRawValue", {}))
        if not any(tok[0] == "A" and ".zip" in tok[2] for tok in tokens):
            continue

        cat_cn = None
        for tok in tokens:
            if tok[0] == "T" and tok[1] in CATEGORY_MAP:
                cat_cn = tok[1]
                break
        if not cat_cn:
            continue
        cat_slug, cat_label = CATEGORY_MAP[cat_cn]

        current_item = ""
        i = 0
        while i < len(tokens):
            tok = tokens[i]
            if tok[0] == "T":
                val = tok[1]
                if val != cat_cn and not SIZE_RE.match(val) and not DATE_RE.match(val) and len(val) < 40:
                    current_item = val
                i += 1
            elif tok[0] == "A" and ".zip" in tok[2]:
                fmt_label = tok[1] or "ZIP"
                url = tok[2]
                size_str = ""
                date_str = ""
                if i + 1 < len(tokens) and tokens[i + 1][0] == "T" and SIZE_RE.match(tokens[i + 1][1]):
                    size_str = tokens[i + 1][1]
                    i += 1
                if i + 1 < len(tokens) and tokens[i + 1][0] == "T" and DATE_RE.match(tokens[i + 1][1]):
                    date_str = tokens[i + 1][1]
                    i += 1

                fmt_slug = re.sub(r"[^a-zA-Z0-9]+", "-", fmt_label).strip("-").lower() or "zip"
                if fmt_slug == "zip" or not fmt_slug.isascii():
                    fmt_slug = "archive"
                item_slug = slugify_name(current_item)
                rec_id = f"{cat_slug}/{item_slug}-{fmt_slug}"

                is_core = (
                    (cat_slug == "fonts-and-icons" and current_item == "HarmonyOS Sans 字体")
                    or (cat_slug == "brand-and-product" and "SVG" in fmt_label.upper())
                )

                records.append(
                    {
                        "id": rec_id,
                        "category": cat_slug,
                        "category_cn": cat_cn,
                        "category_label": cat_label,
                        "name": current_item,
                        "format": fmt_label,
                        "size": size_str,
                        "updated": date_str,
                        "url": url,
                        "tier": "core" if is_core else "optional",
                        "local_path": None,
                        "archived": False,
                    }
                )
                i += 1
            else:
                i += 1

    return records


def safe_extract_zip(zip_bytes: bytes, dest_dir: Path) -> list[str]:
    """Extract ZIP handling GBK/UTF-8 Chinese filenames safely and flattening single root wrapper."""
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)

    extracted_files: list[str] = []
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as zf:
        infos = [info for info in zf.infolist() if not info.is_dir()]
        decoded_names: list[tuple[zipfile.ZipInfo, str]] = []
        for info in infos:
            raw_name = info.filename
            # Fix legacy CP437-decoded GBK/UTF-8 filenames from Windows-created ZIPs
            if not (info.flag_bits & 0x800):
                try:
                    raw_bytes = raw_name.encode("cp437")
                    try:
                        raw_name = raw_bytes.decode("utf-8")
                    except UnicodeDecodeError:
                        raw_name = raw_bytes.decode("gbk", errors="replace")
                except Exception:
                    pass
            # Skip macOS metadata noise
            norm = raw_name.replace("\\", "/").lstrip("/")
            if norm.startswith("__MACOSX/") or "/__MACOSX/" in norm or norm.endswith(".DS_Store"):
                continue
            decoded_names.append((info, norm))

        # Check if all files share one single top-level directory
        top_dirs = {name.split("/")[0] for _, name in decoded_names if "/" in name}
        all_nested = all("/" in name for _, name in decoded_names)
        strip_prefix = (next(iter(top_dirs)) + "/") if (len(top_dirs) == 1 and all_nested) else ""

        for info, norm in decoded_names:
            rel = norm[len(strip_prefix):] if strip_prefix and norm.startswith(strip_prefix) else norm
            # Prevent path traversal
            rel_parts = [p for p in rel.split("/") if p and p not in (".", "..")]
            if not rel_parts:
                continue
            target = dest_dir.joinpath(*rel_parts)
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, open(target, "wb") as dst:
                shutil.copyfileobj(src, dst)
            extracted_files.append(target.relative_to(REPO_ROOT).as_posix())

    return sorted(extracted_files)


def sync_harmonyos_symbols() -> dict[str, Any]:
    sym_dir = RESOURCES_DIR / "symbols"
    sym_dir.mkdir(parents=True, exist_ok=True)

    files = [
        "HMSymbol.ttf",
        "name_map_new.json",
        "layer_config.json",
        "data_versions.json",
    ]
    downloaded: list[dict[str, Any]] = []
    for fname in files:
        url = SYMBOL_BASE_URL + fname
        data = http_get_bytes(url, timeout=60)
        out = sym_dir / fname
        out.write_bytes(data)
        downloaded.append(
            {
                "file": out.relative_to(REPO_ROOT).as_posix(),
                "url": url,
                "bytes": len(data),
                "sha256": hashlib.sha256(data).hexdigest()[:16],
            }
        )
        print(f"    Saved {fname} ({len(data) / 1024:.1f} KB)")

    # Build a compact summary index for fast AI lookup
    name_map = json.loads((sym_dir / "name_map_new.json").read_text(encoding="utf-8", errors="ignore"))
    layer_cfg = json.loads((sym_dir / "layer_config.json").read_text(encoding="utf-8", errors="ignore"))
    versions = json.loads((sym_dir / "data_versions.json").read_text(encoding="utf-8", errors="ignore"))

    data_dict = name_map.get("data", {}) if isinstance(name_map, dict) else {}
    unique_names: set[str] = set()
    mirror_count = 0
    categories_summary: dict[str, int] = {}
    sample_symbols: list[dict[str, Any]] = []
    for cat_name, items in data_dict.items():
        if not isinstance(items, list):
            continue
        categories_summary[cat_name] = len(items)
        for it in items:
            if not isinstance(it, dict):
                continue
            nm = it.get("name")
            if nm and nm not in unique_names:
                unique_names.add(nm)
                if it.get("mirror_unicode"):
                    mirror_count += 1
                if len(sample_symbols) < 24:
                    sample_symbols.append(
                        {
                            "name": nm,
                            "name_cn": it.get("name_cn"),
                            "unicode": it.get("unicode"),
                            "mirror_unicode": it.get("mirror_unicode"),
                            "category": cat_name,
                        }
                    )

    symbol_count = len(unique_names)
    layer_groups = len(layer_cfg.get("symbol_layers_grouping", [])) if isinstance(layer_cfg, dict) else 0
    common_anims = len(layer_cfg.get("common_animations", [])) if isinstance(layer_cfg, dict) else 0

    summary = {
        "source_page": "https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/",
        "font_file": "resources/symbols/HMSymbol.ttf",
        "name_map_file": "resources/symbols/name_map_new.json",
        "name_map_version": name_map.get("version") if isinstance(name_map, dict) else None,
        "layer_config_file": "resources/symbols/layer_config.json",
        "symbol_count": symbol_count,
        "rtl_mirror_symbol_count": mirror_count,
        "layer_grouping_count": layer_groups,
        "common_animation_count": common_anims,
        "categories": categories_summary,
        "versions": versions,
        "sample_symbols": sample_symbols,
    }
    (sym_dir / "symbols-summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return {
        "id": "symbols/harmonyos-symbol",
        "category": "fonts-and-icons",
        "category_cn": "字体与图标",
        "name": "HarmonyOS Symbol 系统图标字体与分层映射",
        "format": "TTF + JSON",
        "tier": "core",
        "archived": True,
        "local_path": "resources/symbols",
        "symbol_count": symbol_count,
        "layer_grouping_count": layer_groups,
        "files": downloaded,
    }


def sync_core_packs(records: list[dict[str, Any]]) -> None:
    for rec in records:
        if rec["tier"] != "core":
            continue
        print(f"  Downloading core pack: {rec['name']} ({rec['format']}, {rec['size']})...")
        raw = http_get_bytes(rec["url"], timeout=180)
        if rec["name"] == "HarmonyOS Sans 字体":
            dest = RESOURCES_DIR / "fonts" / "harmonyos-sans"
        else:
            dest = RESOURCES_DIR / "brand-icons" / slugify_name(rec["name"])
        extracted = safe_extract_zip(raw, dest)
        rec["archived"] = True
        rec["local_path"] = dest.relative_to(REPO_ROOT).as_posix()
        rec["extracted_count"] = len(extracted)
        rec["zip_bytes"] = len(raw)
        rec["sha256"] = hashlib.sha256(raw).hexdigest()[:16]
        print(f"    Extracted {len(extracted)} files -> {rec['local_path']}")


def sync_optional_packs(records: list[dict[str, Any]], categories: set[str] | None, all_packs: bool) -> None:
    for rec in records:
        if rec["tier"] == "core":
            continue
        if not all_packs and (not categories or rec["category"] not in categories):
            continue
        out_zip = OPTIONAL_DIR / rec["category"] / f"{rec['id'].split('/', 1)[1]}.zip"
        out_zip.parent.mkdir(parents=True, exist_ok=True)
        if out_zip.exists() and out_zip.stat().st_size > 0:
            print(f"  Already cached: {out_zip.relative_to(REPO_ROOT)}")
        else:
            print(f"  Downloading optional pack: {rec['name']} ({rec['format']}, {rec['size']})...")
            raw = http_get_bytes(rec["url"], timeout=300)
            out_zip.write_bytes(raw)
        rec["archived"] = True
        rec["local_path"] = out_zip.relative_to(REPO_ROOT).as_posix()


def write_resources_readme(records: list[dict[str, Any]], symbol_rec: dict[str, Any], synced_at: str) -> None:
    core_recs = [r for r in records if r["tier"] == "core"]
    opt_recs = [r for r in records if r["tier"] != "core"]

    lines = [
        "# HarmonyOS 字体、图标和设计资源",
        "",
        "[返回首页](../README.md) · [本地清单](./manifest.json) · "
        "[华为设计资源](https://developer.huawei.com/consumer/cn/design/resource/) · "
        "[HarmonyOS Symbol 图标库](https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/)",
        "",
        f"清单同步于 `{synced_at}`。仓库随附常用字体和图标。设计模板和设备外框等资源可以按需下载。",
        "",
        "## 使用本地资源",
        "",
        "需要系统图标时，按动作语义查[名称和镜像码位](./symbols/name_map_new.json)，"
        "再从 [HMSymbol.ttf](./symbols/HMSymbol.ttf) 读取字形。多色图标可参考[分层配置](./symbols/layer_config.json)。"
        "账号登录和分享等品牌入口请使用下表对应的图标包。",
        "",
        "| 资源名称 | 格式 | 本地目录 | 说明 |",
        "|---|---|---|---|",
        f"| {symbol_rec['name']} | {symbol_rec['format']} | [`{symbol_rec['local_path']}`](./symbols/) | "
        f"{symbol_rec['symbol_count']} 条图标名称映射 |",
    ]

    for r in core_recs:
        rel = r["local_path"].replace("resources/", "./") if r["local_path"] else ""
        kind = "TTF" if rel == "./fonts/harmonyos-sans" else r["format"]
        lines.append(f"| {r['name']} | {kind} ({r['size']}) | [`{r['local_path']}`]({rel}) | {r['updated']} 更新 |")

    lines.extend(
        [
            "",
            "## 按需下载",
            "",
            f"清单包含 {len(records)} 个 ZIP 包，其中 {len(opt_recs)} 个为可选资源。"
            "在仓库根目录运行下列命令。它们均需联网。下载操作会更新本页和清单，可选资源保存在 `resources/optional-packs/`。",
            "",
            "```bash",
            "# 只查看官网当前清单",
            "python -X utf8 scripts/sync_resources.py --list",
            "",
            "# 下载设计组件，其他分类见下表",
            "python -X utf8 scripts/sync_resources.py --category design-components",
            "",
            "# 更新核心资源并下载所有可选包，数据量较大",
            "python -X utf8 scripts/sync_resources.py --all",
            "```",
            "",
            "### 资源分类",
            "",
            "| 分类参数 | 分类名称 | 资源包数量 | 示例 |",
            "|---|---|---:|---|",
        ]
    )

    by_cat: dict[str, list[dict[str, Any]]] = {}
    for r in records:
        by_cat.setdefault(r["category"], []).append(r)

    for cat_slug, cat_recs in by_cat.items():
        sample_names = "、".join(dict.fromkeys(r["name"] for r in cat_recs[:4]))
        lines.append(f"| `{cat_slug}` | {cat_recs[0]['category_cn']} | {len(cat_recs)} | {sample_names} 等 |")

    lines.append("")
    (RESOURCES_DIR / "README.md").write_text("\n".join(lines), encoding="utf-8", newline="\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync official Huawei HarmonyOS design resources.")
    parser.add_argument("--list", action="store_true", help="List all resources from official portal")
    parser.add_argument("--core", action="store_true", help="Download & extract core assets (default when no flags given)")
    parser.add_argument("--category", action="append", default=[], help="Download optional packs for given category slug")
    parser.add_argument("--all", action="store_true", help="Download ALL 63 official ZIP packs + core assets")
    args = parser.parse_args()

    synced_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    print("[1/4] Parsing official /consumer/cn/design/resource/ catalog...")
    records = parse_resource_portal()
    print(f"      Discovered {len(records)} official ZIP packages across 5 categories.")

    if args.list:
        for r in records:
            print(f"[{r['tier']:8s}] {r['id']:48s} | {r['size']:8s} | {r['updated']} | {r['name']} ({r['format']})")
        return 0

    run_core = args.core or (not args.category and not args.all) or args.all

    RESOURCES_DIR.mkdir(parents=True, exist_ok=True)
    symbol_rec: dict[str, Any] = {}

    if run_core:
        print("[2/4] Syncing HarmonyOS Symbol (HMSymbol.ttf + JSON maps)...")
        symbol_rec = sync_harmonyos_symbols()
        print("[3/4] Syncing Core Design Resources (HarmonyOS Sans + Brand SVG/PNG packs)...")
        sync_core_packs(records)
    else:
        existing_manifest = RESOURCES_DIR / "manifest.json"
        if existing_manifest.exists():
            old = json.loads(existing_manifest.read_text(encoding="utf-8"))
            symbol_rec = old.get("harmonyos_symbol", {})
            old_map = {r["id"]: r for r in old.get("packages", [])}
            for r in records:
                if r["id"] in old_map and old_map[r["id"]].get("archived"):
                    r["archived"] = True
                    r["local_path"] = old_map[r["id"]].get("local_path")

    if args.category or args.all:
        print("[3b/4] Syncing requested optional packs...")
        sync_optional_packs(records, set(args.category), args.all)

    print("[4/4] Writing resources/manifest.json and resources/README.md...")
    manifest = {
        "synced_at": synced_at,
        "portal_url": RESOURCE_PORTAL_URL,
        "symbol_portal_url": "https://developer.huawei.com/consumer/cn/design/harmonyos-symbol/",
        "total_packages": len(records),
        "archived_core_packages": sum(1 for r in records if r["tier"] == "core" and r["archived"]),
        "archived_total_packages": sum(1 for r in records if r["archived"]),
        "harmonyos_symbol": symbol_rec,
        "packages": records,
    }
    (RESOURCES_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    if symbol_rec:
        write_resources_readme(records, symbol_rec, synced_at)

    print("DONE! Core resources archived cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
