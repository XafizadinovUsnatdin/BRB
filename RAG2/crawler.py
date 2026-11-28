'''import json
import time
import hashlib
from urllib.parse import urljoin, urlparse

import httpx
import trafilatura
from bs4 import BeautifulSoup

from embedding import generate_embedding
from db import get_connection


BASE_URL = "https://brb.uz"
MAX_PAGES = 100
SLEEP_SECONDS = 1


START_URLS = [
    "https://brb.uz",
    "https://brb.uz/jismoniy-shaxslarga",
    "https://brb.uz/jismoniy-shaxslarga/kreditlar",
    "https://brb.uz/jismoniy-shaxslarga/kreditlar/avtokredit-0",
    "https://brb.uz/jismoniy-shaxslarga/kreditlar/avtokredit",
    "https://brb.uz/jismoniy-shaxslarga/kreditlar/milliy-avto-krediti",
    "https://brb.uz/jismoniy-shaxslarga/kreditlar/onlayn-mikroqarz",
    "https://brb.uz/jismoniy-shaxslarga/kreditlar/mikroqarz",
    "https://brb.uz/jismoniy-shaxslarga/kartalar",
    "https://brb.uz/jismoniy-shaxslarga/ipoteka",
    "https://brb.uz/depozitlar",
    "https://brb.uz/kreditlar",
    "https://brb.uz/kreditlar/murabaha",
    "https://brb.uz/kreditlar/oson-madad-krediti",
    "https://brb.uz/brb-biznes",
    "https://brb.uz/korporativ-mijozlarga",
    "https://brb.uz/bank-ofislari-va-bankomatlar",
    "https://brb.uz/boglanish",
]


IMPORTANT_KEYWORDS = [
    "kredit",
    "avtokredit",
    "milliy-avto",
    "mikroqarz",
    "ipoteka",
    "depozit",
    "omonat",
    "karta",
    "kartalar",
    "card",
    "ilova",
    "mobile",
    "jismoniy-shaxslarga",
    "korporativ",
    "biznes",
    "tarif",
    "boglanish",
    "bank-ofislari",
    "bankomat",
]


SKIP_KEYWORDS = [
    "tender",
    "yangiliklar",
    "vakansiya",
    "bosh-ish-orinlari",
    "aksiyodarlar",
    "investorlar",
    "ichki-nazorat",
    "saytdan-foydalanish",
    "murojaat",
    "virtual-qabulxona",
]


def is_brb_link(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.netloc in ["brb.uz", "www.brb.uz"]


def clean_url(url: str) -> str:
    url = url.split("#")[0]
    url = url.split("?")[0]
    return url.rstrip("/")


def is_important_link(url: str) -> bool:
    url_lower = url.lower()

    if any(skip in url_lower for skip in SKIP_KEYWORDS):
        return False

    return any(keyword in url_lower for keyword in IMPORTANT_KEYWORDS)


def get_links(html, current_url):
    soup = BeautifulSoup(html, "lxml")
    links = set()

    for a in soup.find_all("a", href=True):
        href = a["href"]

        if href.startswith("tel:") or href.startswith("mailto:"):
            continue

        full_url = urljoin(current_url, href)
        full_url = clean_url(full_url)

        if is_brb_link(full_url) and is_important_link(full_url):
            links.add(full_url)

    return list(links)


def normalize_text(text) :
    text = text.replace("\r", "")
    text = text.replace("\xa0", " ")
    text = text.replace("\u200b", "")

    lines = [line.strip() for line in text.splitlines()]
    lines = [line for line in lines if line]

    return "\n".join(lines).strip()


def scrape_text(url: str):
    try:
        response = httpx.get(
            url,
            timeout=30,
            follow_redirects=True,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        html = response.text

        text = trafilatura.extract(
            html,
            include_comments=False,
            include_tables=True,
        ) or ""

        text = normalize_text(text)

        soup = BeautifulSoup(html, "lxml")
        title_tag = soup.find("title")
        title = title_tag.get_text(strip=True) if title_tag else url

        return html, title, text

    except Exception as e:
        print("❌ Xato:", url, e)
        return None, None, None


def chunk_text(text: str, chunk_size=900, overlap=120) -> list[str]:
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end].strip()

        if len(chunk) > 80:
            chunks.append(chunk)

        start = end - overlap

    return chunks


def chunk_hash(text: str) -> str:
    return hashlib.md5(text.encode("utf-8")).hexdigest()


def chunk_exists(cursor, text_hash: str) -> bool:
    cursor.execute(
        "SELECT 1 FROM brb_chunks WHERE text_hash = %s LIMIT 1",
        (text_hash,)
    )
    return cursor.fetchone() is not None


def save_chunks(url: str, title: str, chunks: list[str]):
    conn = get_connection()
    cursor = conn.cursor()

    saved = 0

    for chunk in chunks:
        h = chunk_hash(chunk)

        if chunk_exists(cursor, h):
            continue

        vector = generate_embedding(chunk)

        cursor.execute(
            """
            INSERT INTO brb_chunks (url, title, chunk_text, embedding, text_hash)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (
                url,
                title,
                chunk,
                json.dumps(vector),
                h
            )
        )

        saved += 1

    conn.commit()
    cursor.close()
    conn.close()

    return saved


def crawl():
    visited = set()
    queue = []

    for url in START_URLS:
        clean = clean_url(url)
        if clean not in queue:
            queue.append(clean)

    while queue and len(visited) < MAX_PAGES:
        url = queue.pop(0)

        if url in visited:
            continue

        print("\n🌐 Scraping:", url)

        html, title, text = scrape_text(url)
        visited.add(url)

        if not html:
            continue

        links = get_links(html, url)

        for link in links:
            if link not in visited and link not in queue:
                queue.append(link)

        if text and len(text) > 100:
            chunks = chunk_text(text)

            print("✅ Title:", title)
            print("📄 Text length:", len(text))
            print("🧩 Chunks:", len(chunks))

            saved_count = save_chunks(url, title, chunks)

            print("💾 Saqlandi:", saved_count, "chunk")
        else:
            print("⚠️ Matn kam yoki topilmadi")

        print("🔗 Queue:", len(queue))
        time.sleep(SLEEP_SECONDS)

    print("\n✅ Crawl tugadi")
    print("Jami sahifalar:", len(visited))


if __name__ == "__main__":
    crawl()'''


