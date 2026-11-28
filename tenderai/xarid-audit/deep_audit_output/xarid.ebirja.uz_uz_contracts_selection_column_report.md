# Deep Column Audit

URL: `https://xarid.ebirja.uz/uz/contracts/selection`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customer` score=10.0 reason=path~customer sample=ANDIJON SUV TA`MINOTI AJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `customer` score=10.0 reason=path~customer sample=KAMBAG‘ALLIK VA MEHNAT SOHASIDAGI LOYIHALARNI BOSHQARISH MARKAZI MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `customer` score=10.0 reason=path~customer sample=MASH`AL PROFESSIONAL FUTBOL KLUBI MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `customer` score=10.0 reason=path~customer sample=BAXMAL-AGRO STAR MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- Topilmadi

### Lot raqami -> `lot_display_no`
- Topilmadi

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `classifier` score=10.0 reason=path~classifier sample=Surma klapan endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `classifier_properties` score=10.0 reason=path~classifier sample=O'lchov birligi: dona endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `classifier_properties[0]` score=10.0 reason=path~classifier sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035

### Tovar/xizmatning texnik parametri -> `condition`
- `classifier_properties` score=23.0 reason=path~properties, path~classifier_properties, parameter_value sample=O'lchov birligi: dona endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `classifier_properties[0]` score=23.0 reason=path~properties, path~classifier_properties, parameter_value sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `description` score=20.0 reason=path~description, path~desc sample=клапан д 150 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035

### Boshlang'ich summa -> `start_cost`
- `total_price` score=12.0 reason=path~totalprice, numeric sample=2500000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 14:20:18 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-16 20:33:34 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-02 15:07:19 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-02 17:53:05 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### Shartnoma sanasi -> `deal_date`
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 14:20:18 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-16 20:33:34 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-02 15:07:19 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-02 17:53:05 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### Shartnoma raqami -> `contract_number`
- `number` score=10.0 reason=path~number sample=XO26015443 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `number` score=10.0 reason=path~number sample=XO26015343 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `number` score=10.0 reason=path~number sample=XO26013656 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `number` score=10.0 reason=path~number sample=XO26013686 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### Yetqazib beruvchi -> `provider_name`
- `producer` score=10.0 reason=path~producer sample=ULGURJI ELEKTRONIK MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `producer` score=10.0 reason=path~producer sample=SILVER RAIN PROJECT MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `producer` score=10.0 reason=path~producer sample=NAMOZGOH OMAD MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `producer` score=10.0 reason=path~producer sample=JIZZAX AFSONA QURILISH MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `number_purchased` score=12.0 reason=path~number_purchased, numeric sample=2.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `position_count` score=12.0 reason=path~position_count, numeric sample=23 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `position_count` score=12.0 reason=path~position_count, numeric sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `position_count` score=12.0 reason=path~position_count, numeric sample=8 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `position_count` score=12.0 reason=path~position_count, numeric sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### Shartnoma summasi -> `deal_cost`
- `total_price` score=32.0 reason=path~price, path~total_price, path~totalprice, numeric sample=2500000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `total_offer_price` score=22.0 reason=path~price, path~total_offer_price, numeric sample=2499826.5323243197 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `offer_price` score=12.0 reason=path~price, numeric sample=1249913.2661621599 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `unit_price` score=12.0 reason=path~price, numeric sample=1250000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035
- `price` score=12.0 reason=path~price, numeric sample=172830007 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20

### Shartnomaning holati -> `deal_status_name`
- `status` score=10.0 reason=path~status sample=200 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20
- `status` score=10.0 reason=path~status sample=200 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma
- `status` score=10.0 reason=path~status sample=200 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max
- `status` score=10.0 reason=path~status sample=200 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid.ebirja.uz/api/auth/session status=200
  - rows `$` count=1 shape=dict()
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender-view?id=17035 status=200
  - rows `$.result.tender.tender_classifiers` count=23 shape=dict(classifier, classifier_properties, country_of_origin, description, id, number_purchased, offer_price, total_offer_price, total_price, unit_price)
  - rows `$.result.tender.tender_classifiers[0].classifier_properties` count=1 shape=dict(field_index, field_state, field_value_state, id, lang, minfin_id, option, option_en, option_ru, option_uz, option_uzk, required, title, title_en, title_ru, title_uz, title_uzk)
  - rows `$.result.tender.tender_classifiers[1].classifier_properties` count=1 shape=dict(field_index, field_state, field_value_state, id, lang, minfin_id, option, option_en, option_ru, option_uz, option_uzk, required, title, title_en, title_ru, title_uz, title_uzk)
  - rows `$.result.tender.tender_classifiers[2].classifier_properties` count=1 shape=dict(field_index, field_state, field_value_state, id, lang, minfin_id, option, option_en, option_ru, option_uz, option_uzk, required, title, title_en, title_ru, title_uz, title_uzk)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=max status=200
  - rows `$.result.data` count=1 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20&search=ma status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=2&currentPage=1&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, position_count, price, producer, status, tender)
