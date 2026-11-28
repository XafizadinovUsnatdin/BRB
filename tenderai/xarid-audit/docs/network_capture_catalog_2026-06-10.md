# Network Capture Catalog (2026-06-10T04:53:19+00:00)

This file is generated from `audit_output/*_network.json` captures.

## ebirja.uz_ru_network.json

- Requests: `333`
- Hosts: `api.ebirja.uz, ebirja.uz, file.ebirja.uz, gso.amocrm.ru, mc.yandex.ru, xarid-api.ebirja.uz, xarid.ebirja.uz`
- Public families: `auction, content, contracts_or_deals, files, item_detail, references, request_or_offer, shop_or_offer_list, statistics, tender`
- Note: This capture already includes the public EBIRJA procurement API family under `xarid-api.ebirja.uz` plus public content endpoints under `api.ebirja.uz`.

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | api.ebirja.uz | `/fond-api/api/external/seller-product/price-dynamic` | - | 200:4 | - |
| GET | api.ebirja.uz | `/fond-api/api/external/seller-product/price-dynamic-for-menu` | - | 200:1 | - |
| GET | api.ebirja.uz | `/fond-api/api/external/sp/news` | content | 200:1 | - |
| GET | api.ebirja.uz | `/fond-api/api/external/sp/video-materials` | content | 200:1 | - |
| GET | ebirja.uz | `/_next/image` | - | 200:5 | - |
| GET | ebirja.uz | `/ru/about/about` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/about/government-purchases-video-materials` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/about/news` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/about/news/60` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/about/news/61` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/about/news/62` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/about/news/63` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/about/news/64` | content | 200:1 | - |
| GET | ebirja.uz | `/ru/contact` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/corporate/society-charter` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/documents/legal` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/guideline` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/interactive-services/completed-transactions` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/interactive-services/normative-documents` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/interactive-services/price` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/trade/announcements` | - | 200:1 | - |
| GET | ebirja.uz | `/ru/trade/weekly-quotes` | - | 200:1 | - |
| GET | ebirja.uz | `/uz` | - | 200:1 | - |
| GET | file.ebirja.uz | `/images/03-06-2026/28d8dc6a-e93c-4827-9d21-7c02e1a73f34.mp4` | files | 206:1 | - |
| GET | file.ebirja.uz | `/images/13-05-2026/ffc2f7bf-1412-4aa5-a640-ecbf2875961d.mp4` | files | 206:1 | - |
| GET | file.ebirja.uz | `/images/15-04-2026/75bb4b6d-2d3b-44e5-b3a6-fdc2925a4934.mp4` | files | 206:1 | - |
| GET | file.ebirja.uz | `/images/15-04-2026/ca74ff38-52df-4b12-9408-2de155a32896.mp4` | files | 206:1 | - |
| GET | file.ebirja.uz | `/images/24-03-2026/42605eb1-e8a7-49b4-a99f-e48140920fb3.mp4` | files | 206:1 | - |
| GET | file.ebirja.uz | `/images/24-03-2026/faddfb98-4858-4831-8a7f-92a597de8be0.mp4` | files | 206:1 | - |
| GET | gso.amocrm.ru | `/callbacks/` | - | 204:3 | - |
| GET | gso.amocrm.ru | `/feedback_button/manager/` | - | 204:2 | - |
| GET | gso.amocrm.ru | `/fonts/Roboto-Medium.woff2` | - | 200:3 | - |
| GET | gso.amocrm.ru | `/fonts/Roboto-Regular.woff2` | - | 200:5 | - |
| GET | gso.amocrm.ru | `/humans` | - | 204:2 | - |
| POST | gso.amocrm.ru | `/humans/sessions/c6416220-8823-4333-8452-7223dcc893fa/metadata` | - | 202:1 | - |
| GET | gso.amocrm.ru | `/humans/visitor` | - | 200:5 | - |
| GET | gso.amocrm.ru | `/social_button/settings/` | - | 200:3 | - |
| GET | mc.yandex.ru | `/clmap/98645329` | - | 200:13 | - |
| GET | mc.yandex.ru | `/watch/98645329` | - | 302:1 | - |
| POST | mc.yandex.ru | `/watch/98645329` | - | 200:3 | - |
| GET | mc.yandex.ru | `/watch/98645329/1` | - | 200:1 | - |
| POST | mc.yandex.ru | `/webvisor/98645329` | - | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/auction/auction/active` | auction | 200:5 | - |
| GET | xarid-api.ebirja.uz | `/auction/auction/auction-view` | auction | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/auction/auction/history` | auction | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/common/contract/external-auction` | contracts_or_deals | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/common/contract/external-offer-request` | request_or_offer, contracts_or_deals | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/common/contract/external-shop` | contracts_or_deals | 200:3 | - |
| GET | xarid-api.ebirja.uz | `/common/contract/external-shop-view` | contracts_or_deals | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/common/contract/external-tender` | tender, contracts_or_deals | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/common/country/country-list` | references | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/common/default/contract-pdf-file` | contracts_or_deals, files | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/common/default/server-time` | statistics | 200:16 | - |
| GET | xarid-api.ebirja.uz | `/common/default/statistics` | statistics | 200:14 | - |
| GET | xarid-api.ebirja.uz | `/common/district/district-list` | references | 200:6 | - |
| GET | xarid-api.ebirja.uz | `/common/file/download-file` | files | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/common/region/region-list` | references | 200:6 | - |
| GET | xarid-api.ebirja.uz | `/offer-request/offer-request/announce-list` | shop_or_offer_list, request_or_offer | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/shop/cart/count` | - | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/shop/product/announce-list` | shop_or_offer_list | 200:6 | - |
| GET | xarid-api.ebirja.uz | `/shop/product/product-view` | item_detail | 200:2 | - |
| GET | xarid-api.ebirja.uz | `/tender-v2/producer/active-lots` | tender | 200:13 | - |
| GET | xarid-api.ebirja.uz | `/tender-v2/producer/active-lots-view` | tender | 200:2 | - |
| GET | xarid.ebirja.uz | `/_next/image` | - | 200:5 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/auction/%5Bid%5D/page-37909ddb1a376066.js` | references | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/auction/page-dfb4c48a8f45d5eb.js` | references | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/auction/page-8aca2eb1d8b74c6b.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/layout-9f0b93b91e54cdc8.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/local-auction/page-4d9dabb686e08b74.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/national-shop/%5Bid%5D/page-a0fca0a542597030.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/national-shop/page-1af04fda70d8bce5.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/offer-requests/page-27b23ae2379bdc8e.js` | references, request_or_offer, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/selection/page-a139129b5401fa29.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/shop/page-98f0bd41a6aab043.js` | references, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/contracts/tender/page-0277c06b94cd0c4e.js` | references, tender, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/local-auction/page-cb00ea74853495bf.js` | references | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/offer-request/page-643ee51699c6cbb2.js` | references, request_or_offer | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/shop/%5Bid%5D/page-0bd80c37b082a68b.js` | references | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/tender/%5Bid%5D/page-97b21bfdd07401db.js` | references, tender | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/static/chunks/app/%5Blocale%5D/(landing)/tender/page-2fe6ab5a6c8e544d.js` | references, tender | 200:1 | - |
| GET | xarid.ebirja.uz | `/api/auth/session` | - | 200:2 | - |
| GET | xarid.ebirja.uz | `/assets/pdf/license.pdf` | files | 200:5, 206:2 | - |
| GET | xarid.ebirja.uz | `/assets/pdf/license2.pdf` | files | 200:5, 206:2 | - |
| GET | xarid.ebirja.uz | `/ru` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/ru/about` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/ru/auth/loginkey` | - | 308:1 | - |
| GET | xarid.ebirja.uz | `/ru/calculator` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/ru/contact` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/ru/instructions` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/ru/shop` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/ru/tender` | tender | 500:1, 200:3 | - |
| GET | xarid.ebirja.uz | `/uz` | - | 200:7 | - |
| GET | xarid.ebirja.uz | `/uz/about` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/auction` | - | 200:3 | - |
| GET | xarid.ebirja.uz | `/uz/auction/363` | - | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/auction/365` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/auth/loginkey` | - | 308:1 | - |
| GET | xarid.ebirja.uz | `/uz/calculator` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contact` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/auction` | contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/auction/15447` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/auction/15530` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/auction/15858` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/auction/15897` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/local-auction` | contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/national-shop` | contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/national-shop/15856` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/national-shop/15857` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/national-shop/15908` | contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/offer-requests` | request_or_offer, contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/offer-requests/14` | request_or_offer, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/offer-requests/15` | request_or_offer, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/offer-requests/16` | request_or_offer, contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/selection` | contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/selection/15626` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/selection/15960` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/selection/15964` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/shop` | contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/shop/16002` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/shop/16003` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/shop/16004` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/tender` | tender, contracts_or_deals | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/differential-enterprises` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/dishonest-executors` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/instructions` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/local-auction` | - | 200:3 | - |
| GET | xarid.ebirja.uz | `/uz/oferta` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/offer-request` | request_or_offer | 200:3 | - |
| GET | xarid.ebirja.uz | `/uz/offer-request/556` | request_or_offer | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/offer-request/568` | request_or_offer | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/plan-graphic-list` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/prices` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/procurement-subjects` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/selection` | - | 200:5 | - |
| GET | xarid.ebirja.uz | `/uz/shop` | - | 200:9 | - |
| GET | xarid.ebirja.uz | `/uz/shop/14557` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/17007` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/17013` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/1758` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/1831` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/1848` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/2263` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/43573` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/62955` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/62967` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/63616` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/8173` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/8174` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/8175` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/8178` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/8179` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/85368` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/85384` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/85394` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop/94187` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/suppliers` | - | 200:2 | - |
| GET | xarid.ebirja.uz | `/uz/tender` | tender | 200:6 | - |
| GET | xarid.ebirja.uz | `/uz/tender/571` | tender | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/tender/626` | tender | 200:6 | - |
| GET | xarid.ebirja.uz | `/uz/tender/630` | tender | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/tender/674` | tender | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/tender/681` | tender | 200:2 | - |

