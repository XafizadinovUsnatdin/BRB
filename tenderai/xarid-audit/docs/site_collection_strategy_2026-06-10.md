# Site Collection Strategy (2026-06-10)

Bu hujjat `audit_output/*_network.json` capture fayllari va mavjud archive arxitekturasi asosida tuzildi.

Asosiy qaror:

- Har bir sayt uchun alohida fizik PostgreSQL baza ochish shart emas.
- Yaxshiroq variant: bitta archive PostgreSQL, lekin har bir collector uchun alohida `source_name` namespace.
- Hozirgi production archive ham shunga mos: `source_name` evidences, categories va products jadvallarida asosiy ajratish ustuni sifatida ishlatilgan.

Koddagi dalil:

- SQLite repository: `app/services/tender_archive_repository.py`
- PostgreSQL repository: `app/services/postgres_tender_archive_repository.py`
- Bu fayllarda `source_name` bo'yicha primary key va group-by mavjud.

Tavsiya:

- Bitta Postgres ichida umumiy archive jadvallari qoladi.
- Har bir portal uchun alohida collector moduli bo'ladi.
- Har bir dataset oilasi uchun aniq `source_name` beriladi.
- Raw network evidence va endpoint catalog esa fayl ko'rinishida portal bo'yicha alohida saqlanadi.

## Tavsiya etilgan source namespace

- `ebirja.uz/news`
- `ebirja.uz/video-materials`
- `ebirja.uz/price-dynamics`
- `xarid.ebirja.uz/e-shop`
- `xarid.ebirja.uz/national-shop`
- `xarid.ebirja.uz/auction`
- `xarid.ebirja.uz/tender`
- `xarid.ebirja.uz/selection`
- `xarid.ebirja.uz/offer-request`
- `xarid.ebirja.uz/contracts`
- `new-xarid.uzex.uz/references`
- `new-xarid.uzex.uz/statistics`
- `new-xarid.uzex.uz/completed-deals`
- `new.cooperation.uz/auction`
- `new.cooperation.uz/offers`
- `stat-new.cooperation.uz/auction-contracts`
- `stat-new.cooperation.uz/eshop-contracts`
- `stat-new.cooperation.uz/all-contracts`
- `xt-xarid.uz/tender`
- `xt-xarid.uz/request-proposals`
- `xt-xarid.uz/online-shop`
- `xt-xarid.uz/master-agreement`
- `xt-xarid.uz/references`

## 1. `ebirja.uz/ru` va `xarid-api.ebirja.uz`

Capture'dan ko'ringan public data oilalari:

- yangiliklar: `external/sp/news`
- video materiallar: `external/sp/video-materials`
- narx dinamikasi: `external/seller-product/price-dynamic*`
- shop listing: `shop/product/announce-list`
- shop detail: `shop/product/product-view`
- region, district, country reference'lari
- active auction list: `auction/auction/active`
- auction detail: `auction/auction/auction-view`
- auction history: `auction/auction/history`
- tender list: `tender-v2/producer/active-lots`
- tender detail: `tender-v2/producer/active-lots-view`
- offer request list: `offer-request/offer-request/announce-list`
- contract listlari:
  - `common/contract/external-shop`
  - `common/contract/external-auction`
  - `common/contract/external-tender`
  - `common/contract/external-offer-request`
- contract detail va PDF:
  - `common/contract/external-shop-view`
  - `common/default/contract-pdf-file`
- umumiy statistika: `common/default/statistics`

Archive uchun yig'ish mumkin bo'lgan entity'lar:

- product catalog kartalari
- product detail/classifier/property ma'lumotlari
- auction lotlar
- auction bid history yoki narx tarixi
- tender lotlar
- completed/public contract registry
- contract PDF fayllari
- lookup/reference jadvallar
- public market content: news, videos, price dynamics

Holat:

- Bu portal connector yozish uchun tayyor.
- Eng katta qiymat contract va lot registry qatlamida.

## 2. `xarid.ebirja.uz/uz`

Hozirgi capture'dan ko'ringanlari:

- `api/auth/session`
- `common/default/statistics?year=...&procedure=e-shop`
- Next.js route prefetch path'lari:
  - `/uz/shop`
  - `/uz/auction`
  - `/uz/tender`
  - `/uz/selection`
  - `/uz/contracts/shop`
  - `/uz/local-auction`
  - `/uz/offer-request`
  - `/uz/prices`
  - `/uz/suppliers`
  - `/uz/procurement-subjects`
  - va boshqalar

Xulosa:

- Bu file homepage-level capture xolos.
- Hali "hamma data" chiqmagan.
- Shu portal uchun alohida capture qilish kerak:
  - `/uz/shop?platform_display=e-shop`
  - `/uz/shop?platform_display=national-shop`
  - `/uz/auction`
  - `/uz/tender`
  - `/uz/selection`
  - `/uz/offer-request`
  - `/uz/contracts/shop`
  - `/uz/contracts/auction` agar UI'da bo'lsa
  - `/uz/prices`
  - `/uz/suppliers`
  - `/uz/procurement-subjects`

