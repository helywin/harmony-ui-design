#!/usr/bin/env python3
"""
Optional offline image archiver for docs/.

Scans all archived Markdown files under docs/ for official Huawei CDN images,
downloads them into docs/images/<hash>.<ext>, and optionally rewrites links
in Markdown files to local relative paths.

Zero external dependencies (Python 3.10+ stdlib only).
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import os
import re
import urllib.parse
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = REPO_ROOT / "docs"
IMAGES_DIR = DOCS_DIR / "images"

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    ),
    "Referer": "https://developer.huawei.com/",
}

IMG_PATTERN = re.compile(r"!\[([^\]]*)\]\((https?://[^)\s]+)(?:\s+\"[^\"]*\")?\)")


def guess_ext(url: str) -> str:
    path = urllib.parse.urlparse(url).path.lower()
    for ext in (".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"):
        if path.endswith(ext):
            return ext
    return ".png"


def download_one(url: str) -> tuple[str, Path | None]:
    digest = hashlib.sha256(url.encode("utf-8")).hexdigest()[:16]
    ext = guess_ext(url)
    target = IMAGES_DIR / f"{digest}{ext}"
    if target.exists() and target.stat().st_size > 0:
        return url, target
    try:
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req, timeout=30) as resp:
            data = resp.read()
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        return url, target
    except Exception:
        return url, None


def main() -> int:
    parser = argparse.ArgumentParser(description="Download official CDN images referenced in docs/.")
    parser.add_argument("--workers", type=int, default=8, help="Concurrent download workers")
    parser.add_argument("--rewrite", action="store_true", help="Rewrite Markdown image URLs to local relative paths")
    args = parser.parse_args()

    md_files = sorted(DOCS_DIR.rglob("*.md"))
    urls: set[str] = set()
    for md in md_files:
        text = md.read_text(encoding="utf-8", errors="ignore")
        for m in IMG_PATTERN.finditer(text):
            urls.add(m.group(2))

    print(f"Found {len(urls)} unique CDN image URLs across {len(md_files)} Markdown files.")
    mapping: dict[str, Path] = {}
    failed = 0

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        for idx, (url, local_path) in enumerate(pool.map(download_one, sorted(urls)), 1):
            if local_path:
                mapping[url] = local_path
            else:
                failed += 1
            if idx % 100 == 0 or idx == len(urls):
                print(f"  Progress: {idx}/{len(urls)} (ok={len(mapping)}, failed={failed})")

    if args.rewrite and mapping:
        rewritten_files = 0
        for md in md_files:
            text = md.read_text(encoding="utf-8", errors="ignore")

            def repl(m: re.Match[str]) -> str:
                alt, url = m.group(1), m.group(2)
                if url in mapping:
                    rel = os.path.relpath(mapping[url], md.parent).replace("\\", "/")
                    return f"![{alt}]({rel})"
                return m.group(0)

            new_text = IMG_PATTERN.sub(repl, text)
            if new_text != text:
                md.write_text(new_text, encoding="utf-8")
                rewritten_files += 1
        print(f"Rewrote image references in {rewritten_files} Markdown files.")

    print(f"Done. Local images stored in {IMAGES_DIR} ({len(mapping)} saved, {failed} failed).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
