from playwright.sync_api import sync_playwright
import json
import time

USERNAME = "1BK24875"
PASSWORD = "Usnatdin1234575"

def login_and_extract():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100)
        context = browser.new_context()
        page = context.new_page()

        # 1. Login page
        page.goto("https://lms.tuit.uz/auth/login")

        # 2. Login
        page.wait_for_selector('#login')
        page.fill('#login', USERNAME)

        page.fill('input[type="password"]', PASSWORD)

        page.click('button:has-text("Kirish")')

        # 3. Kutamiz (dashboard yuklansin)
        page.wait_for_load_state("networkidle")
        time.sleep(3)

        # 4. CONTENT olish (ENG MUHIM QISM)
        content = page.inner_text("body")

        # 5. JSON saqlash
        data = {
            "url": page.url,
            "content": content
        }

        with open("page.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

        # 6. Markdown saqlash
        md = f"# LMS Page\n\nURL: {page.url}\n\n---\n\n{content}"

        with open("page.md", "w", encoding="utf-8") as f:
            f.write(md)

        print("✅ Saqlandi: page.json va page.md")

        # ko‘rish uchun
        time.sleep(5)
        browser.close()


if __name__ == "__main__":
    login_and_extract()