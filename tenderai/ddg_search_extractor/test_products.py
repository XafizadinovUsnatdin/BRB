import asyncio
from main import call_free_search_grounded_answer

PRODUCTS = [
    "iPhone 15 Pro",
    "Samsung Galaxy S24 Ultra",
    "Logitech MX Master 3S",
    "Sony WH-1000XM5",
    "Canon EOS R6 Mark II",
    "MacBook Air M3",
    "Dyson V15 Detect",
    "HP LaserJet Pro M404dn",
    "Xiaomi Mi Band 8",
    "ASUS ROG Zephyrus G14"
]

async def test_all():
    import sys
    if hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass

    for index, product in enumerate(PRODUCTS, 1):
        print(f"\n[{index}/10] Qidirilmoqda: '{product}'...")
        try:
            result = await call_free_search_grounded_answer(product)
            print("-" * 60)
            print(f"Mahsulot: {result['query']}")
            print(f"Matnli javob:\n{result['answer_text']}")
            print("-" * 60)
            if result['sources']:
                print(f"Topilgan birinchi manba: {result['sources'][0]['title']} ({result['sources'][0]['uri']})")
            print(f"Tahlil qilingan manbalar soni: {result.get('scanned_sources_count', 0)}")
        except Exception as e:
            print(f"Xatolik yuz berdi ('{product}'): {e}")
        
        # DuckDuckGo blocklamasligi uchun kichik pauza qo'yamiz
        await asyncio.sleep(3.5)

if __name__ == "__main__":
    asyncio.run(test_all())
