# Deep Audit Columns Analysis (2026-06-18)

Bu hujjat `xarid-audit/deep_audit_output/*_column_report.json` va `*_network.json` natijalari asosida tuzildi.

Muhim izohlar:

- `xt-xarid.uz` reportlarida scoring shovqini bor. `rights_list.*`, servis `host`, config va UI fieldlar ko'p tushgan. Quyidagi ro'yxat raw top-candidate emas, balki sample key'lar asosidagi qo'lda tozalangan talqin.
- `xarid.uzex.uz/completed-deals/auction`, `xarid.ebirja.uz/uz/contracts/tender`, `xarid.ebirja.uz/uz/contracts/local-auction` capture paytida xato qaytargan, shu sabab real contract maydonlari olinmagan.
- `new.cooperation.uz`ning o'zi asosan offer/katalog darajasidagi ma'lumot beradi. Contract darajasidagi boy ma'lumotlar `stat-new.cooperation.uz`da ko'proq chiqdi.

## 1. `xarid.uzex.uz`

### `https://xarid.uzex.uz/completed-deals/shop/shop`

Topilgan real maydonlar:

- `lot_id`
- `lot_display_no`
- `product_name`
- `category_name`
- `condition`
- `amount`
- `deal_cost`
- `deal_date`
- `deal_status_name`
- `customer_name`
- `customer_inn`
- `customer_region_name`
- `provider_name`
- `provider_inn`
- `provider_region_name`
- `type_name`
- `product_code`
- `category_id`
- `pcp_count`
- `kazna_created_date`
- `kazna_status`
- `kazna_status_id`
- `kazna_payment_status`

Shablonda hozir yo'q, lekin saqlashga arziydigan maydonlar:

- `customer_region_name`
- `provider_region_name`
- `pcp_count`
- `kazna_created_date`
- `kazna_status`
- `kazna_status_id`
- `kazna_payment_status`

Auditda chiqmagan yoki kuchsiz:

- `measure`
- `currency`
- `contract_number`
- `start_cost`
- contract/protocol file path

### `https://xarid.uzex.uz/completed-deals/shop/national`

Struktura `shop/shop` bilan deyarli bir xil.

Topilgan real maydonlar:

- `lot_id`
- `lot_display_no`
- `product_name`
- `category_name`
- `condition`
- `amount`
- `deal_cost`
- `deal_date`
- `deal_status_name`
- `customer_name`
- `customer_inn`
- `customer_region_name`
- `provider_name`
- `provider_inn`
- `provider_region_name`
- `type_name`
- `product_code`
- `category_id`
- `pcp_count`
- `kazna_created_date`
- `kazna_status`
- `kazna_status_id`
- `kazna_payment_status`

### `https://xarid.uzex.uz/completed-deals/auction`

Capture holati:

- `xarid-api-auction.uzex.uz/Common/GetCompletedDeals` `500` qaytargan
- faqat reference va category ro'yxatlari ko'ringan

Ko'ringan reference maydonlar:

- `category_id`
- `category_name`
- `product_code`
- `type_id`
- `created_date`
- `file_path`

Xulosa:

- bu route uchun qayta audit kerak
- ehtimol filter/payload yoki boshqa API endpoint kerak bo'ladi

## 2. `etender.uzex.uz`

### `https://etender.uzex.uz/deals-list`

Topilgan real maydonlar:

- `deal_id`
- `display_no`
- `trade_id`
- `category_name`
- `customer_name`
- `customer_inn`
- `customer_type_name`
- `provider_name`
- `provider_inn`
- `deal_date`
- `deal_cost`
- `start_cost`
- `currency_name`
- `deal_status_name`
- `proposal_status_name`
- `deal_contract_status_name`
- `deal_contract_kazna_status_id`
- `deal_contract_kazna_status_name`
- `participants_count`
- `contract_file_path`
- `contract_file_name`
- `contract_file_ext`
- `contract_file_date`
- `contract_file_sizes`
- `additional_protocol_file_path`
- `additional_protocol_file_name`
- `additional_protocol_file_ext`
- `additional_protocol_file_date`
- `additional_protocol_file_sizes`
- `bids`

