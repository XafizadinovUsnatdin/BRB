from playwright.sync_api import sync_playwright
from paddleocr import PaddleOCR
import os
import requests
import time

USERNAME = "1BK24875"
PASSWORD = "Usnatdin1234575"

DOWNLOAD_DIR = "pdfs"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)

def download_file(url, cookies, filename):
    session = requests.Session()
    
    for c in cookies:
        session.cookies.set(c['name'], c['value'])

    response = session.get(url)
    
    with open(filename, "wb") as f:
        f.write(response.content)

def run():
    # PaddleOCR to'g'ri parametr bilan
    ocr = PaddleOCR(use_textline_orientation=True, lang='en')

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        # 1. LOGIN
        page.goto("https://lms.tuit.uz/auth/login")
        page.fill("#login", USERNAME)
        page.fill('input[type="password"]', PASSWORD)
        page.click('button:has-text("Kirish")')

        page.wait_for_load_state("networkidle")
        time.sleep(3)

        # 2. MY COURSES
        page.goto("https://lms.tuit.uz/student/my-courses")
        page.wait_for_timeout(3000)

        # 3. "Vazifalar" ni bosish (strict mode violation uchun .first qo‘shildi)
        page.locator('text=Vazifalar').second.click()
        page.wait_for_timeout(3000)

        # 4. PDF linklarni topish
        links = page.locator('a[href$=".pdf"]')
        count = links.count()
        print(f"Topildi: {count} ta PDF")

        cookies = context.cookies()

        for i in range(count):
            href = links.nth(i).get_attribute("href")
            if not href:
                continue
            if not href.startswith("http"):
                href = "https://lms.tuit.uz" + href

            filename = os.path.join(DOWNLOAD_DIR, f"file_{i}.pdf")
            print(f"Yuklanmoqda: {href}")

            download_file(href, cookies, filename)

            # 5. OCR qilish
            try:
                result = ocr.ocr(filename)
                texts = []
                # result format: [[(box, (text, prob)), ...], ...]
                for page_res in result:
                    for line in page_res:
                        texts.append(line[1][0])

                with open(filename + ".txt", "w", encoding="utf-8") as f:
                    f.write("\n".join(texts))

                print(f"OCR qilindi: {filename}")

            except Exception as e:
                print("OCR error:", e)

        browser.close()

if __name__ == "__main__":
    run()