Amaliy qaror:

- `xarid.ebirja.uz` uchun hozircha connector yozishni boshlash mumkin, lekin ayni capture bilan to'liq coverage bo'lmaydi.
- Avval route-by-route capture qilish kerak.

## 3. `new-xarid.uzex.uz`

Hozirgi capture'dan public ko'ringan data:

- region reference: `Lib/GetRegions`
- category reference: `Lib/GetCategories`
- currency reference: `Lib/GetCurrencies`
- country reference: `Lib/GetCountries`
- full statistics: `Common/GetFullStatistics`
- completed auction deals: `xarid-api-auction.uzex.uz/Common/GetCompletedDeals`

Archive uchun yig'ish mumkin bo'lgan entity'lar:

- region/category/currency/country lookup'lar
- KPI/statistics snapshot
- completed deals registry

Hali capture kerak bo'lgan qismlar:

- provider requests
- provider bids
- provider deals
- detail sahifalar
- file download yoki contract attachment yo'llari

Holat:

- Minimal connectorni darhol yozish mumkin:
  - references
  - statistics
  - completed deals
- To'liq connector uchun login bilan yana capture kerak.

## 4. `new.cooperation.uz/auction`

Public endpointlar:

- auction list: `api/auction/public/lots`
- auction detail: `api/auction/public/lots/{id}`
- offer list: `api/offer/public/offers`
- region reference: `api/common/Static/region`
- country reference: `api/common/Static/country`
- file metadata: `api/file/File/{id}`
- file download: `api/file/file/{id}/download`

Archive uchun yig'ish mumkin bo'lgan entity'lar:

- auction lot registry
- lot detail ichidagi general, delivery va product bloklari
- public offer listing
- file metadata va download URLlar
- region/country references

Cheklov:

- `public/lots/bids/{id}` auth talab qiladi.

Holat:

- Connector yozish uchun tayyor.

## 5. `stat-new.cooperation.uz/all-deals`

Public endpointlar:

- `auction-contracts`
- `eshop-contracts`
- `contracts/getAll`
- `References/GetRegions`
- XLSX export:
  - `auction-contracts/report`
  - `eshop-contracts/report`

Archive uchun yig'ish mumkin bo'lgan entity'lar:

- auction contract registry
- eshop contract registry
- unified all-contracts registry
- region reference
- report exports

Holat:

- Eng tayyor public archive source.
- Birinchi navbatda collector yozish kerak bo'lgan manbalardan biri.

## 6. `xt-xarid.uz`

Hozirgi capture bo'yicha public JSON-RPC data oilalari:

- global settings: `get_settings`
- page/menu config: `get_page`
- latest digest/news: `ref_get_latest_digest`
- public tender list: `ref -> ref_tender_public`
- public online shop list: `ref -> ref_online_shop_public`
- public master agreement list: `ref -> ref_master_agreement_public`
- public request for proposals list: `ref -> ref_request_proposals_public`
- procedure status refs:
  - `ref_status_tender`
  - `ref_status`
  - `ref_status_master_agreement`
  - `ref_status_request_proposals`
  - `ref_status_selection`
- area/locale/currency refs:
  - `ref_area`
  - `ref_locale`
  - `ref_currency_full`
- procedure detail flow:
  - `get_proc`
  - `get_lots`
  - `get_items`
  - `get_rights`
- file endpointlar:
  - `file/{uuid}`
  - `file/{uuid}?index=0`

Archive uchun yig'ish mumkin bo'lgan entity'lar:

- public tenders
- request for proposals
- online shop cards
- master agreements
- procedure detail kartalari
- lots va item specifications
- reference/status tables
- attached files

Auth talab qiladigan yoki cheklangan qismlar:

- ayrim template va editable flows
- agreement templates
- update methods

Holat:

- Oldingi taxmindan ko'ra ancha yaxshi.
- Public collector yozish mumkin.

## Ustuvor collector tartibi

1. `stat-new.cooperation.uz`
2. `new.cooperation.uz/auction`
3. `xt-xarid.uz`
4. `ebirja.uz` + `xarid-api.ebirja.uz`
5. `new-xarid.uzex.uz`
6. `xarid.ebirja.uz` route-by-route qayta capture qilingandan keyin

## Amaliy implementatsiya tavsiyasi

- Har bir portal uchun alohida connector fayl yozing.
- Har bir connector bitta yoki bir nechta `source_name` qaytarsin.
- Raw payload JSON'ni archive'ga saqlashni davom ettiring.
- Contract PDF va file download'larni alohida blob/file storage papkada saqlang.
- Reference endpointlar uchun alohida refresh cadence qo'ying.
- Registry endpointlar uchun pagination bo'yicha incremental sync qo'ying.