Shablonda hozir yo'q, lekin saqlashga arziydigan maydonlar:

- `customer_type_name`
- `participants_count`
- `deal_contract_status_name`
- `deal_contract_kazna_status_id`
- `deal_contract_kazna_status_name`
- `contract_file_name`
- `contract_file_ext`
- `contract_file_date`
- `contract_file_sizes`
- `additional_protocol_file_name`
- `additional_protocol_file_ext`
- `additional_protocol_file_date`
- `additional_protocol_file_sizes`
- `trade_id`
- `bids`

Auditda ko'rinmagan:

- list endpoint ichida aniq `condition`
- `amount`
- `measure`
- `begin_date`

Izoh:

- `condition`ni etender'da list API emas, detail / criteria API orqali yig'ish kerak

## 3. `new.cooperation.uz`

### `https://new.cooperation.uz/auction`

Topilgan real maydonlar:

- `lotNumber`
- `propertyNumber`
- `propertyName`
- `startPrice`
- `currentPrice`
- `nextPrice`
- `price`
- `productQuantity`
- `quantity`
- `measure`
- `providerCount`
- `beginDate`
- `endDate`
- `region`
- `address`
- `timeLeft`
- `status`
- `statusId`
- `enktCode`
- `companyName`

Shablonda hozir yo'q, lekin saqlashga arziydigan maydonlar:

- `providerCount`
- `currentPrice`
- `nextPrice`
- `timeLeft`
- `address`
- `region`
- `enktCode`

### `https://new.cooperation.uz/e-catalog?type=product`
### `https://new.cooperation.uz/e-catalog/10`

Ikki route bir xil oiladagi API'ni ishlatyapti.

Topilgan real maydonlar:

- `offerNumber`
- `typeOffer`
- `productName`
- `productNameUz`
- `productNameCyrl`
- `category`
- `productQuantity`
- `measureName`
- `unitPrice`
- `statusDate`
- `publicEndDate`
- `regionId`
- `regionName`
- `districtId`
- `districtName`
- `districtCode`
- `companyEnktName`
- `companyTnvedName`
- `firstCompanyEnktCode`
- `firstTnvedCategoryId`
- `isInnovative`
- `status`
- `statusCode`
- `positionNumber`
- `createDate`

Shablonda hozir yo'q, lekin saqlashga arziydigan maydonlar:

- `regionId`
- `regionName`
- `districtId`
- `districtName`
- `districtCode`
- `companyEnktName`
- `companyTnvedName`
- `firstCompanyEnktCode`
- `firstTnvedCategoryId`
- `isInnovative`
- `statusCode`
- `positionNumber`
- `createDate`

### `https://new.cooperation.uz/e-shop`
### `https://new.cooperation.uz/local-shop`

Ikki route bir xil oiladagi offer ma'lumotini berayapti.

Topilgan real maydonlar:

- `offerNumber`
- `enktCode`
- `enktProductId`
- `propertyName`
- `propertyValueName`
- `enktPropertyId`
- `enktPropertyValueId`
- `measure`
- `price`
- `minQuantity`
- `maxQuantity`
- `startDate`
- `endDate`
- `timeLeft`
- `regionId`
- `regionName`
- `files`
- `status`
- `type`

Shablonda hozir yo'q, lekin saqlashga arziydigan maydonlar:

- `propertyValueName`
- `enktProductId`
- `enktPropertyId`
- `enktPropertyValueId`
- `minQuantity`
- `maxQuantity`
- `files`
- `timeLeft`
- `regionId`
- `regionName`

Xulosa `new.cooperation.uz` oilasi bo'yicha:

- ko'proq offer/katalog darajasidagi ma'lumot bor
- completed contract uchun asosiy manba sifatida `stat-new.cooperation.uz` kuchliroq

## 4. `stat-new.cooperation.uz`

### `https://stat-new.cooperation.uz/all-deals?tab=auction`

