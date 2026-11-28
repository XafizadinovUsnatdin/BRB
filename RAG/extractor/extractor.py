from __future__ import annotations

import httpx
import trafilatura
from bs4 import BeautifulSoup

from extractor.normalizer import normalize_text


def scrape_page(url: str, css_selector: str | None = None) -> dict:
    resp = httpx.get(url, timeout=30, follow_redirects=True)
    resp.raise_for_status()

    html = resp.text
    soup = BeautifulSoup(html, "lxml")

    title_tag = soup.find("title")
    title = title_tag.get_text(strip=True) if title_tag else ""

    if css_selector:
        elements = soup.select(css_selector)
        content_text = "\n".join(el.get_text() for el in elements)
    else:
        content_text = trafilatura.extract(html, url=url, include_comments=False) or ""

    content_text = normalize_text(content_text)
    return {"url": url, "title": title, "content_text": content_text}

