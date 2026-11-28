# Remaining Source API Audit (2026-06-10)

Bu hujjat `xarid-audit` ichidagi oldingi audit usuli asosida 2026-06-10 kuni live portal frontend bundle va bevosita HTTP probe orqali yig'ildi.

Maqsad:

- qolgan portallar uchun JSON API bazalarini ajratish
- qaysi endpointlar public ishlashini tekshirish
- qaysi manbalar connector yozish uchun tayyor, qaysilari esa auth yoki broken state sabab qo'shimcha capture talab qilishini belgilash

## 5. `https://ebirja.uz/ru`

Holat:

- Frontend: Next.js
- Bundle ichida quyidagi public env qiymatlar topildi:
  - `NEXT_PUBLIC_EXCHANGE_BASE_URL=https://api.ebirja.uz/fond-api/api/`
  - `NEXT_PUBLIC_EXCHANGE_FILE_URL=https://file.ebirja.uz/images/`
  - `NEXT_PUBLIC_EXCHANGE_MY_URL=https://app.ebirja.uz`
  - `NEXT_PUBLIC_XARID_DOMAIN=https://xarid.ebirja.uz/`

Tekshirilgan natijalar:

- `GET https://api.ebirja.uz/fond-api/api/` -> `401` JSON
- `GET https://api.ebirja.uz/fond-api/api/swagger-ui.html` -> `401` JSON
- `GET https://api.ebirja.uz/fond-api/api/v3/api-docs` -> `401` JSON

Xulosa:

- Base API aniq topildi.
- Swagger ham auth talab qilmoqda.
- Resource-level pathlar public bundle ichida aniq ko'rinmadi.
- Bu portal uchun keyingi qadam: browser session bilan authenticated network capture.

## 6. `https://new-xarid.uzex.uz/`

Holat:

- Frontend: Angular
- `main` bundle ichida `Authorization: Bearer <accessToken>` interceptor bor.
- Alohida chunk ichida provider route map topildi:
  - `api/Provider/GetRequests`
  - `api/Provider/GetBids`
  - `api/Provider/GetDeals`

Tekshirilgan natijalar:

- `GET https://new-xarid.uzex.uz/api/Provider/GetDeals` -> `200` HTML, SPA fallback
- `POST https://new-xarid.uzex.uz/api/Provider/GetDeals` -> `405`
- `POST https://new-xarid.uzex.uz/api/Provider/GetRequests` -> `405`
- `POST https://new-xarid.uzex.uz/api/Provider/GetBids` -> `405`

Xulosa:

- Frontend ichida provider nomlari bor, lekin real public JSON gateway shu pathlarda to'g'ridan-to'g'ri ochilmayapti.
- Ehtimol reverse proxy, auth-only route yoki boshqa verb/query pattern bor.
- Bu portal uchun keyingi qadam: login bilan network tab capture yoki browser automation.

## 7. `https://new.cooperation.uz/auction`

Holat:

- Frontend: Vite/Vue
- Bundle ichida quyidagi service base URLlar topildi:
  - `https://auth.cooperation.uz/api/sso`
  - `https://cabinet.cooperation.uz/api/common`
  - `https://cabinet.cooperation.uz/api/offer/`
  - `https://cabinet.cooperation.uz/api/auction/`
  - `https://cabinet.cooperation.uz/api/local-auction/`
  - `https://cabinet.cooperation.uz/api/eshop/`
  - `https://cabinet.cooperation.uz/api/file`
  - `https://cabinet.cooperation.uz/api/schedule-plan/`
  - `https://cabinet.cooperation.uz/api/bid-flow/`
  - `https://cabinet.cooperation.uz/api/tender/`
  - `https://cabinet.cooperation.uz/api/local-offer/`
  - `https://cabinet.cooperation.uz/api/local-shop/`
  - `https://new.cooperation.uz/ocelot/api-client`
  - `https://new.cooperation.uz/ocelot/api-company`
  - `https://new.cooperation.uz/ocelot/api-shop`
  - `https://new.cooperation.uz/ocelot/api-admin`
  - `https://new.cooperation.uz/ocelot/api-budget`
  - `https://new.cooperation.uz/ocelot/api-direct`

Auction store ichida topilgan resource pathlar:

- `public/lots`
- `public/lots/bids`
- `price-request`
- `provider/lots/manufactures`

Bid-flow store ichida topilgan resource pathlar:

- `public/lots`
- `bids/`

Tekshirilgan natijalar:

- `GET https://cabinet.cooperation.uz/api/auction/public/lots` -> `200` JSON
- `GET https://cabinet.cooperation.uz/api/auction/public/lots/559` -> `200` JSON detail
- `GET https://cabinet.cooperation.uz/api/auction/public/lots/bids/559` -> `401`
- `GET https://cabinet.cooperation.uz/api/local-auction/public/lots` -> `200` JSON, hozircha bo'sh
- `GET https://cabinet.cooperation.uz/api/bid-flow/public/lots` -> `200` JSON, hozircha bo'sh
- `GET https://cabinet.cooperation.uz/api/bid-flow/public/lots/1` -> `404` JSON, `Lot is not active`
- `GET https://cabinet.cooperation.uz/api/auction/price-request` -> `405`
- `GET https://cabinet.cooperation.uz/api/local-auction/price-request` -> `405`

