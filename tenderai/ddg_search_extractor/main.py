import json
import re
import asyncio
import html
import httpx
from urllib.parse import parse_qs, unquote, urlparse
from typing import Any

# Regular expressions for extraction
_DDG_LINK_RE = re.compile(
    r"<a(?=[^>]*\bclass=['\"]result-link['\"])(?=[^>]*\bhref=['\"]([^'\"]+)['\"])[^>]*>(.*?)</a>",
    re.IGNORECASE | re.DOTALL,
)
_DDG_SNIPPET_RE = re.compile(
    r"<td[^>]*class=['\"]result-snippet['\"][^>]*>(.*?)</td>",
    re.IGNORECASE | re.DOTALL,
)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_WS_RE = re.compile(r"\s+")
_CYRILLIC_CHAR_RE = re.compile("[\u0400-\u04FF]")


def _choose_answer_language(text: str) -> str:
    """
    Returns "ru" for Cyrillic queries, otherwise "uz".
    """
    return "ru" if _CYRILLIC_CHAR_RE.search(text or "") else "uz"


def _strip_html(value: str) -> str:
    if not value:
        return ""
    value = re.sub(r"<br\s*/?>", "\n", value, flags=re.IGNORECASE)
    value = _HTML_TAG_RE.sub(" ", value)
    value = html.unescape(value)
    value = _WS_RE.sub(" ", value)
    return value.strip()


def _decode_duckduckgo_redirect(href: str) -> str:
    href = html.unescape((href or "").strip())
    if not href:
        return ""

    if href.startswith("//"):
        href = "https:" + href

    try:
        parsed = urlparse(href)
        qs = parse_qs(parsed.query)
        uddg = qs.get("uddg", [None])[0]
        if isinstance(uddg, str) and uddg.strip():
            return unquote(uddg.strip())
    except Exception:
        pass

    return href


USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.2.1 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36 Edg/121.0.0.0",
]


async def duckduckgo_lite_search(query: str, lang: str, max_results: int = 8) -> list[dict[str, str]]:
    if not query.strip():
        return []

    url = "https://lite.duckduckgo.com/lite/"
    import random

    timeout = httpx.Timeout(30.0, connect=10.0)
    html_text = ""
    
    # Prioritize localized region in search
    kl = "ru-ru" if lang == "ru" else "uz-uz"

    async with httpx.AsyncClient(timeout=timeout) as client:
        for attempt in range(3):
            ua = random.choice(USER_AGENTS)
            headers = {"User-Agent": ua}
            try:
                response = await client.get(url, params={"q": query, "kl": kl}, headers=headers, follow_redirects=True)
                if response.status_code == 200:
                    html_text = response.text or ""
                    break
                if response.status_code in {202, 429, 503}:
                    await asyncio.sleep(2.0 + attempt * 2.0)
                    continue
            except (httpx.HTTPError, httpx.TimeoutException):
                await asyncio.sleep(1.5 + attempt * 1.5)
                continue

    if not html_text:
        return []

    results: list[dict[str, str]] = []
    seen: set[str] = set()

    for match in _DDG_LINK_RE.finditer(html_text):
        href = match.group(1) or ""
        title = _strip_html(match.group(2) or "")

        target_url = _decode_duckduckgo_redirect(href)
        if not target_url or target_url in seen:
            continue
        seen.add(target_url)

        tail = html_text[match.end() : match.end() + 2500]
        snippet = ""
        snip_match = _DDG_SNIPPET_RE.search(tail)
        if snip_match:
            snippet = _strip_html(snip_match.group(1) or "")

        results.append({"title": title or target_url, "uri": target_url, "snippet": snippet})
        if len(results) >= max(1, min(max_results, 15)):
            break

    return results


_YAHOO_RU_RE = re.compile(r"/RU=([^/]+)/", re.IGNORECASE)
_YAHOO_TITLE_RE = re.compile(
    r'<div class="compTitle[^>]*>.*?href="([^"]+)"[^>]*>.*?<span[^>]*>(.*?)</span>',
    re.IGNORECASE | re.DOTALL,
)
_YAHOO_SNIPPET_RE = re.compile(
    r'class="[^"]*compText[^"]*"[^>]*>.*?<p[^>]*>(.*?)</p>',
    re.IGNORECASE | re.DOTALL,
)