## etender.uzex.uz_lots_1_0_network.json

- Requests: `40`
- Hosts: `apietender.uzex.uz, etender.uzex.uz, node-ya-5.jivosite.com, xarid-api-trade.uzex.uz`
- Public families: `catalog, files, references, tender`

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | apietender.uzex.uz | `/api/Common/GetCriteriaFiles/483990` | tender, files | 200:1 | - |
| GET | apietender.uzex.uz | `/api/Common/GetDealStatus` | tender | 200:1 | - |
| POST | apietender.uzex.uz | `/api/Common/GetNotifications` | tender | 200:1 | - |
| GET | apietender.uzex.uz | `/api/Common/GetPopup` | tender | 200:1 | - |
| GET | apietender.uzex.uz | `/api/Libs/GetCategories` | catalog, tender | 200:1 | - |
| GET | apietender.uzex.uz | `/api/Libs/GetCurrencies` | tender | 200:2 | - |
| GET | apietender.uzex.uz | `/api/Libs/GetDistricts` | references, tender | 200:2 | - |
| GET | apietender.uzex.uz | `/api/Libs/GetRegions` | references, tender | 200:2 | - |
| POST | apietender.uzex.uz | `/api/Protocol/DownloadPDF/` | tender, files | 200:1 | - |
| POST | apietender.uzex.uz | `/api/common/DealsList` | tender | 200:3 | - |
| POST | apietender.uzex.uz | `/api/common/TradeList` | tender | 200:1 | - |
| GET | apietender.uzex.uz | `/api/libs/GetCurrentVersion` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/Montserrat-Bold.a79b68fcda60ce8f337f.woff` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/Montserrat-Italic.74f69ef5906c6a5b0745.woff` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/Montserrat-Medium.d194e50992ca40d4752c.woff` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/Montserrat-MediumItalic.ad732b72a16aa8d53dc9.woff` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/Montserrat-Regular.de4a911e831ca01751ab.woff` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/Montserrat-SemiBold.3d2d13853665147fb8c2.woff` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/assets/images/assets/logo-white.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/assets/images/assets/logo.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/assets/images/footer/footer-top-1.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/assets/images/footer/footer-top-2.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/assets/images/footer/footer-top-3.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/assets/images/icons/excel-color.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/calendar.0bf86dc1b58214f19705.svg` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/fa-solid-900.f6121be597a72928f54e.woff2` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/icomoon.3c6ac0cc17dfeaa79b2f.ttf` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/lots/1/0` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/main.46c6d04f065e34fa095f.js` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/polyfills.6652806919ab2518c60c.js` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/runtime.6d0c7dff840790cde48a.js` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/scripts.8e5f8e65f35430eeca83.js` | tender | 200:1 | - |
| GET | etender.uzex.uz | `/styles.8ea6970a2bafba3cc80c.css` | tender | 200:1 | - |
| GET | node-ya-5.jivosite.com | `/widget/status/561952/S4kF7dCcRe` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCategories` | catalog | 200:1 | - |

## new-xarid.uzex.uz_home_network.json

- Requests: `46`
- Hosts: `mc.yandex.ru, new-xarid.uzex.uz, xarid-api-auction.uzex.uz, xarid-api-trade.uzex.uz`
- Public families: `catalog, contracts_or_deals, references, statistics, tender`
- Note: Current capture exposes references, statistics, and completed auction deals. Login-driven captures are still needed for provider requests, bids, and private flows.

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | mc.yandex.ru | `/clmap/109304655` | - | 200:17 | - |
| GET | mc.yandex.ru | `/watch/109304655` | - | 302:1 | - |
| GET | mc.yandex.ru | `/watch/109304655/1` | - | 200:1 | - |
| POST | mc.yandex.ru | `/webvisor/109304655` | - | 200:3 | - |
| GET | new-xarid.uzex.uz | `/home-header/auction.png` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/home-header/tender.png` | tender | 200:1 | - |
| GET | new-xarid.uzex.uz | `/i18n/cabinet/uz.json` | - | 200:2 | - |
| GET | new-xarid.uzex.uz | `/i18n/home/uz.json` | - | 200:2 | - |
| GET | new-xarid.uzex.uz | `/i18n/shared/uz.json` | - | 200:2 | - |
| GET | new-xarid.uzex.uz | `/i18n/uz.json` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/media/Inter-VariableFont_opsz,wght-ZQT46P7R.ttf` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/media/Montserrat-VariableFont_wght-EV6J6SZT.ttf` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/platform/auction-1.png` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/platform/nat-auction.png` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/platform/tender.png` | tender | 200:1 | - |
| GET | new-xarid.uzex.uz | `/portal/systems/auction.png` | - | 200:1 | - |
| GET | new-xarid.uzex.uz | `/portal/systems/tender.png` | tender | 200:1 | - |
| POST | xarid-api-auction.uzex.uz | `/Common/GetCompletedDeals` | contracts_or_deals | 200:2 | - |
| POST | xarid-api-trade.uzex.uz | `/Common/GetFullStatistics` | statistics | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCategories` | catalog | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCountries` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCurrencies` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetRegions` | references | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/UserTrade/GetFilters` | - | 200:1 | - |

