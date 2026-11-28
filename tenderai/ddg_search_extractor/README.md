# DuckDuckGo Qidiruv va Xarakteristikalarini Ajratish Moduli

Ushbu modul `xarid-audit/app/api_server.py` faylidan faqatgina DuckDuckGo orqali mahsulot yoki xizmat xarakteristikalarini qidirib topish va ajratish qismini alohida qilib olingan versiyasidir.

U API kalitsiz ishlaydi (`duckduckgo_lite_search` va `call_free_search_grounded_answer` orqali).

## O'rnatish

Kerakli kutubxonalarni o'rnating:

```bash
pip install -r requirements.txt
```

## Ishga tushirish

CLI orqali mahsulot nomini berib ishga tushiring:

```bash
python main.py "TP-Link TL-SG108S"
```

yoki o'zbekcha yozib ko'ring:

```bash
python main.py "kommutator tp-link"
```