Topilgan real maydonlar:

- `contractNumber`
- `contractAmount`
- `startPrice`
- `amount`
- `quantity`
- `measure`
- `customerName`
- `customerTin`
- `customerRegionId`
- `customerDistrictId`
- `producerName`
- `producerTin`
- `producerRegionId`
- `producerDistrictId`
- `dealTime`
- `beginDate`
- `endDate`
- `lotNumber`
- `offerCount`
- `statusId`
- `enktCode`
- `countryId`
- `countryModel`
- `positionNumber`
- `products`
- `price`

### `https://stat-new.cooperation.uz/all-deals?tab=e-catalog`

Topilgan real maydonlar:

- `contractNumber`
- `contractAmount`
- `contractDate`
- `startPrice`
- `amount`
- `measure`
- `unitPrice`
- `customerName`
- `customerTin`
- `customerRegion`
- `customerRegionId`
- `customerDistrict`
- `customerDistrictId`
- `producerName`
- `producerTin`
- `producerRegion`
- `producerRegionId`
- `producerDistrict`
- `producerDistrictId`
- `statusId`
- `statusName`
- `type`
- `typeOffer`
- `lotNumber`
- `beginDate`
- `endDate`
- `docId`
- `factExecuteAmount`
- `cancelType`
- `participantCount`
- `offerCount`
- `enktCode`
- `hsCode`
- `countryId`
- `countryModel`
- `positionNumber`
- `updatedAt`

### `https://stat-new.cooperation.uz/all-deals?tab=eshop`

Topilgan real maydonlar:

- `contractNumber`
- `contractAmount`
- `amount`
- `measure`
- `customerName`
- `customerTin`
- `producerName`
- `producerTin`
- `productName`
- `dealTime`
- `beginDate`
- `endDate`
- `lotNumber`
- `offerType`
- `statusId`
- `enktCode`
- `manufacturerCountry`
- `countryId`
- `countryModel`
- `positionNumber`
- `price`

Shablonda hozir yo'q, lekin saqlashga arziydigan umumiy maydonlar:

- `customerRegion`
- `customerRegionId`
- `customerDistrict`
- `customerDistrictId`
- `producerRegion`
- `producerRegionId`
- `producerDistrict`
- `producerDistrictId`
- `statusId`
- `offerCount`
- `participantCount`
- `docId`
- `factExecuteAmount`
- `cancelType`
- `hsCode`
- `countryId`
- `countryModel`
- `positionNumber`
- `manufacturerCountry`

Xulosa:

- `stat-new.cooperation.uz` completed/deal struktura uchun eng foydali cooperation manbasi

## 5. `xarid.ebirja.uz`

### `https://xarid.ebirja.uz/uz/contracts/shop`

Topilgan real maydonlar:

- `customer`
- `number`
- `price`
- `currency`
- `producer`
- `status`
- `order.lot_number`
- `created_at`
- `type`
- `title`
- `title_uz`
- `title_uzk`
- `title_ru`
- `title_en`
- `classifierProperties`

Izoh:

- `classifierProperties` ichida nom, parametr, unit va boshqa classifier atributlari bor
- collector'da aynan shu nested fieldlarni ajratib olish kerak

### `https://xarid.ebirja.uz/uz/contracts/national-shop`

Topilgan real maydonlar:

- `customer`
- `number`
- `price`
- `currency`
- `producer`
- `status`
- `created_at`
- `type`
- `title`
- `title_uz`
- `title_uzk`
- `title_ru`
- `title_en`
- `classifierProperties`

### `https://xarid.ebirja.uz/uz/contracts/auction`

Topilgan real maydonlar:

- `lot`
- `number`
- `customer`
- `producer`
- `currency`
- `auction_type`
- `classifier`
- `classifier_properties.description`
- `quantity`
- `total_sum`
- `offer_price`
- `total_offer_price`
- `country_of_origin`
- `position_count`
- `status`

### `https://xarid.ebirja.uz/uz/contracts/selection`

Topilgan real maydonlar:

