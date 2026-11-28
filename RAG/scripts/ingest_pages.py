from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from sqlalchemy.orm import Session

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from app.database import SessionLocal
from app.models.tables import LvContentChunks, LvExtractedContent, LvTargetPages
from app.services.vectorize import generate_embedding
from extractor.chunker import chunk_text
from extractor.extractor import scrape_page


def _full_url(base_url: str, relative_url: str | None) -> str:
    if not relative_url:
        return base_url
    if relative_url.startswith("http://") or relative_url.startswith("https://"):
        return relative_url
    return base_url.rstrip("/") + "/" + relative_url.lstrip("/")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="Re-ingest pages even if content already exists.")
    args = parser.parse_args()

    session: Session = SessionLocal()
    try:
        pages = (
            session.query(LvTargetPages)
            .join(LvTargetPages.site)
            .order_by(LvTargetPages.id.asc())
            .all()
        )
        if not pages:
            print("No pages found. Add pages first with scripts/add_site_and_pages.py")
            return

        for page in pages:
            url = _full_url(page.site.base_url, page.relative_url)
            print(f"Scraping: {url}")
            if not args.force:
                exists = (
                    session.query(LvExtractedContent.id)
                    .filter(LvExtractedContent.page_id == page.id)
                    .first()
                )
                if exists:
                    print("  -> already ingested, skipped")
                    continue
            try:
                data = scrape_page(url, css_selector=page.css_selector)
            except Exception as exc:
                print(f"  -> scrape error: {exc}")
                continue
            if not data["content_text"]:
                print("  -> empty content, skipped")
                continue

            content = LvExtractedContent(
                page_id=page.id,
                url=data["url"],
                title=data["title"],
                content_text=data["content_text"],
            )
            session.add(content)
            session.flush()

            chunks = chunk_text(data["content_text"], rubric=page.rubric_name or "", page_name=page.name)
            for ch in chunks:
                emb = generate_embedding(ch, task="document")
                emb_json = json.dumps(emb) if emb is not None else None
                session.add(
                    LvContentChunks(
                        content_id=content.id,
                        chunk_text=ch,
                        content_size_bytes=len(ch.encode("utf-8")),
                        embedding=emb_json,
                    )
                )

            session.commit()
            print(f"  -> stored content_id={content.id}, chunks={len(chunks)}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
