from playwright.sync_api import sync_playwright
import time

USERNAME = "1BK24875"
PASSWORD = "Usnatdin1234575"

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False, slow_mo=150)
    context = browser.new_context()
    page = context.new_page()

    page.goto("https://lms.tuit.uz/auth/login")

    # 🔥 TO‘G‘RI selectorlar
    page.wait_for_selector('#login')
    page.fill('#login', USERNAME)

    page.wait_for_selector('input[type="password"]')
    page.fill('input[type="password"]', PASSWORD)

    # 🔥 button text orqali bosamiz (eng ishonchli)
    page.click('button:has-text("Kirish")')

    # yuklanishni kutamiz
    page.wait_for_load_state("networkidle")

    print("Logged in URL:", page.url)

    time.sleep(10)
    browser.close()