- `customer`
- `number`
- `producer`
- `currency`
- `classifier`
- `classifier_properties`
- `number_purchased`
- `total_price`
- `total_offer_price`
- `offer_price`
- `unit_price`
- `country_of_origin`
- `status`
- `title`
- `title_uz`
- `title_uzk`
- `title_ru`
- `title_en`
- `minfin_id`

### `https://xarid.ebirja.uz/uz/contracts/offer-requests`

Topilgan real maydonlar:

- `customer`
- `number`
- `producer`
- `classifier`
- `classifier_properties.description`
- `quantity`
- `total_sum`
- `offer_price`
- `total_offer_price`
- `status`
- `position_count`
- `classifierProperty`

Izoh:

- `classifierProperty` va `classifier_properties` ichidan `measure`, `description`, `country_of_origin`, ba'zan count/unit chiqadi

### `https://xarid.ebirja.uz/uz/contracts/tender`
### `https://xarid.ebirja.uz/uz/contracts/local-auction`

Capture holati:

- page `500` qaytargan
- real business rowlar capture bo'lmagan

Shablonda hozir yo'q, lekin `ebirja` oilasida saqlashga arziydigan maydonlar:

- `offer_price`
- `total_offer_price`
- `unit_price`
- `country_of_origin`
- `position_count`
- `minfin_id`
- ko'p tilli nomlar: `title_uz`, `title_ru`, `title_en`

## 6. `xt-xarid.uz`

Umumiy xulosa:

- route'larda ma'lumot bor
- lekin audit capture ichiga UI/config/service payloadlar ham kirgan
- collector actual procurement detail endpoint'larni ajratib olsa, bu oila juda boy ma'lumot beradi

### `https://xt-xarid.uz/procedure/tender`

Ko'ringan real maydonlar:

- `lot_id`
- `proc_id`
- `item_id`
- `product_id`
- `product_name`
- `category`
- `category_id`
- `category_type`
- `amount`
- `unit`
- `price`
- `total_sum_lot`
- `totalcost`
- `currency`
- `status`
- `remain_time`
- `part_count`
- `good_count`
- `item_count`
- `updated_at`
- `prop_name`
- `val_name`
- `inn`
- `director_inn`
- `director_name`
- `legal_area_id`
- `registration_status`
- `close_docs_objections_at`
- `docs_objections_remain_time`

### `https://xt-xarid.uz/procedure/selection`

Ko'ringan real maydonlar:

- `lot_id`
- `proc_id`
- `item_id`
- `product`
- `product_properties`
- `amount`
- `unit`
- `price`
- `total_sum_lot`
- `totalcost`
- `currency`
- `status`
- `remain_time`
- `part_count`
- `good_count`
- `lot_count`
- `item_count`
- `updated_at`
- `category`
- `category_id`
- `category_type`
- `node_name`
- `row_id`
- `close_docs_objections_at`
- `docs_objections_remain_time`

### `https://xt-xarid.uz/procedure/request_proposals`

Ko'ringan real maydonlar:

- `lot_id`
- `proc_id`
- `item_id`
- `item_count`
- `total_sum_lot`
- `amount`
- `price`
- `totalcost_item`
- `unit`
- `contract_id`
- `contract_number`
- `company_id`
- `company_name`
- `inn`
- `director_name`
- `buyer_type_id`
- `currency`
- `good_count`
- `lot_count`
- `multilot`
- `is_new_multilot`
- `part_count`
- `remain_time`
- `status`
- `fulltitle`
- `prop_name`
- `val_name`

### `https://xt-xarid.uz/procedure/reduction`

Ko'ringan real maydonlar:

- `lot_id`
- `proc_id`
- `product_id`
- `product_name`
- `category`
- `category_id`
- `category_type`
- `amount`
- `unit`
- `price`
- `start_price`
- `last_price`
- `totalcost`
- `currency`
- `status`
- `remain_time`
- `part_count`
- `good_count`
- `contract_pay_percent`
- `positions_id`
- `type_item`
- `count_goods`
- `count_service`
- `expense_item_code`
- `updated_at`
- `product_properties`
- `prop_name`
- `val_name`

