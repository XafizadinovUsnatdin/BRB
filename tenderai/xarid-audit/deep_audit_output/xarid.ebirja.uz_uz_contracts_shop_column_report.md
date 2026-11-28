# Deep Column Audit

URL: `https://xarid.ebirja.uz/uz/contracts/shop`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customer` score=10.0 reason=path~customer sample=CHIRCHIQ AVIATSIYA TA`MIRLASH ZAVODI DM endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `customer` score=10.0 reason=path~customer sample=CHIRCHIQ AVIATSIYA TA`MIRLASH ZAVODI DM endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `customer` score=10.0 reason=path~customer sample=CHIRCHIQ AVIATSIYA TA`MIRLASH ZAVODI DM endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `customer` score=10.0 reason=path~customer sample=CHIRCHIQ AVIATSIYA TA`MIRLASH ZAVODI DM endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `customer` score=10.0 reason=path~customer sample=DORKOMPLEKTSNAB SERVIS MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- Topilmadi

### Lot raqami -> `lot_display_no`
- `order.lot_number` score=40.0 reason=path~lot, path~lotnumber, path~lot_number, path~order.lot_number sample=26521008020410 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `order.lot_number` score=40.0 reason=path~lot, path~lotnumber, path~lot_number, path~order.lot_number sample=26521008020410 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `order.lot_number` score=40.0 reason=path~lot, path~lotnumber, path~lot_number, path~order.lot_number sample=26521008020410 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `order.lot_number` score=40.0 reason=path~lot, path~lotnumber, path~lot_number, path~order.lot_number sample=26521008020410 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `order.lot_number` score=40.0 reason=path~lot, path~lotnumber, path~lot_number, path~order.lot_number sample=26521008020814 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `classifierProperties` score=10.0 reason=path~classifier sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop-view?id=17048
- `classifierProperties` score=10.0 reason=path~classifier sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop-view?id=17091

### Tovar/xizmatning texnik parametri -> `condition`
- `classifierProperties` score=23.0 reason=path~properties, path~classifier_properties, parameter_value sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop-view?id=17048
- `classifierProperties` score=23.0 reason=path~properties, path~classifier_properties, parameter_value sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop-view?id=17091

### Boshlang'ich summa -> `start_cost`
- Topilmadi

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 15:21:05 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Shartnoma sanasi -> `deal_date`
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:57:04 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 15:21:05 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Shartnoma raqami -> `contract_number`
- `number` score=10.0 reason=path~number sample=XD26015499 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `order.lot_number` score=10.0 reason=path~number sample=26521008020410 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `number` score=10.0 reason=path~number sample=XD26015499 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `order.lot_number` score=10.0 reason=path~number sample=26521008020410 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `number` score=10.0 reason=path~number sample=XD26015499 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av

### Yetqazib beruvchi -> `provider_name`
- `producer` score=10.0 reason=path~producer sample=LIDER TEAM MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `producer` score=10.0 reason=path~producer sample=LIDER TEAM MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `producer` score=10.0 reason=path~producer sample=LIDER TEAM MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `producer` score=10.0 reason=path~producer sample=LIDER TEAM MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `producer` score=10.0 reason=path~producer sample=GEAR HUB MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- Topilmadi

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Shartnoma summasi -> `deal_cost`
- `price` score=12.0 reason=path~price, numeric sample=100000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `price` score=12.0 reason=path~price, numeric sample=100000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `price` score=12.0 reason=path~price, numeric sample=100000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `price` score=12.0 reason=path~price, numeric sample=100000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `price` score=12.0 reason=path~price, numeric sample=4470000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### Shartnomaning holati -> `deal_status_name`
- `status` score=10.0 reason=path~status sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20
- `status` score=10.0 reason=path~status sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a
- `status` score=10.0 reason=path~status sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av
- `status` score=10.0 reason=path~status sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia
- `status` score=10.0 reason=path~status sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid.ebirja.uz/api/auth/session status=200
  - rows `$` count=1 shape=dict()
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=a status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=av status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20&search=avia status=200
  - rows `$.result.data` count=14 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop-view?id=17091 status=200
  - rows `$.result.order.product_log.region` count=32 shape=dict(id, parent, title_en, title_ru, title_uz, title_uzk, type)
  - rows `$.result.order.product_log.images` count=1 shape=dict(day, hash, id, path, size, title, type)
  - rows `$.result.order.product_log.classifier_properties` count=1 shape=dict(classifierProperties, id)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=1&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop?type=e-shop&currentPage=2&perPage=20 status=200
  - rows `$.result.data` count=20 shape=dict(created_at, currency, customer, id, number, order, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-shop-view?id=17048 status=200
  - rows `$.result.order.product_log.region` count=205 shape=dict(id, parent, title_en, title_ru, title_uz, title_uzk, type)
  - rows `$.result.order.product_log.images` count=1 shape=dict(day, hash, id, path, size, title, type)
  - rows `$.result.order.product_log.classifier_properties` count=1 shape=dict(classifierProperties, id)
