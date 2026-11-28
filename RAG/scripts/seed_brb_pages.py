from __future__ import annotations

import argparse
import sys
from pathlib import Path
from urllib.parse import urljoin, urlparse

import httpx
from bs4 import BeautifulSoup
from sqlalchemy.orm import Session

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from app.database import SessionLocal
from app.models.tables import LvSites, LvTargetPages


def _is_probably_html_path(path: str) -> bool:
    lowered = path.lower()
    blocked_ext = (
        ".pdf",
        ".png",
        ".jpg",
        ".jpeg",
        ".gif",
        ".svg",
        ".webp",
        ".css",
        ".js",
        ".zip",
        ".rar",
        ".7z",
        ".doc",
        ".docx",
        ".xls",
        ".xlsx",
        ".ppt",
        ".pptx",
    )
    return not lowered.endswith(blocked_ext)


def _discover_links(sitemap_url: str, base_url: str, limit: int) -> list[tuple[str, str]]:
    resp = httpx.get(
        sitemap_url,
        timeout=30,
        follow_redirects=True,
        headers={"User-Agent": "brb-rag-bot/0.1"},
    )
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "lxml")

    base = urlparse(base_url)
    seen: set[str] = set()
    out: list[tuple[str, str]] = []

    for a in soup.select("a[href]"):
        href = (a.get("href") or "").strip()
        if not href or href.startswith("#") or href.startswith("mailto:") or href.startswith("tel:"):
            continue

        abs_url = urljoin(base_url, href)
        u = urlparse(abs_url)
        if u.scheme not in ("http", "https"):
            continue
        if u.netloc and u.netloc != base.netloc:
            continue

        path = u.path or "/"
        if not _is_probably_html_path(path):
            continue

        rel = path
        if rel in seen:
            continue
        seen.add(rel)

        name = a.get_text(" ", strip=True) or rel
        out.append((name[:200], rel))
        if len(out) >= limit:
            break

    return out


def main() -> None:
    parser = argparse.ArgumentParser(description="Seed BRB pages from the public site map.")
    parser.add_argument("--site-name", default="BRB Bank")
    parser.add_argument("--base-url", default="https://brb.uz")
    parser.add_argument(
        "--sitemap-url",
        action="append",
        default=["https://brb.uz/ru/karta-saita", "https://brb.uz/saytning-xaritasi"],
        help="May be provided multiple times.",
    )
    parser.add_argument("--limit", type=int, default=250)
    args = parser.parse_args()

    session: Session = SessionLocal()
    try:
        site = (
            session.query(LvSites)
            .filter(LvSites.base_url == args.base_url.rstrip("/"))
            .one_or_none()
        )
        if site is None:
            site = LvSites(name=args.site_name, base_url=args.base_url.rstrip("/"))
            session.add(site)
            session.flush()

        merged: dict[str, str] = {}
        for sm in args.sitemap_url:
            for name, rel in _discover_links(sm, site.base_url, limit=args.limit):
                merged.setdefault(rel, name)
        links = [(name, rel) for rel, name in merged.items()]
        links = links[: args.limit]
        if not links:
            print("No links discovered.")
            return

        existing = {
            r[0]
            for r in session.query(LvTargetPages.relative_url)
            .filter(LvTargetPages.site_id == site.id)
            .all()
            if r[0]
        }

        created = 0
        for name, rel in links:
            if rel in existing:
                continue
            session.add(LvTargetPages(site_id=site.id, name=name, relative_url=rel))
            created += 1

        session.commit()
        print(f"Seeded site_id={site.id}. Added pages={created}. Total discovered={len(links)}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