## new.cooperation.uz_auction_network.json

- Requests: `186`
- Hosts: `api.iconify.design, api.unisvg.com, cabinet.cooperation.uz, fonts.bunny.net, new.cooperation.uz`
- Public families: `auction, catalog, content, contracts_or_deals, files, references, shop_or_offer_list`
- Note: Public auction and offer endpoints are already usable. Bid history and some provider flows still require authorization.

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | api.iconify.design | `/basil.json` | - | 200:1 | - |
| GET | api.iconify.design | `/lineicons.json` | - | 200:1 | - |
| GET | api.iconify.design | `/mdi.json` | - | 200:1 | - |
| GET | api.iconify.design | `/uil.json` | - | 200:1 | - |
| GET | api.iconify.design | `/uis.json` | - | 200:1 | - |
| GET | api.unisvg.com | `/basil.json` | - | 200:1 | - |
| GET | api.unisvg.com | `/lineicons.json` | - | 200:1 | - |
| GET | api.unisvg.com | `/mdi.json` | - | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/auction/public/lots` | auction | 200:15 | - |
| GET | cabinet.cooperation.uz | `/api/auction/public/lots/559` | auction | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/bid-flow/public/lots` | - | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/common/Static/country` | references | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/common/Static/district` | references | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/common/Static/region` | references | 200:9 | - |
| GET | cabinet.cooperation.uz | `/api/eshop/lots/active` | - | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/File/019e921d-de47-72bb-ae54-fa588fdd5046` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/File/019e921d-de47-7532-a0f1-77d8f92df36c` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/File/019e921d-de47-78f6-88d0-106ebdb65551` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/File/019e921d-de47-7dc9-a91b-d9b2cdca01ac` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/File/019ea72e-c59c-73c7-9fd7-2ec459af74c5` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/file/019ea72e-c59c-73c7-9fd7-2ec459af74c5/download` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260502/0469cfcb-64df-46e7-951c-f4730ea9f941-Pvx%20linoleum%201.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260525/25f754db-5a4e-41b0-822a-2687713f4f73-%D0%91%D0%B0%D0%BD%D0%BD%D0%B5%D1%80%201.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260602/7d484fb8-417f-4633-8a53-407c0c05ad89-%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-06-02%20082543.png` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260606/4a417c1c-f8b9-4707-b516-8c2b46ba620a-aee6415b-8440-41d6-8cad-08ba9332ca29.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/0872f0fb-955b-4cd3-b61f-5e1e76ebec36-ChatGPT%20Image%208%20%D0%B8%D1%8E%D0%BD.%202026%20%D0%B3.,%2020_38_06.png` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/25fc8c0d-01f5-42b6-b9dc-a9a0d40d90e6-photo_2026-05-22_15-20-54.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/43d5e06c-b419-43a1-9a29-635cd787eccf-photo_2026-06-03_18-19-21%20%D0%9C%D0%B5%D0%B1%D0%B5%D0%BB%20%D0%B4%D0%BB%D1%8F%20%D0%BE%D1%84%D0%B8%D1%81.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/556713d4-f704-4678-9d31-2d72e19f9347-%D0%A1%D0%BD%D0%B8%D0%BC%D0%BE%D0%BA%20%D1%8D%D0%BA%D1%80%D0%B0%D0%BD%D0%B0%202026-06-08%20%D0%B2%2018.24.55.png` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/94d766d5-5aba-4b4f-926a-b9781b50200f-photo_2026-06-03_18-19-21%20%D0%9C%D0%B5%D0%B1%D0%B5%D0%BB%20%D0%B4%D0%BB%D1%8F%20%D0%BE%D1%84%D0%B8%D1%81.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/a10f1bc5-d84e-4c5a-81bd-505afc2dd758-atf%203.webp` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/b30e06ea-a450-43b5-afce-6407d93b4ad2-ChatGPT%20Image%208%20%D0%B8%D1%8E%D0%BD.%202026%20%D0%B3.,%2020_53_43.png` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/c92855ee-0656-4ce1-b8cf-59517bf2780e-photo_2026-06-03_18-19-21%20%D0%9C%D0%B5%D0%B1%D0%B5%D0%BB%20%D0%B4%D0%BB%D1%8F%20%D0%BE%D1%84%D0%B8%D1%81.jpg` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260608/d3cd0264-836b-49f7-a963-aa8acb2305aa-36995.500x500.webp` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/images/20260609/46cd97f3-3ef2-4856-8d28-bb0e6036ac1e-33949.500x500.webp` | files | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/file/videos/government_trades.mp4` | files | 206:3 | - |
| GET | cabinet.cooperation.uz | `/api/local-auction/public/lots` | auction | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/local-offer/public/offers` | shop_or_offer_list | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/offer/public/offers` | shop_or_offer_list | 200:1 | - |
| GET | cabinet.cooperation.uz | `/api/schedule-plan/schedule-plans/for-client` | - | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-cyrillic-400-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-cyrillic-500-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-cyrillic-600-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-cyrillic-700-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-cyrillic-ext-400-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-cyrillic-ext-600-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-latin-400-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-latin-500-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-latin-600-normal.woff2` | files | 200:1 | - |
| GET | fonts.bunny.net | `/google-sans/files/google-sans-latin-700-normal.woff2` | files | 200:1 | - |
| GET | new.cooperation.uz | `/assets/Auction.vue_vue_type_script_setup_true_lang.TWHm033e.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/Bid.BAbfSFoj.css` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/Bid.vue_vue_type_script_setup_true_lang.eGd3Ptty.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/FileList.3t8bscFU.js` | files | 200:1 | - |
| GET | new.cooperation.uz | `/assets/FileList.CxwskJWJ.css` | files | 200:1 | - |
| GET | new.cooperation.uz | `/assets/Inter-VariableFont_opsz_wght.c8O0ljhh.ttf` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PAuction.CAu7k8Lu.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PAuctionDetail.BBBlijOA.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PBidFlow.BYoBI_6k.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PLocalAuction.Vnrw530Y.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PManufacturersDealers.fp9285ao.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PStandardContracts.DWanfco1.js` | contracts_or_deals | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PStandardContracts.NJx3bHTp.css` | contracts_or_deals | 200:1 | - |
| GET | new.cooperation.uz | `/assets/PlayfairDisplay-SemiBold.giM73s5G.ttf` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/auction.store.B4zjApvl.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/bid-flow.store.C1UVZtyU.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/common.constants.KuQOQrkh.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/common.types.CDLouwvO.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/direct-contracts.store.DI6eNgSo.js` | contracts_or_deals | 200:1 | - |
| GET | new.cooperation.uz | `/assets/file.store.CyCbncU-.js` | files | 200:1 | - |
| GET | new.cooperation.uz | `/assets/local-auction.store.laFiyqff.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/local-offer.store.6rzRklr5.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/offer.store.D3lhdX4A.js` | - | 200:1 | - |
| GET | new.cooperation.uz | `/assets/product-e-catalog.store.BUSefK2-.js` | catalog | 200:1 | - |
| GET | new.cooperation.uz | `/auction` | - | 200:1 | - |
| GET | new.cooperation.uz | `/images/default-images/e-catalog/uz-service.svg` | catalog | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/api-client/Client/GetAllNews` | content | 200:9 | - |
| GET | new.cooperation.uz | `/ocelot/api-client/Client/GetAllOffer` | - | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/api-client/Client/GetAllTnVedCategory` | - | 200:4 | - |
| GET | new.cooperation.uz | `/ocelot/api-client/Client/GetByNotifications` | - | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/api-client/Client/ShopOffertDealsCount` | - | 200:1 | - |
| POST | new.cooperation.uz | `/ocelot/api-client/Register/GetAllCompanies` | - | 200:4 | - |
| GET | new.cooperation.uz | `/ocelot/api-shop/LotRequest/GetLotsInTrade` | - | 200:11 | - |
| GET | new.cooperation.uz | `/ocelot/api-shop/LotRequest/GetLotsInTradeForDirectory` | - | 200:9 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/1ct14638191418372844056__tosh_gips.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/1txcW638191420765492897__dori.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/6pUOu639160202088435159__news_5_be5db692.webp` | content, contracts_or_deals, files | 200:5 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/CAKPS638191416726847059__kimyo.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/EFnrB638191633210588265__bZhl8638191600546415894__caucuk.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/EiWV3638191421016522459__qayta_tiklanadigan.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/FYujP638283187133264353__Hunarmandlar.png` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/Hp41X638191632686907530__IyiQM638191591639581282__jivotni.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/I20lW639160759938874226__news_4_311137c0.webp` | content, contracts_or_deals, files | 200:5 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/I7fzh638191416283609313__Mineral%20mahsulotlar.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/J7HA8638191421312812063__elektrasanoat.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/KkQlH638191633692030203__Qawep638191579825973536__obuvi.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/L58TR638191421479816597__boshqa.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/NmNPC638191422161384850__inavatsion.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/Oiygq638191634218033263__5nYZF638191587832616143__photo.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/T3sBl638309935957569451__photo_2023-09-22_15-32-15.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/VCxx6638191420242254033__yog'och.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/X4q52638191419014804290__elektr_jihozlari.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/XYtyJ638191418791928768__asosiy_metallar.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/dktcs638972498928822284__%D1%81%D0%BE%D0%BB%D0%BD%203.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/hDwMq638835120380470418__%D0%A7%D0%B5%D1%80%D0%BD%D1%8B%D0%B9%20%D1%82%D0%BE%D1%81%D1%82%D0%B5%D1%80%20%D0%BD%D0%B0%20%D0%B4%D0%B5%D1%80%D0%B5%D0%B2%D1%8F%D0%BD%D0%BD%D0%BE%D0%B9%20%D0%BF%D0%BE%D0%B2%D0%B5%D1%80%D1%85%D0%BD%D0%BE%D1%81%D1%82%D0%B8.png` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/iz8Qm638191420456692542__qog'oz.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/jc3cz639160188587895851__news_1_600403f0.webp` | content, contracts_or_deals, files | 200:5 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/njfXH638191634703299537__OSn76638191580200936335__%D0%93%D0%BE%D1%82%D0%BE%D0%B2%D1%8B%D0%B5%20%D0%BF%D0%B8%D1%89%D0%B5%D0%B2%D1%8B%D0%B5%20%D0%BF%D1%80%D0%BE%D0%B4%D1%83%D0%BA%D1%82%D1%8B.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/oxfBZ638191419697173226__turli.png` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/rRYUW638191419227681228__transport.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/s1axz638191421873425881__mud-pots-handicraft-products.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/saZQk639160769253349061__news_3_a687cc6a.webp` | content, contracts_or_deals, files | 200:5 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/sm726638191421717208165__mebel.jpg` | contracts_or_deals, files | 200:1 | - |
| GET | new.cooperation.uz | `/ocelot/contractfiles/yD5g1638191417886588508__to'qimachilik.jpg` | contracts_or_deals, files | 200:1 | - |

