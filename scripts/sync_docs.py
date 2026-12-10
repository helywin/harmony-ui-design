#!/usr/bin/env python3
"""
Sync official Huawei HarmonyOS Design documentation into local Markdown archives.

Sources:
1. Huawei Developer UX Design Guides (doccenter-ux-design / design-guides): all official docs.
2. HarmonyOS 7 Immersive Light & UI Design Kit (HDS) technical specs (harmonyos-guides).

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from html.parser import HTMLParser
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
DESIGN_GUIDES_DIR = DOCS_DIR / "design-guides"
IMMERSIVE_SPECS_DIR = DOCS_DIR / "immersive-light-specs"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
}

API_BASE = "https://svc-drcn.developer.huawei.com/community/servlet/consumer/cn/documentPortal"

TOP_CATEGORY_SLUGS = {
    "通用设计基础": "01-general-foundations",
    "控件": "02-components",
    "人机交互": "03-hmi",
    "系统特性&能力": "04-system-features-and-capabilities",
    "元服务设计": "05-atomic-service",
    "针对多设备设计": "06-multi-device",
    "应用设计最佳实践": "07-best-practices",
    "应用 UX 体验标准": "08-ux-standards",
    "变更说明": "09-whats-new",
}

SUB_CATEGORY_SLUGS = {
    "视觉风格": "visual-style",
    "布局": "layout",
    "动效": "motion",
    "导航类": "navigation",
    "展示类": "display",
    "操作类": "action",
    "输入类": "input",
    "选择类": "selection",
    "容器类": "container",
    "常用交互": "common-interactions",
    "系统特性": "system-features",
    "系统能力": "system-capabilities",
    "元服务基本要素": "basic-elements",
    "设计原则": "design-principles",
    "最佳设计实践": "best-practices",
    "折叠屏": "foldable",
    "电脑": "pc-2in1",
    "智能座舱": "smart-cockpit",
    "智能穿戴": "wearable",
}

IMMERSIVE_AND_HDS_SPECS: list[tuple[str, str, str]] = [
    ("harmonyos-guides", "arkts-immersive-light-sense", "沉浸光感-总览"),
    ("harmonyos-guides", "arkts-immersive-light-sense-overview", "沉浸光感简介"),
    ("harmonyos-guides", "arkts-immersive-light-sense-development", "沉浸光感开发指导"),
    ("harmonyos-guides", "arkts-immersive-light-sense-enable", "开启沉浸光感"),
    ("harmonyos-guides", "arkts-immersive-light-sense-component-adaptation", "组件适配沉浸光感"),
    ("harmonyos-guides", "arkts-immersive-light-sense-common-capability", "沉浸式系统材质视效"),
    ("harmonyos-guides", "arkts-immersive-light-sense-constraints", "沉浸光感功耗优化"),
    ("harmonyos-guides", "arkts-immersive-light-sense-faq", "沉浸光感常见问题"),
    ("harmonyos-guides", "arkts-immersive-light-sample", "沉浸光感典型场景"),
    ("harmonyos-guides", "ui-design-kit-guide", "UI Design Kit-总览"),
    ("harmonyos-guides", "ui-design-introduction", "UI Design Kit简介"),
    ("harmonyos-guides", "ui-design-hds-component-material", "HDS组件沉浸光感"),
    ("harmonyos-guides", "ui-design-visual-effect", "HDS视效-总览"),
    ("harmonyos-guides", "ui-design-visual-effect-point-light", "HDS视效-点光源效果"),
    ("harmonyos-guides", "ui-design-visual-effect-background-color", "HDS视效-按压阴影"),
    ("harmonyos-guides", "ui-design-visual-effect-double-edge-streamer", "HDS视效-双边边缘流光"),
    ("harmonyos-guides", "ui-design-visual-effect-background-streamer", "HDS视效-背景流光"),
    ("harmonyos-guides", "ui-design-visual-effect-background-streamer-with-mask", "HDS视效-自带背景的双边流光"),
    ("harmonyos-guides", "arkts-blur-effect", "动态模糊"),
    ("harmonyos-guides", "ui-dynamic-vs-static-blur-examples", "动态模糊与静态模糊场景"),
    ("harmonyos-guides", "ui-design-custom-symbol-res-register", "应用加载自定义Symbol"),
    ("harmonyos-guides", "ui-design-faq", "UI Design Kit常见问题"),
    ("harmonyos-guides", "ui-design-glossary", "UI Design Kit术语"),
    ("harmonyos-guides", "arkts-common-components-symbol", "图标小符号(SymbolGlyph/SymbolSpan)"),
    ("harmonyos-references", "arkts-apis-uimaterial", "API参考-@ohos.arkui.uiMaterial(系统材质)"),
    ("harmonyos-references", "ui-design-hdsmaterial", "API参考-hdsMaterial(hds沉浸光感材质)"),
    ("harmonyos-references", "ui-design-hdseffect", "API参考-hdsEffect(hds高级视效)"),
    ("harmonyos-references", "ts-universal-attributes-filter-effect", "API参考-视效设置(materialFilter)"),
    ("harmonyos-references", "js-apis-uieffect", "API参考-@ohos.graphics.uiEffect(效果级联)"),
]


def http_get_text(url: str, timeout: int = 25, retries: int = 3) -> str | None:
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, headers=HEADERS)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return resp.read().decode("utf-8", "ignore")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if attempt == retries - 1:
                raise
            time.sleep(1.0 * (attempt + 1))
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(1.0 * (attempt + 1))
    return None


def http_post_json(url: str, body: dict[str, Any], referer: str, timeout: int = 25, retries: int = 3) -> dict[str, Any]:
    data = json.dumps(body).encode("utf-8")
    headers = {**HEADERS, "Content-Type": "application/json", "Referer": referer}
    for attempt in range(retries):
        try:
            req = urllib.request.Request(url, data=data, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8", "ignore"))
        except Exception:
            if attempt == retries - 1:
                raise
            time.sleep(1.0 * (attempt + 1))
    return {}


class HuaweiHTMLToMarkdown(HTMLParser):
    """High-fidelity zero-dependency HTML -> Markdown converter tailored for Huawei DocCenter HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.out: list[str] = []
        self.tag_stack: list[str] = []
        self.in_pre = False
        self.in_code = False
        self.in_table = False
        self.table_rows: list[list[str]] = []
        self.current_row: list[str] | None = None
        self.current_cell: list[str] | None = None
        self.link_stack: list[tuple[str, list[str]]] = []
        self.list_stack: list[tuple[str, int]] = []
        self.skip_depth = 0

    def _emit(self, text: str) -> None:
        if self.skip_depth > 0:
            return
        if self.link_stack:
            self.link_stack[-1][1].append(text)
        elif self.current_cell is not None:
            self.current_cell.append(text)
        else:
            self.out.append(text)

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        tag = tag.lower()
        attr = dict(attrs)
        self.tag_stack.append(tag)

        if tag in ("script", "style", "noscript"):
            self.skip_depth += 1
            return
        if self.skip_depth > 0:
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(tag[1])
            self._emit(f"\n\n{'#' * level} ")
        elif tag == "p":
            if self.current_cell is not None:
                if self.current_cell and not "".join(self.current_cell).endswith(" "):
                    self._emit(" ")
            else:
                self._emit("\n\n")
        elif tag == "br":
            self._emit("<br>" if self.current_cell is not None else "\n")
        elif tag == "hr":
            self._emit("\n\n---\n\n")
        elif tag in ("strong", "b"):
            self._emit("**")
        elif tag in ("em", "i"):
            self._emit("*")
        elif tag == "pre":
            self.in_pre = True
            self._emit("\n\n```\n")
        elif tag == "code":
            self.in_code = True
            if not self.in_pre:
                self._emit("`")
        elif tag == "blockquote":
            self._emit("\n\n> ")
        elif tag == "ul":
            self.list_stack.append(("ul", 0))
            if self.current_cell is None:
                self._emit("\n")
        elif tag == "ol":
            self.list_stack.append(("ol", 0))
            if self.current_cell is None:
                self._emit("\n")
        elif tag == "li":
            if self.list_stack:
                kind, idx = self.list_stack[-1]
                idx += 1
                self.list_stack[-1] = (kind, idx)
                indent = "  " * (len(self.list_stack) - 1)
                bullet = f"{idx}. " if kind == "ol" else "- "
            else:
                indent, bullet = "", "- "
            if self.current_cell is not None:
                self._emit(f"<br>{bullet}")
            else:
                self._emit(f"\n{indent}{bullet}")
        elif tag == "a":
            href = (attr.get("href") or "").strip()
            self.link_stack.append((href, []))
        elif tag == "img":
            src = (attr.get("src") or attr.get("data-src") or "").strip()
            alt = (attr.get("alt") or "").strip()
            if src:
                if src.startswith("//"):
                    src = "https:" + src
                elif src.startswith("/"):
                    src = "https://developer.huawei.com" + src
                self._emit(f"![{alt}]({src})")
        elif tag == "table":
            self.in_table = True
            self.table_rows = []
        elif tag == "tr":
            self.current_row = []
        elif tag in ("th", "td"):
            self.current_cell = []

    def handle_endtag(self, tag: str) -> None:
        tag = tag.lower()
        if self.tag_stack and self.tag_stack[-1] == tag:
            self.tag_stack.pop()

        if tag in ("script", "style", "noscript"):
            self.skip_depth = max(0, self.skip_depth - 1)
            return
        if self.skip_depth > 0:
            return

        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._emit("\n\n")
        elif tag == "p":
            if self.current_cell is None:
                self._emit("\n\n")
        elif tag in ("strong", "b"):
            self._emit("**")
        elif tag in ("em", "i"):
            self._emit("*")
        elif tag == "pre":
            self.in_pre = False
            self._emit("\n```\n\n")
        elif tag == "code":
            if not self.in_pre:
                self._emit("`")
            self.in_code = False
        elif tag in ("ul", "ol"):
            if self.list_stack:
                self.list_stack.pop()
            if self.current_cell is None:
                self._emit("\n")
        elif tag == "a":
            if self.link_stack:
                href, buf = self.link_stack.pop()
                label = re.sub(r"\s+", " ", "".join(buf)).strip()
                if href and not href.startswith("javascript:"):
                    if href.startswith("/"):
                        href = "https://developer.huawei.com" + href
                    md_link = f"[{label or href}]({href})"
                else:
                    md_link = label
                self._emit(md_link)
        elif tag in ("th", "td"):
            if self.current_cell is not None and self.current_row is not None:
                cell_text = "".join(self.current_cell)
                cell_text = re.sub(r"\s+", " ", cell_text).strip().replace("|", "\\|")
                self.current_row.append(cell_text)
            self.current_cell = None
        elif tag == "tr":
            if self.current_row is not None:
                if any(c for c in self.current_row):
                    self.table_rows.append(self.current_row)
            self.current_row = None
        elif tag == "table":
            self.in_table = False
            if self.table_rows:
                ncols = max(len(r) for r in self.table_rows)
                lines = []
                for idx, row in enumerate(self.table_rows):
                    padded = row + [""] * (ncols - len(row))
                    lines.append("| " + " | ".join(padded) + " |")
                    if idx == 0:
                        lines.append("| " + " | ".join(["---"] * ncols) + " |")
                self._emit("\n\n" + "\n".join(lines) + "\n\n")
            self.table_rows = []

    def handle_data(self, data: str) -> None:
        if self.skip_depth > 0:
            return
        if self.in_pre:
            self._emit(data)
        else:
            cleaned = re.sub(r"[ \t\r\n]+", " ", data)
            self._emit(cleaned)

    def get_markdown(self) -> str:
        raw = "".join(self.out)
        # Normalize excessive whitespace & blank lines
        raw = re.sub(r"[ \t]+\n", "\n", raw)
        raw = re.sub(r"\n{3,}", "\n\n", raw)
        # Clean Huawei pseudo-heading markers like [h2]
        raw = re.sub(r"\[h2\]", "\n\n### ", raw)
        raw = re.sub(r"\[h3\]", "\n\n#### ", raw)
        return raw.strip()