def _decode_yahoo_url(href: str) -> str:
    """Extract real destination URL from Yahoo redirect path /RU=encoded_url/."""
    m = _YAHOO_RU_RE.search(href)
    if m:
        try:
            return unquote(m.group(1))
        except Exception:
            pass
    return href


async def yahoo_search(query: str, max_results: int = 8) -> list[dict[str, str]]:
    if not query.strip():
        return []

    url = "https://search.yahoo.com/search"
    import random

    timeout = httpx.Timeout(30.0, connect=10.0)
    results = []

    async with httpx.AsyncClient(timeout=timeout) as client:
        ua = random.choice(USER_AGENTS)
        headers = {"User-Agent": ua}
        try:
            response = await client.get(url, params={"p": query}, headers=headers, follow_redirects=True)
            if response.status_code != 200:
                return []

            html_text = response.text or ""
            seen: set[str] = set()

            for match in _YAHOO_TITLE_RE.finditer(html_text):
                href = match.group(1) or ""
                title_raw = match.group(2) or ""
                title = _strip_html(title_raw).strip()

                target_url = _decode_yahoo_url(href)
                if not target_url or 'yahoo' in target_url or target_url in seen:
                    continue
                seen.add(target_url)

                tail = html_text[match.end(): match.end() + 2000]
                snippet = ""
                snip_match = _YAHOO_SNIPPET_RE.search(tail)
                if snip_match:
                    snippet = _strip_html(snip_match.group(1)).strip()

                results.append({"title": title or target_url, "uri": target_url, "snippet": snippet})
                if len(results) >= max_results:
                    break
        except Exception:
            pass

    return results


def _extract_meta_description(html_text: str) -> str:
    if not html_text:
        return ""
    match = re.search(
        r"<meta[^>]+name=[\"']description[\"'][^>]+content=[\"']([^\"']+)[\"']",
        html_text,
        flags=re.IGNORECASE,
    )
    return _strip_html(match.group(1)) if match else ""


# Shopping/E-commerce noise keywords to filter out of technical specs
_SHOPPING_KEYWORDS = {
    # Russian
    "доставка", "доставке", "оплата", "оплате", "оплатить", "оплаты", "самовывоз", "курьер", "гарантия", "гарантии",
    "корзина", "купить", "цена", "цены", "заказ", "заказать", "возврат", "кредит", "рассрочка", "карта", "карты", "картой",
    "наличии", "склад", "руб", "рублей", "коп", "копеек", "ндс", "курьерская", "интернет-магазин", "ассортимент", "отзывы",
    # Uzbek
    "dostavka", "yetkazib", "to'lov", "tolov", "kafolat", "sotib", "narx", "buyurtma", "savatcha", "karta", "kartasi",
    "do'kon", "dokon", "ombor", "so'm", "som",
    # English
    "delivery", "shipping", "payment", "warranty", "guarantee", "price", "cart", "checkout", 
    "buy", "order", "refund", "cashback", "in stock", "vat", "store", "usd", "eur", "add to", "card"
}

def _is_shopping_noise(key: str, value: str) -> bool:
    text = f"{key.lower()} {value.lower()}"
    # Check if any forbidden keyword appears as a whole word or substring
    for word in _SHOPPING_KEYWORDS:
        if word in text:
            return True
    return False

