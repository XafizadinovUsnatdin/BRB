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
from app.models.tables import LvContentChunks, LvExtractedContent
from app.services.vectorize import generate_embedding
from extractor.chunker import chunk_text


def main() -> None:
    parser = argparse.ArgumentParser(description="Re-chunk existing extracted contents and (optionally) re-embed them.")
    parser.add_argument("--no-embed", action="store_true", help="Don't generate embeddings, only re-chunk.")
    parser.add_argument("--limit", type=int, default=0, help="Process only the first N contents (0 = all).")
    args = parser.parse_args()

    session: Session = SessionLocal()
    try:
        q = session.query(LvExtractedContent).order_by(LvExtractedContent.id.asc())
        if args.limit and args.limit > 0:
            q = q.limit(args.limit)
        contents = q.all()

        total_chunks = 0
        embedded = 0

        for content in contents:
            session.query(LvContentChunks).filter(LvContentChunks.content_id == content.id).delete(
                synchronize_session=False
            )
            session.flush()

            rubric = content.page.rubric_name if content.page else ""
            page_name = content.page.name if content.page else ""
            chunks = chunk_text(content.content_text or "", rubric=rubric or "", page_name=page_name or "")

            for ch in chunks:
                emb_json = None
                if not args.no_embed:
                    emb = generate_embedding(ch, task="document")
                    if emb is not None:
                        emb_json = json.dumps(emb)
                        embedded += 1

                session.add(
                    LvContentChunks(
                        content_id=content.id,
                        chunk_text=ch,
                        content_size_bytes=len(ch.encode("utf-8")),
                        embedding=emb_json,
                    )
                )
                total_chunks += 1

            session.commit()
            print(f"content_id={content.id} -> chunks={len(chunks)}")

        print(f"done contents={len(contents)} chunks={total_chunks} embedded={embedded}")
    finally:
        session.close()


if __name__ == "__main__":
    main()