def html_to_markdown(html_str: str) -> str:
    parser = HuaweiHTMLToMarkdown()
    parser.feed(html_str)
    parser.close()
    return parser.get_markdown()


def slugify_filename(object_id: str) -> str:
    # Strip trailing 16-digit Huawei doc numeric suffix when readable prefix exists
    clean = re.sub(r"-\d{16}$", "", object_id).strip("-")
    clean = re.sub(r"[^a-zA-Z0-9_-]+", "-", clean).strip("-").lower()
    return clean or object_id


def yaml_escape(val: str) -> str:
    escaped = val.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def build_frontmatter(meta: dict[str, Any]) -> str:
    lines = ["---"]
    for k, v in meta.items():
        if isinstance(v, list):
            items = ", ".join(yaml_escape(str(x)) for x in v)
            lines.append(f"{k}: [{items}]")
        elif isinstance(v, (int, float, bool)):
            lines.append(f"{k}: {str(v).lower() if isinstance(v, bool) else v}")
        else:
            lines.append(f"{k}: {yaml_escape(str(v))}")
    lines.append("---")
    return "\n".join(lines) + "\n\n"


def fetch_design_guide_doc(item: dict[str, Any], synced_at: str) -> dict[str, Any]:
    oid = item["object_id"]
    md_url = f"https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/{oid}.md"
    page_url = f"https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/{oid}"

    md_body = http_get_text(md_url)
    source_format = "official-md"
    version = ""
    title = item["title"]

    if not md_body or len(md_body.strip()) < 20:
        # Fallback to official DocPortal JSON API
        res = http_post_json(
            f"{API_BASE}/getDocumentById",
            {"objectId": oid, "catalogName": "design-guides", "language": "cn", "version": ""},
            referer=page_url,
        )
        val = res.get("value") or {}
        if val.get("title"):
            title = val["title"]
        version = str(val.get("version") or "")
        content_obj = val.get("content")
        html_str = content_obj.get("content", "") if isinstance(content_obj, dict) else str(content_obj or "")
        if html_str:
            md_body = f"# {title}\n\n" + html_to_markdown(html_str)
            source_format = "api-html-to-md"
        else:
            md_body = f"# {title}\n\n> 文档正文暂未返回，请访问官方页面查看：{page_url}\n"
            source_format = "stub-missing"

    md_body = md_body.strip() + "\n"
    image_urls = re.findall(r"!\[[^\]]*\]\((https?://[^)\s]+)", md_body)

    out_path: Path = item["out_path"]
    out_path.parent.mkdir(parents=True, exist_ok=True)

    frontmatter = build_frontmatter(
        {
            "title": title,
            "object_id": oid,
            "catalog": "doccenter-ux-design",
            "category_path": item["category_path"],
            "source_url": page_url,
            "source_format": source_format,
            "version": version or "latest",
            "synced_at": synced_at,
        }
    )
    full_text = frontmatter + md_body
    out_path.write_text(full_text, encoding="utf-8")

    return {
        "title": title,
        "object_id": oid,
        "catalog": "doccenter-ux-design",
        "category_path": item["category_path"],
        "relative_path": out_path.relative_to(REPO_ROOT).as_posix(),
        "source_url": page_url,
        "source_format": source_format,
        "version": version or "latest",
        "chars": len(md_body),
        "images": len(image_urls),
        "sha256": hashlib.sha256(md_body.encode("utf-8")).hexdigest()[:16],
    }


