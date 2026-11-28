from playwright.sync_api import sync_playwright
from paddleocr import PaddleOCR
import json
import time

USERNAME = "1BK24875"
PASSWORD = "Usnatdin1234575"

def run_ocr_pipeline():
    # OCR model
    ocr = PaddleOCR(use_angle_cls=True, lang='en')

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100)
        page = browser.new_page()

        # 1. Login
        page.goto("https://lms.tuit.uz/auth/login")

        page.fill("#login", USERNAME)
        page.fill('input[type="password"]', PASSWORD)

        page.click('button:has-text("Kirish")')

        page.wait_for_load_state("networkidle")
        time.sleep(3)

        # 2. Screenshot olish
        screenshot_path = "page.png"
        page.screenshot(path=screenshot_path, full_page=True)

        print("📸 Screenshot olindi")

        # 3. OCR ishlatish
        result = ocr.ocr(screenshot_path)

        texts = []
        for line in result[0]:
            texts.append(line[1][0])

        # 4. JSON saqlash
        with open("ocr.json", "w", encoding="utf-8") as f:
            json.dump(texts, f, ensure_ascii=False, indent=2)

        # 5. Markdown saqlash
        with open("ocr.md", "w", encoding="utf-8") as f:
            f.write("# OCR Result\n\n")
            f.write("\n".join(texts))

        print("✅ OCR natijalar saqlandi")

        time.sleep(5)
        browser.close()


if __name__ == "__main__":
    run_ocr_pipeline()