### `https://xt-xarid.uz/procedure/local_reduction`

Ko'ringan real maydonlar:

- `meta.company_name`
- `lot_id`
- `item_id`
- `start_price`
- `last_price`
- `currency`
- `status`
- `remain_time`
- `part_count`
- `good_count`
- `contract_pay_percent`
- `amount`
- `code`
- `sum`
- `title`
- `prop_name`
- `val_name`

### `https://xt-xarid.uz/procedure/master_agreement`

Ko'ringan real maydonlar:

- `lot_id`
- `category`
- `category_id`
- `category_type`
- `item_count`
- `total_sum_lot`
- `amount`
- `price`
- `totalcost_item`
- `totalcost`
- `unit`
- `currency`
- `good_count`
- `part_count`
- `status`
- `title`
- `code`

### `https://xt-xarid.uz/procedure/ad`
### `https://xt-xarid.uz/procedure/nad`

Ko'ringan real maydonlar:

- `product_id`
- `product_name`
- `amount`
- `unit`
- `price`
- `currency`
- `status`
- `remain_time`
- `min_amount`
- `owner_legal_area_id`
- `owner_registration_status`
- `gnk_code`
- `okei_id`
- `code2`
- `prop_name`
- `val_name`
- `value_id`

`xt-xarid` oilasi bo'yicha saqlashga arziydigan qo'shimcha maydonlar:

- `proc_id`
- `item_id`
- `item_count`
- `lot_count`
- `good_count`
- `part_count`
- `start_price`
- `last_price`
- `contract_pay_percent`
- `remain_time`
- `close_docs_objections_at`
- `docs_objections_remain_time`
- `buyer_type_id`
- `company_id`
- `company_name`
- `inn`
- `director_name`
- `director_inn`
- `legal_area_id`
- `registration_status`
- `gnk_code`
- `okei_id`
- `code2`

## 7. Umumiy qo'shimcha DB ustunlar tavsiyasi

Hozirgi umumiy shablonga qo'shish mumkin bo'lgan foydali ustunlar:

- `customer_region_name`
- `customer_region_id`
- `customer_district_name`
- `customer_district_id`
- `provider_region_name`
- `provider_region_id`
- `provider_district_name`
- `provider_district_id`
- `status_id`
- `status_code`
- `customer_type_name`
- `buyer_type_id`
- `participants_count`
- `offer_count`
- `provider_count`
- `part_count`
- `contract_status_name`
- `kazna_status`
- `kazna_status_id`
- `kazna_payment_status`
- `created_at`
- `end_date`
- `time_left`
- `position_number`
- `product_code`
- `hs_code`
- `enkt_code`
- `country_of_origin`
- `doc_id`
- `fact_execute_amount`

File metadata bo'yicha ham qo'shish mumkin:

- `contract_file_name`
- `contract_file_ext`
- `contract_file_size_bytes`
- `contract_file_date`
- `additional_protocol_file_name`
- `additional_protocol_file_ext`
- `additional_protocol_file_size_bytes`
- `additional_protocol_file_date`

## 8. Yig'ish uchun ustuvorlik

Birinchi navbatda umumiy shablonga yaxshi tushadigan oilalar:

- `etender.uzex.uz`
- `xarid.uzex.uz` `shop/shop`
- `xarid.uzex.uz` `shop/national`
- `stat-new.cooperation.uz`
- `xarid.ebirja.uz` `auction`
- `xarid.ebirja.uz` `shop`
- `xarid.ebirja.uz` `national-shop`
- `xarid.ebirja.uz` `selection`
- `xarid.ebirja.uz` `offer-requests`

Ikkinchi navbat:

- `new.cooperation.uz` oilasi
- `xt-xarid.uz` oilasi

Sabab:

- `new.cooperation.uz`da completed contract emas, ko'proq offer/katalog signal bor
- `xt-xarid.uz`da data boy, lekin actual collector uchun endpoint filtering va field mappingni alohida tozalash kerak