def fetch_immersive_spec_doc(catalog: str, slug: str, fallback_title: str, synced_at: str) -> dict[str, Any]:
    page_url = f"https://developer.huawei.com/consumer/cn/doc/{catalog}/{slug}"
    md_url = f"{page_url}.md"

    md_body = http_get_text(md_url)
    source_format = "official-md"
    version = ""
    title = fallback_title

    if not md_body or len(md_body.strip()) < 20:
        res = http_post_json(
            f"{API_BASE}/getDocumentById",
            {"objectId": slug, "catalogName": catalog, "language": "cn", "version": ""},
            referer=page_url,
        )
        val = res.get("value") or {}
        if val.get("title"):
            title = val["title"]
        version = str(val.get("version") or "")
        content_obj = val.get("content")
        html_str = content_obj.get("content", "") if isinstance(content_obj, dict) else str(content_obj or "")
        if html_str:
            md_body = f"# {title}\n\n" + html_to_markdown(html_str)
            source_format = "api-html-to-md"
        else:
            md_body = f"# {title}\n\n> 文档正文暂未返回，请访问官方页面查看：{page_url}\n"
            source_format = "stub-missing"

    md_body = md_body.strip() + "\n"
    image_urls = re.findall(r"!\[[^\]]*\]\((https?://[^)\s]+)", md_body)

    out_path = IMMERSIVE_SPECS_DIR / f"{slug}.md"
    out_path.parent.mkdir(parents=True, exist_ok=True)

    category_sub = "沉浸光感与HDS视效API参考" if catalog == "harmonyos-references" else "沉浸光感与UI Design Kit"
    frontmatter = build_frontmatter(
        {
            "title": title,
            "object_id": slug,
            "catalog": catalog,
            "category_path": ["HarmonyOS 7 技术规范", category_sub],
            "source_url": page_url,
            "source_format": source_format,
            "version": version or "API 26 / HarmonyOS 7",
            "synced_at": synced_at,
        }
    )
    out_path.write_text(frontmatter + md_body, encoding="utf-8")

    return {
        "title": title,
        "object_id": slug,
        "catalog": catalog,
        "category_path": ["HarmonyOS 7 技术规范", category_sub],
        "relative_path": out_path.relative_to(REPO_ROOT).as_posix(),
        "source_url": page_url,
        "source_format": source_format,
        "version": version or "API 26 / HarmonyOS 7",
        "chars": len(md_body),
        "images": len(image_urls),
        "sha256": hashlib.sha256(md_body.encode("utf-8")).hexdigest()[:16],
    }