## stat-new.cooperation.uz_all-deals_network.json

- Requests: `28`
- Hosts: `api.iconify.design, stat-new.cooperation.uz`
- Public families: `contracts_or_deals, files, references`
- Note: This is a ready-made public archive source. JSON list endpoints and XLSX exports are already public.

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | api.iconify.design | `/ci.json` | - | 200:1 | - |
| GET | api.iconify.design | `/tabler.json` | - | 200:2 | - |
| GET | stat-new.cooperation.uz | `/all-deals` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/BaseApiService-BrQI4tcl.js` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/BaseApiService-CVz7hlOr.css` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/DealFilter-CPDO6zJg.css` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/DealFilter.vue_vue_type_script_setup_true_lang-lFQQku-P.js` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/Inter-Bold-zdiomvYZ.ttf` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/Inter-Medium-CKLJZXR2.ttf` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/Inter-Regular-DYjygwQm.ttf` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/Inter-SemiBold-XVCL1Lno.ttf` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/PAllDeals-CDTeNTga.js` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/ProfileDropdown.vue_vue_type_script_setup_true_lang-DblEVtS5.js` | files | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/_plugin-vue_export-helper-DlAUqK2U.js` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/dealStatus-CnK-Z31M.js` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/assets/icomoon-BV07_H24.ttf` | - | 200:1 | - |
| GET | stat-new.cooperation.uz | `/gateway/api-stat/Contracts/GetAll` | contracts_or_deals | 200:1 | - |
| GET | stat-new.cooperation.uz | `/gateway/api-stat/References/GetRegions` | references | 200:2 | - |
| GET | stat-new.cooperation.uz | `/gateway/api-stat/auction-contracts` | contracts_or_deals | 200:2, 500:1 | - |
| GET | stat-new.cooperation.uz | `/gateway/api-stat/contracts/getAll` | contracts_or_deals | 200:4 | - |
| GET | stat-new.cooperation.uz | `/gateway/api-stat/eshop-contracts` | contracts_or_deals | 200:1 | - |

## xarid.ebirja.uz_uz_network.json

- Requests: `39`
- Hosts: `gso.amocrm.ru, xarid-api.ebirja.uz, xarid.ebirja.uz`
- Public families: `contracts_or_deals, files, request_or_offer, statistics, tender`
- Note: Current capture is shallow. It mostly contains Next.js route prefetches and a single statistics API call. Capture `/uz/shop`, `/uz/auction`, `/uz/tender`, `/uz/contracts/*`, `/uz/offer-request`, `/uz/prices`, `/uz/suppliers`, and `/uz/procurement-subjects` separately.

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | gso.amocrm.ru | `/callbacks/` | - | 204:1 | - |
| GET | gso.amocrm.ru | `/feedback_button/manager/` | - | 204:1 | - |
| GET | gso.amocrm.ru | `/fonts/Roboto-Medium.woff2` | - | 200:1 | - |
| GET | gso.amocrm.ru | `/fonts/Roboto-Regular.woff2` | - | 200:2 | - |
| GET | gso.amocrm.ru | `/humans` | - | 204:1 | - |
| GET | gso.amocrm.ru | `/humans/visitor` | - | 200:2 | - |
| GET | gso.amocrm.ru | `/social_button/settings/` | - | 200:1 | - |
| GET | xarid-api.ebirja.uz | `/common/default/statistics` | statistics | 200:1 | - |
| GET | xarid.ebirja.uz | `/_next/image` | - | 200:5 | - |
| GET | xarid.ebirja.uz | `/api/auth/session` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/assets/pdf/license.pdf` | files | 200:1 | - |
| GET | xarid.ebirja.uz | `/assets/pdf/license2.pdf` | files | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/about` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/auction` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/auth/loginkey` | - | 308:1 | - |
| GET | xarid.ebirja.uz | `/uz/calculator` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contact` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/contracts/shop` | contracts_or_deals | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/differential-enterprises` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/dishonest-executors` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/instructions` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/local-auction` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/oferta` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/offer-request` | request_or_offer | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/plan-graphic-list` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/prices` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/procurement-subjects` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/selection` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/shop` | - | 200:3 | - |
| GET | xarid.ebirja.uz | `/uz/suppliers` | - | 200:1 | - |
| GET | xarid.ebirja.uz | `/uz/tender` | tender | 200:1 | - |

## xarid.uzex.uz_completed-deals_network.json

- Requests: `12`
- Hosts: `code.jivosite.com, mc.yandex.ru, node-ya-5.jivosite.com, xarid-api-auction.uzex.uz, xarid-api-trade.uzex.uz`
- Public families: `catalog, content, contracts_or_deals, references`

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | code.jivosite.com | `/css/cdddffe/widget.css` | - | 200:1 | - |
| GET | code.jivosite.com | `/script/widget/config/S4kF7dCcRe` | - | 200:1 | - |
| GET | code.jivosite.com | `/widget.js` | - | 200:1 | - |
| GET | mc.yandex.ru | `/watch/96874542/1` | - | 200:1 | - |
| GET | node-ya-5.jivosite.com | `/widget/status/561952/S4kF7dCcRe` | - | 200:1 | - |
| GET | xarid-api-auction.uzex.uz | `/Common/GetCompletedDeals` | contracts_or_deals | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/GetNews` | content | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetCurrentIp` | - | 200:2 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetPopup` | - | 204:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCategories` | catalog | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetRegions` | references | 200:1 | - |

## xarid.uzex.uz_completed-deals_shop_shop_interactive_network.json

- Requests: `13`
- Hosts: `mc.yandex.ru, node-ya-5.jivosite.com, xarid-api-shop.uzex.uz, xarid-api-trade.uzex.uz`
- Public families: `catalog, content, contracts_or_deals, references`

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | mc.yandex.ru | `/watch/96874542/1` | - | 200:1 | - |
| GET | node-ya-5.jivosite.com | `/widget/status/561952/S4kF7dCcRe` | - | 200:1 | - |
| POST | xarid-api-shop.uzex.uz | `/Common/GetCompletedDeals` | contracts_or_deals | 200:2 | - |
| GET | xarid-api-shop.uzex.uz | `/Common/GetDealStatuses` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/GetNews` | content | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetCurrentIp` | - | 200:2 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetPopup` | - | 204:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCategories` | catalog | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetDistricts/487` | references | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetProducts/108163` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetRegions` | references | 200:1 | - |

## xarid.uzex.uz_completed-deals_shop_shop_network.json

- Requests: `13`
- Hosts: `code.jivosite.com, mc.yandex.ru, node-ya-5.jivosite.com, xarid-api-shop.uzex.uz, xarid-api-trade.uzex.uz`
- Public families: `catalog, content, contracts_or_deals, references`

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | code.jivosite.com | `/css/cdddffe/widget.css` | - | 200:1 | - |
| GET | code.jivosite.com | `/script/widget/config/S4kF7dCcRe` | - | 200:1 | - |
| GET | code.jivosite.com | `/widget.js` | - | 200:1 | - |
| GET | mc.yandex.ru | `/watch/96874542/1` | - | 200:1 | - |
| GET | node-ya-5.jivosite.com | `/widget/status/561952/S4kF7dCcRe` | - | 200:1 | - |
| GET | xarid-api-shop.uzex.uz | `/Common/GetCompletedDeals` | contracts_or_deals | 200:1 | - |
| GET | xarid-api-shop.uzex.uz | `/Common/GetDealStatuses` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/GetNews` | content | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetCurrentIp` | - | 200:2 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetPopup` | - | 204:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCategories` | catalog | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetRegions` | references | 200:1 | - |

## xarid.uzex.uz_home_network.json

- Requests: `17`
- Hosts: `ads.uzex.uz, code.jivosite.com, mc.yandex.ru, node-ya-5.jivosite.com, xarid-api-trade.uzex.uz`
- Public families: `content, references`

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | ads.uzex.uz | `/Widget` | - | 200:5 | - |
| GET | code.jivosite.com | `/css/cdddffe/widget.css` | - | 200:1 | - |
| GET | code.jivosite.com | `/script/widget/config/S4kF7dCcRe` | - | 200:1 | - |
| GET | code.jivosite.com | `/widget.js` | - | 200:1 | - |
| GET | mc.yandex.ru | `/watch/96874542/1` | - | 200:1 | - |
| GET | node-ya-5.jivosite.com | `/widget/status/561952/S4kF7dCcRe` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/GetDashboardSumCosts` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/GetNews` | content | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetCurrentIp` | - | 200:2 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetPopup` | - | 204:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetPlangraphMonths` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetRegions` | references | 200:1 | - |

## xarid.uzex.uz_shop_products-list_eshop_network.json

- Requests: `29`
- Hosts: `code.jivosite.com, mc.yandex.ru, node-ya-5.jivosite.com, xarid-api-shop.uzex.uz, xarid-api-trade.uzex.uz`
- Public families: `catalog, content, files, references, shop_or_offer_list`

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | code.jivosite.com | `/css/cdddffe/widget.css` | - | 200:1 | - |
| GET | code.jivosite.com | `/script/widget/config/S4kF7dCcRe` | - | 200:1 | - |
| GET | code.jivosite.com | `/widget.js` | - | 200:1 | - |
| GET | mc.yandex.ru | `/watch/96874542/1` | - | 200:1 | - |
| GET | node-ya-5.jivosite.com | `/widget/status/561952/S4kF7dCcRe` | - | 200:1 | - |
| GET | xarid-api-shop.uzex.uz | `/Common/GetOffersList` | shop_or_offer_list | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/DownloadFile` | files | 200:16 | - |
| GET | xarid-api-trade.uzex.uz | `/Common/GetNews` | content | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetCurrentIp` | - | 200:2 | - |
| GET | xarid-api-trade.uzex.uz | `/Info/GetPopup` | - | 204:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCategories` | catalog | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetCountries` | - | 200:1 | - |
| GET | xarid-api-trade.uzex.uz | `/Lib/GetRegions` | references | 200:1 | - |

## xt-xarid.uz_home_network.json

- Requests: `105`
- Hosts: `api.xt-xarid.uz, xt-xarid.uz`
- Public families: `content, files, item_detail, procedure_detail, references, tender`
- Note: This capture shows a richer public JSON-RPC surface than the earlier static bundle probe. Public lists, procedure details, lookup tables, and file downloads are visible.

| Method | Host | Path | Families | Statuses | RPC Methods |
| --- | --- | --- | --- | --- | --- |
| GET | api.xt-xarid.uz | `/file/17d187a9-2b7e-4753-8993-15ea28fb08cf` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/41fd4ae6-b688-4e04-94b7-091162daef95` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/4a2e74da-64e5-421c-8434-89ba00fada70` | files | 200:1 | - |
| GET | api.xt-xarid.uz | `/file/529b1ab1-d833-43ba-b3bf-a8cfa627a134` | files | 200:3 | - |
| GET | api.xt-xarid.uz | `/file/57646520-5e8d-4f75-9bc2-8baf183ab6ff` | files | 200:3 | - |
| GET | api.xt-xarid.uz | `/file/66609a07-5c02-40bb-9283-a31ed056a1a3` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/6dafc658-f6cb-43c4-9643-c05c511147e1` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/6f20cfda-bccb-4184-bf2f-911537d2409e` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/851fd7cb-1d1d-46fe-a64d-79e20aa12993` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/96e53a9a-88db-42c1-9a97-ae4b4c771d06` | files | 200:1 | - |
| GET | api.xt-xarid.uz | `/file/e774977b-502f-428e-91e5-8c512ee8fa96` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/f3dee93c-39d0-4460-8066-e8e40f118249` | files | 200:1 | - |
| GET | api.xt-xarid.uz | `/file/fa622c11-3e89-4cf3-8764-246d538cf705` | files | 200:1 | - |
| GET | api.xt-xarid.uz | `/file/fb4e0b8e-f8e5-44a3-bfc3-fe0fb62734b6` | files | 200:2 | - |
| GET | api.xt-xarid.uz | `/file/fe7992cb-eb91-4630-830b-33fabd1c1fc8` | files | 200:1 | - |
| POST | api.xt-xarid.uz | `/rpc` | content, references, tender | 200:48, 400:1, 401:1 | backend_storage_get, company_ref, get_agreement_templates, get_available_reports, get_company_bank_accounts, get_page, get_settings, ref, ref_area, ref_currency_full, ref_get_latest_digest, ref_incoterms, ref_locale, ref_status, ref_status_tender |
| POST | api.xt-xarid.uz | `/urpc` | item_detail, procedure_detail | 200:22, 400:3 | get_items, get_lots, get_proc, get_rights, upd_value |
| GET | xt-xarid.uz | `/lng/uz_UZ@cyrillic.json` | - | 200:1 | - |
| GET | xt-xarid.uz | `/service.cfg` | - | 200:1 | - |
| GET | xt-xarid.uz | `/static-pages/uz/tpl/request_for_proposal_instructions.tpl` | - | 200:1 | - |