import json
import hashlib
import time

from urllib.parse import urljoin, urlparse

import httpx
import trafilatura

from bs4 import BeautifulSoup

from embedding import generate_embedding
from db import get_connection


BASE_URL = "https://brb.uz"

MAX_PAGES = 100


IMPORTANT_KEYWORDS = [
    "kredit",
    "avtokredit",
    "milliy-avto",
    "ipoteka",
    "mikroqarz",
    "depozit",
    "karta",
    "biznes",
]


def clean_url(url):
    return url.split("#")[0].split("?")[0].rstrip("/")


def is_brb_link(url):
    parsed = urlparse(url)

    return parsed.netloc in [
        "brb.uz",
        "www.brb.uz"
    ]


def important_link(url):

    url = url.lower()

    return any(
        keyword in url
        for keyword in IMPORTANT_KEYWORDS
    )


def get_links(html, current_url):

    soup = BeautifulSoup(html, "lxml")

    links = set()

    for a in soup.find_all("a", href=True): # HTML ichidagi linklarni topadi. BeautifulSoup

        href = a["href"]

        if href.startswith("mailto:"):
            continue

        if href.startswith("tel:"):
            continue

        full_url = urljoin(current_url, href)

        full_url = clean_url(full_url)

        if is_brb_link(full_url):

            if important_link(full_url):

                links.add(full_url)

    return list(links)


def normalize_text(text):

    text = text.replace("\r", "")
    text = text.replace("\xa0", " ")

    lines = [
        line.strip()
        for line in text.splitlines()
    ]

    lines = [
        line
        for line in lines
        if line
    ]

    return "\n".join(lines)