def collect_design_guide_items(tree: dict[str, Any]) -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []
    used_paths: set[Path] = set()

    def walk(nodes: list[dict[str, Any]], title_path: list[str], dir_parts: list[str]) -> None:
        for node in nodes:
            if not isinstance(node, dict):
                continue
            name = (node.get("nodeName") or node.get("title") or "").strip()
            oid = (node.get("relateDocument") or node.get("objectId") or "").strip()
            children = node.get("children") or node.get("catalogTreeList") or []

            cur_titles = title_path + [name]
            next_dirs = list(dir_parts)
            if len(title_path) == 0:
                next_dirs = [TOP_CATEGORY_SLUGS.get(name, f"99-{slugify_filename(name)}")]
            elif len(title_path) == 1 and children:
                sub_slug = SUB_CATEGORY_SLUGS.get(name, slugify_filename(oid or name))
                next_dirs = dir_parts + [sub_slug]
            elif len(title_path) == 2 and children:
                sub_slug = SUB_CATEGORY_SLUGS.get(name, slugify_filename(oid or name))
                next_dirs = dir_parts + [sub_slug]

            if oid:
                base_slug = slugify_filename(oid)
                target_dir = DESIGN_GUIDES_DIR.joinpath(*next_dirs)
                candidate = target_dir / f"{base_slug}.md"
                if candidate in used_paths:
                    candidate = target_dir / f"{oid}.md"
                used_paths.add(candidate)
                items.append(
                    {
                        "title": name,
                        "object_id": oid,
                        "category_path": cur_titles,
                        "out_path": candidate,
                    }
                )

            if children:
                walk(children, cur_titles, next_dirs)

    walk(tree.get("catalogTreeList") or [], [], [])
    return items


