from __future__ import annotations

import argparse
import sys
from pathlib import Path

from sqlalchemy.orm import Session

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT) not in sys.path:
    sys.path.insert(0, str(_ROOT))

from app.database import SessionLocal
from app.models.tables import LvSites, LvTargetPages


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--site-name", required=True)
    parser.add_argument("--base-url", required=True)
    parser.add_argument(
        "--page",
        action="append",
        default=[],
        help="Format: PageName|RelativeUrl|OptionalCssSelector",
    )
    args = parser.parse_args()

    session: Session = SessionLocal()
    try:
        site = LvSites(name=args.site_name, base_url=args.base_url.rstrip("/"))
        session.add(site)
        session.flush()

        for p in args.page:
            parts = p.split("|")
            name = (parts[0] if len(parts) > 0 else "").strip()
            rel = (parts[1] if len(parts) > 1 else "").strip() or None
            css = (parts[2] if len(parts) > 2 else "").strip() or None
            if not name:
                continue
            session.add(LvTargetPages(site_id=site.id, name=name, relative_url=rel, css_selector=css))

        session.commit()
        print(f"Created site id={site.id} with {len(args.page)} pages")
    finally:
        session.close()


if __name__ == "__main__":
    main()