def _extract_spec_pairs_from_html(html_text: str, max_pairs: int = 15) -> list[tuple[str, str]]:
    if not html_text:
        return []

    pairs: list[tuple[str, str]] = []

    # Strategy 1: Table Rows (tr) with 2 or 3 cells (common in Wikipedia, GSMArena, and general tables)
    for row in re.findall(r"<tr[^>]*>.*?</tr>", html_text, flags=re.IGNORECASE | re.DOTALL):
        cells = re.findall(r"<(?:td|th)[^>]*>(.*?)</(?:td|th)>", row, flags=re.IGNORECASE | re.DOTALL)
        if 2 <= len(cells) <= 3:
            key = _strip_html(cells[0]).strip()
            value = _strip_html(cells[1]).strip()

            if not key or not value:
                continue
            if len(key) > 50 or len(value) > 300:
                continue
            if _is_shopping_noise(key, value):
                continue
            value_words = value.split()
            if len(value_words) == 1 and not any(ch.isdigit() for ch in value) and not any(ch in value for ch in [".", ",", "%", "-", "/"]):
                continue
            if key.lower() == value.lower():
                continue
            pairs.append((key, value))
            if len(pairs) >= max_pairs:
                break

    # Strategy 2: definition lists (dl/dt/dd)
    if len(pairs) < 6:
        dt_dd_matches = re.findall(r"<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>", html_text, flags=re.IGNORECASE | re.DOTALL)
        for dt, dd in dt_dd_matches:
            key = _strip_html(dt).strip()
            value = _strip_html(dd).strip()
            if key and value and len(key) <= 50 and len(value) <= 300:
                if _is_shopping_noise(key, value):
                    continue
                key_lower = key.lower()
                if not any(p[0].lower() == key_lower for p in pairs):
                    pairs.append((key, value))
            if len(pairs) >= max_pairs:
                break

    # Strategy 3: Bold keys in lists or divs (e.g., <li><b>Key:</b> Value</li>)
    if len(pairs) < 6:
        bold_key_matches = re.findall(
            r"<(?:li|p|div)[^>]*>\s*<(?:strong|b)[^>]*>([^<]+):?\s*</(?:strong|b)>\s*([^<]+)",
            html_text,
            flags=re.IGNORECASE
        )
        for key, value in bold_key_matches:
            key = key.strip().rstrip(":")
            value = value.strip()
            if key and value and len(key) <= 50 and len(value) <= 200:
                if _is_shopping_noise(key, value):
                    continue
                key_lower = key.lower()
                if not any(p[0].lower() == key_lower for p in pairs):
                    pairs.append((key, value))
            if len(pairs) >= max_pairs:
                break

    return pairs


async def _fetch_and_extract_url(client: httpx.AsyncClient, url: str) -> dict[str, Any]:
    domain = urlparse(url).netloc
    try:
        response = await client.get(
            url,
            headers={
                "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
            },
            follow_redirects=True,
        )
        if response.status_code == 200:
            html_text = response.text or ""
            desc = _extract_meta_description(html_text)
            pairs = _extract_spec_pairs_from_html(html_text, max_pairs=15)
            return {
                "success": True,
                "status": "Muvaffaqiyatli",
                "description": desc,
                "pairs": pairs,
                "url": url,
                "domain": domain
            }
        else:
            return {
                "success": False,
                "status": f"Bloklandi (Status: {response.status_code})",
                "description": "",
                "pairs": [],
                "url": url,
                "domain": domain
            }
    except httpx.TimeoutException:
        return {
            "success": False,
            "status": "Vaqt tugadi (Timeout)",
            "description": "",
            "pairs": [],
            "url": url,
            "domain": domain
        }
    except Exception as e:
        return {
            "success": False,
            "status": f"Xatolik ({type(e).__name__})",
            "description": "",
            "pairs": [],
            "url": url,
            "domain": domain
        }


def _rank_url(url: str, lang: str) -> int:
    """Prioritizes local domains (.uz, .ru) based on query language."""
    domain = urlparse(url).netloc.lower()
    if lang == "uz":
        if domain.endswith(".uz") or ".uz/" in url:
            return 0
        if domain.endswith(".ru") or domain.endswith(".su") or ".ru/" in url:
            return 1
    else:
        if domain.endswith(".ru") or domain.endswith(".su") or ".ru/" in url:
            return 0
        if domain.endswith(".uz") or ".uz/" in url:
            return 1
    return 2