def write_index_markdown(design_records: list[dict[str, Any]], immersive_records: list[dict[str, Any]], synced_at: str) -> None:
    lines = [
        "# HarmonyOS 官方设计文档本地归档索引",
        "",
        f"> 同步时间：`{synced_at}`  ",
        f"> 文档来源：[华为开发者联盟 · HarmonyOS 设计](https://developer.huawei.com/consumer/cn/design) · "
        f"[设计指南 (doccenter-ux-design)](https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-concepts-0000001795698445)  ",
        f"> 归档总量：**{len(design_records)} 篇官方 UX 设计指南** + **{len(immersive_records)} 篇 HarmonyOS 7 沉浸光感 / UI Design Kit / Symbol 技术规范** = **{len(design_records) + len(immersive_records)} 篇**。",
        "",
        "---",
        "",
        "## 一、HarmonyOS 官方 UX 设计指南（doccenter-ux-design，全量 168 篇）",
        "",
    ]

    grouped: dict[str, list[dict[str, Any]]] = {}
    for rec in design_records:
        top = rec["category_path"][0] if rec["category_path"] else "其他"
        grouped.setdefault(top, []).append(rec)

    for top_cat, recs in grouped.items():
        lines.append(f"### {top_cat}（{len(recs)} 篇）")
        lines.append("")
        for rec in recs:
            rel_from_docs = Path(rec["relative_path"]).relative_to("docs").as_posix()
            sub_label = " / ".join(rec["category_path"][1:]) if len(rec["category_path"]) > 1 else rec["title"]
            lines.append(
                f"- [{sub_label}](./{rel_from_docs}) · `{rec['object_id']}` "
                f"({rec['chars']} 字, {rec['images']} 图, {rec['source_format']})"
            )
        lines.append("")

    lines.extend(
        [
            "---",
            "",
            f"## 二、HarmonyOS 7 沉浸光感、HDS 视效与系统材质技术规范（{len(immersive_records)} 篇，`harmonyos-guides` + `harmonyos-references`）",
            "",
        ]
    )
    for rec in immersive_records:
        rel_from_docs = Path(rec["relative_path"]).relative_to("docs").as_posix()
        lines.append(
            f"- [{rec['title']}](./{rel_from_docs}) · `{rec['catalog']}/{rec['object_id']}` "
            f"({rec['chars']} 字, {rec['images']} 图, {rec['source_format']})"
        )
    lines.append("")

    (DOCS_DIR / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync official Huawei HarmonyOS design docs.")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent download workers (default: 8)")
    parser.add_argument("--limit", type=int, default=0, help="Limit number of UX design docs (0 = all)")
    parser.add_argument(
        "--specs-only",
        action="store_true",
        help="Only re-sync Immersive Light / HDS specs and keep existing UX design guides from manifest.json",
    )
    args = parser.parse_args()

    synced_at = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    design_records: list[dict[str, Any]] = []
    manifest_path = DOCS_DIR / "manifest.json"
    if args.specs_only and manifest_path.exists():
        existing = json.loads(manifest_path.read_text(encoding="utf-8"))
        design_records = existing.get("design_guides", [])
        print(f"[1-2/4] Reusing {len(design_records)} archived UX design guides (--specs-only)...")
    else:
        print("[1/4] Fetching official doccenter-ux-design catalog tree...")
        tree_resp = http_post_json(
            f"{API_BASE}/getCatalogTree",
            {
                "catalogName": "design-guides",
                "objectId": "design-concepts-0000001795698445",
                "language": "cn",
                "showHide": "0",
            },
            referer="https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-concepts-0000001795698445",
        )
        if tree_resp.get("code") != 0 or not tree_resp.get("value"):
            print("ERROR: Failed to fetch catalog tree:", tree_resp, file=sys.stderr)
            return 1

        items = collect_design_guide_items(tree_resp["value"])
        if args.limit > 0:
            items = items[: args.limit]
        print(f"[2/4] Syncing {len(items)} official UX design guide documents (workers={args.workers})...")

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            futs = [pool.submit(fetch_design_guide_doc, item, synced_at) for item in items]
            for idx, fut in enumerate(futs, 1):
                rec = fut.result()
                design_records.append(rec)
                if idx % 25 == 0 or idx == len(items):
                    print(f"      UX guides progress: {idx}/{len(items)}")

    print(f"[3/4] Syncing {len(IMMERSIVE_AND_HDS_SPECS)} Immersive Light / HDS / API Reference specs...")
    immersive_records: list[dict[str, Any]] = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=min(args.workers, 6)) as pool:
        futs = [
            pool.submit(fetch_immersive_spec_doc, catalog, slug, title, synced_at)
            for catalog, slug, title in IMMERSIVE_AND_HDS_SPECS
        ]
        for fut in futs:
            immersive_records.append(fut.result())

    print("[4/4] Writing docs/manifest.json and docs/INDEX.md...")
    manifest = {
        "synced_at": synced_at,
        "portal_url": "https://developer.huawei.com/consumer/cn/design",
        "ux_design_root": "https://developer.huawei.com/consumer/cn/doc/doccenter-ux-design/design-concepts-0000001795698445",
        "counts": {
            "design_guides": len(design_records),
            "immersive_light_specs": len(immersive_records),
            "total": len(design_records) + len(immersive_records),
            "official_md": sum(1 for r in design_records + immersive_records if r["source_format"] == "official-md"),
            "api_html_to_md": sum(1 for r in design_records + immersive_records if r["source_format"] == "api-html-to-md"),
            "missing": sum(1 for r in design_records + immersive_records if r["source_format"] == "stub-missing"),
        },
        "design_guides": design_records,
        "immersive_light_specs": immersive_records,
    }
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "manifest.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    write_index_markdown(design_records, immersive_records, synced_at)

    print("DONE!", json.dumps(manifest["counts"], ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