Xulosa:

- `auction` uchun list va detail public JSON bilan ishlayapti.
- `bid list` va ayrim provider resource'lar auth talab qilmoqda.
- `price-request` endpoint mavjud, lekin `GET` emas. Kutilgan variant: `POST`.
- Bu portal connector yozish uchun tayyor.

## 8. `https://stat-new.cooperation.uz/all-deals`

Holat:

- Frontend: Vite/Vue
- Base API:
  - `https://stat-new.cooperation.uz/gateway/api-stat/`

Bundle ichidagi service methodlar:

- `contracts/getAll`
- `auction-contracts`
- `auction-contracts/report`
- `eshop-contracts`
- `eshop-contracts/report`
- `newCooperation/sooguRefs`
- `newCooperation/getUserSoogus`
- `newCooperation/getCompanyDealsBySoogu`
- `newCooperation/getSpecialCompanyDealsBySoogu`
- `newCooperation/getSpecialCompanyDealsByInn`
- `newCooperation/exportCompanyDealsBySoogu`
- `newCooperation/ExportCompanyAllDeals`
- `newCooperation/exportSpecialCompanyDealsBySoogu`
- `newCooperation/ExportSpecialCompanyDealsByInn`

Tekshirilgan natijalar:

- `GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts` -> `200` JSON
- `GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts` -> `200` JSON
- `GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll` -> `200` JSON
- `GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts/report` -> `200` XLSX
- `GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts/report` -> `200` XLSX
- `GET https://stat-new.cooperation.uz/gateway/api-stat/newCooperation/sooguRefs` -> `200` JSON
- `GET https://stat-new.cooperation.uz/gateway/api-stat/newCooperation/getCompanyDealsBySoogu` -> `401`
- `GET https://stat-new.cooperation.uz/gateway/api-stat/newCooperation/ExportCompanyAllDeals` -> `401`

Xulosa:

- `all-deals` bo'limi uchun eng tayyor manba shu.
- Kamida uchta public JSON list endpoint va ikkita public XLSX export endpoint ishlayapti.
- `newCooperation/*` oilasining bir qismi public, bir qismi auth-only.
- Bu portal connector yozish uchun tayyor.

## 9. `https://xt-xarid.uz/`

Holat:

- Frontend: eski Vue/IAC stack
- `launcher.js` ichida:
  - `api_server=//api.test.xt-xarid.uz`
  - `mocrm_server=https://api.mocrm.xt-xarid.uz`
- `api.test.xt-xarid.uz` root `301` bilan portga redirect qiladi:
  - HTTPS -> `:8443`
  - HTTP -> `:8080`

`iac.service.js` ichida topilgan aniq endpoint izlari:

- `api_server/file/{id}`
- `tender/attach`
- `mocrm_server/ext-api/company/get-assistent`
- `mocrm_server/ext-api/employee/set-rate`

Qo'shimcha kuzatuv:

- fayl ko'rish URLi token bilan ishlaydi:
  - `api_server/file/{id}?token=<access_token>`
- upload `FormData` orqali yuboriladi:
  - `t.Http.upload.form("tender/attach", formData)`

Tekshirilgan natijalar:

- `GET https://api.mocrm.xt-xarid.uz/` -> `403` JSON, JWT talab qiladi
- `GET https://api.test.xt-xarid.uz/` -> `301` portga redirect
- `:8443` va `:8080` probe paytida barqaror javob bermadi

Xulosa:

- API hostlar va bir nechta konkret endpointlar topildi.
- `mocrm` taraf auth-only.
- `api.test` taraf uchun qo'shimcha browser/network capture kerak.

## 10. `https://xarid.ebirja.uz/uz/`

Holat:

- Audit vaqtida sahifa `500` qaytardi.
- Hozircha faqat `ebirja.uz` asosiy bundle ichidan `NEXT_PUBLIC_XARID_DOMAIN=https://xarid.ebirja.uz/` qiymati ko'rindi.
- Error page faqat Next runtime chunklarini berdi, resource-level API yo'llari chiqmagan.

Xulosa:

- Portal broken state'da bo'lgani uchun normal audit bo'lmadi.
- Bu manba uchun keyingi qadam: servis tiklangandan keyin qayta audit.

## Connector readiness

Darhol connector yozish mumkin:

- `stat-new.cooperation.uz`
- `new.cooperation.uz/auction`

Qisman tayyor, lekin auth/network capture kerak:

- `ebirja.uz`
- `xt-xarid.uz`
- `new-xarid.uzex.uz`

Hozircha bloklangan yoki broken:

- `xarid.ebirja.uz/uz/`

## Tavsiya etilgan keyingi ish tartibi

1. `stat-new.cooperation.uz` uchun connector yozish
2. `new.cooperation.uz/auction` uchun connector yozish
3. `new-xarid.uzex.uz` ni login bilan network capture qilish
4. `ebirja.uz` va `xt-xarid.uz` uchun authenticated browser capture qilish
5. `xarid.ebirja.uz` servis sog'lom holatga qaytgach qayta audit qilish