def scrape_page(url):

    try:

        response = httpx.get(
            url,
            timeout=30,
            follow_redirects=True,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        response.raise_for_status()

        html = response.text

        text = trafilatura.extract(
            html,
            include_tables=True
        ) or ""

        text = normalize_text(text)

        soup = BeautifulSoup(html, "lxml")

        title_tag = soup.find("title")

        title = (
            title_tag.get_text(strip=True)
            if title_tag
            else url
        )

        return html, title, text

    except Exception as e:

        print("❌ Xato:", url, e)

        return None, None, None



'''def chunk_text(
    text,
    title,
    url,
    chunk_size=900,
    overlap=120
):

    chunks = []

    start = 0

    while start < len(text):

        end = start + chunk_size

        raw_chunk = text[start:end].strip()

        chunk = f"""
TITLE:
{title}

URL:
{url}

CONTENT:
{raw_chunk}
"""

        if len(raw_chunk) > 100:

            chunks.append(chunk)

        start = end - overlap

    return chunks
'''


def smart_chunk_html(html, page_title, url, max_chars=1200):
    soup = BeautifulSoup(html, "lxml")

    chunks = []
    current_section = "Umumiy ma'lumot"
    current_content = []

    elements = soup.find_all([
        "h1",
        "h2",
        "h3",
        "p",
        "li",
        "table"
    ])

    def save_current_chunk():
        if not current_content:
            return

        content = "\n".join(current_content).strip()

        if len(content) < 80:
            return

        chunk = f"""
TITLE:
{page_title}

URL:
{url}

SECTION:
{current_section}

CONTENT:
{content}
""".strip()

        chunks.append(chunk)

    for element in elements:
        text = element.get_text(" ", strip=True)

        if not text:
            continue

        if element.name in ["h1", "h2", "h3"]:
            save_current_chunk()
            current_section = text
            current_content = []
            continue

        current_content.append(text)

        current_length = sum(len(x) for x in current_content)

        if current_length >= max_chars:
            save_current_chunk()
            current_content = []

    save_current_chunk()

    return chunks



def hash_text(text):

    return hashlib.md5(
        text.encode("utf-8")
    ).hexdigest()


def save_chunk(
    conn,
    url,
    title,
    chunk
):

    text_hash = hash_text(chunk)

    vector = generate_embedding(chunk)

    vector_str = "[" + ",".join(
        str(x)
        for x in vector
    ) + "]"

    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO brb_chunks
        (
            url,
            title,
            chunk_text,
            embedding,
            text_hash
        )
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (text_hash)
        DO NOTHING
        """,
        (
            url,
            title,
            chunk,
            vector_str,
            text_hash
        )
    )

    conn.commit()

    cursor.close()


'''def crawl():

    visited = set()

    queue = [BASE_URL]

    conn = get_connection()

    while queue and len(visited) < MAX_PAGES:

        url = queue.pop(0)

        if url in visited:
            continue

        print("\n🌐", url)

        html, title, text = scrape_page(url)

        visited.add(url)

        if not html:
            continue

        links = get_links(html, url)

        for link in links:

            if link not in visited:

                if link not in queue:

                    queue.append(link)

        if text and len(text) > 100:

            chunks = chunk_text(
                text=text,
                title=title,
                url=url
            )

            print("🧩 Chunks:", len(chunks))

            for chunk in chunks:

                save_chunk(
                    conn=conn,
                    url=url,
                    title=title,
                    chunk=chunk
                )

            print("✅ Saqlandi")

        time.sleep(1)

    conn.close()

    print("\n✅ Crawl tugadi")
'''


def crawl():

    visited = set()

    queue = [BASE_URL]

    conn = get_connection()

    while queue and len(visited) < MAX_PAGES:

        url = queue.pop(0)

        if url in visited:
            continue

        print("\n🌐", url)

        html, title, text = scrape_page(url)

        visited.add(url)

        if not html:
            continue

        links = get_links(html, url)

        for link in links:

            if link not in visited:

                if link not in queue:

                    queue.append(link)

        if text and len(text) > 100:

            chunks = smart_chunk_html(
                html=html,
                page_title=title,
                url=url
            )

            print("✅ Title:", title)
            print("📄 Text length:", len(text))
            print("🧩 Smart chunks:", len(chunks))

            saved_count = 0

            for chunk in chunks:

                save_chunk(
                    conn=conn,
                    url=url,
                    title=title,
                    chunk=chunk
                )

                saved_count += 1

            print("💾 Saqlandi:", saved_count, "chunk")

        else:
            print("⚠️ Matn kam yoki topilmadi")

        print("🔗 Queue:", len(queue))

        time.sleep(1)

    conn.close()

    print("\n✅ Crawl tugadi")
    print("Jami sahifalar:", len(visited))



if __name__ == "__main__":
    crawl()