async def call_free_search_grounded_answer(user_query: str) -> dict[str, Any]:
    """
    Uses DuckDuckGo Lite search + Yahoo search, prioritizes Russian/Uzbek domains,
    and extracts characteristics without machine translation.
    """
    lang = _choose_answer_language(user_query)
    results = []

    try:
        results = await duckduckgo_lite_search(user_query, lang, max_results=8)
    except Exception:
        pass

    if not results:
        try:
            results = await yahoo_search(user_query, max_results=8)
        except Exception:
            pass

    # Sort results to prioritize .uz and .ru domains first
    results = sorted(results, key=lambda r: _rank_url(r.get("uri", ""), lang))
    sources = [{"title": r["title"], "uri": r["uri"]} for r in results if r.get("uri")]

    scanned_sources_count = 0
    all_pairs: dict[str, str] = {}
    descriptions: list[str] = []
    source_details = []

    if results:
        urls_to_fetch = [r["uri"] for r in results[:8] if r.get("uri")]
        timeout = httpx.Timeout(20.0, connect=10.0)
        async with httpx.AsyncClient(timeout=timeout) as client:
            tasks = [_fetch_and_extract_url(client, url) for url in urls_to_fetch]
            page_results = await asyncio.gather(*tasks)

        for pr in page_results:
            source_details.append({
                "url": pr["url"],
                "domain": pr["domain"],
                "success": pr["success"],
                "status": pr["status"]
            })
            if pr["success"]:
                scanned_sources_count += 1
                if pr["description"].strip():
                    descriptions.append(pr["description"].strip())
                for key, val in pr["pairs"]:
                    norm_key = key.strip()
                    norm_key_lower = norm_key.lower()
                    if norm_key_lower not in {k.lower() for k in all_pairs.keys()}:
                        all_pairs[norm_key] = val.strip()

    description = ""
    if descriptions:
        description = max(descriptions, key=len)

    if not description:
        for r in results:
            snippet = (r.get("snippet") or "").strip()
            if snippet:
                description = snippet
                break

    bullets: list[str] = []
    for k, v in all_pairs.items():
        bullets.append(f"{k}: {v}")

    # Supplement bullets with snippets if details are sparse
    if len(bullets) < 8:
        for r in sorted(results, key=lambda x: len(x.get("snippet") or ""), reverse=True):
            snippet = (r.get("snippet") or "").strip()
            if not snippet:
                continue
            snippet_lower = snippet.lower()
            if not any(snippet_lower in b.lower() or b.lower() in snippet_lower for b in bullets):
                bullets.append(snippet)
            if len(bullets) >= 10:
                break

    description = (description or "").strip()
    if not description:
        description = (
            "Internetdan mos manbalar topilmadi yoki bloklandi."
            if lang == "uz"
            else "Не удалось найти подходящие источники в интернете или доступ ограничен."
        )

    # Clean and cap bullets
    seen_bullets: set[str] = set()
    clean_bullets: list[str] = []
    for b in bullets:
        b = b.strip()
        b_lower = b.lower()
        if b and b_lower not in seen_bullets:
            seen_bullets.add(b_lower)
            clean_bullets.append(b)
    clean_bullets = clean_bullets[:15]

    heading = "Asosiy xarakteristikalar:" if lang == "uz" else "Основные характеристики:"
    answer_lines = [description, "", heading]
    if clean_bullets:
        answer_lines.extend([f"- {b}" for b in clean_bullets])
    else:
        answer_lines.append("- Ma'lumot topilmadi." if lang == "uz" else "- Данные не найдены.")

    return {
        "query": user_query,
        "answer_text": "\n".join(answer_lines).strip(),
        "sources": sources[:12],
        "model": None,
        "provider": "free_search",
        "scanned_sources_count": scanned_sources_count,
        "total_sources_found": len(sources),
        "source_details": source_details
    }


def main():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    if len(sys.argv) < 2:
        print("Foydalanish: python main.py \"mahsulot yoki xizmat nomi\"")
        print("Masalan: python main.py \"TP-Link TL-SG108S\"")
        sys.exit(1)

    query = sys.argv[1]
    print(f"Qidirilmoqda: {query}...\n")

    try:
        result = asyncio.run(call_free_search_grounded_answer(query))

        print("=" * 60)
        print("NATIJA:")
        print("=" * 60)
        print(result["answer_text"])
        print("=" * 60)

        print("\nTOPILGAN MANBALAR:")
        print("-" * 60)
        for i, source in enumerate(result["sources"], 1):
            print(f"  {i}. {source['title']}")
            print(f"     {source['uri']}")

        print("\nMANBALAR TAHLIL HISOBOTI:")
        print("-" * 60)
        details = result.get("source_details", [])
        for d in details:
            icon = "[OK]" if d["success"] else "[--]"
            print(f"  {icon}  {d['domain']:35s} => {d['status']}")

        total = result.get("total_sources_found", 0)
        scanned = result.get("scanned_sources_count", 0)
        blocked = len(details) - scanned

        print("-" * 60)
        print(f"  Jami qidiruv natijalari :  {total}")
        print(f"  Tahlil qilishga urinildi:  {len(details)}")
        print(f"  Muvaffaqiyatli o'qildi  :  {scanned}")
        print(f"  Bloklangan / xatolik    :  {blocked}")
        print("=" * 60)

    except Exception as e:
        print(f"Xatolik yuz berdi: {e}")


if __name__ == "__main__":
    main()
