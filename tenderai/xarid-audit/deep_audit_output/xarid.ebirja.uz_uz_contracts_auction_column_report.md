# Deep Column Audit

URL: `https://xarid.ebirja.uz/uz/contracts/auction`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customer` score=10.0 reason=path~customer sample=O‘ZBEKISTON RESPUBLIKASI ICHKI ISHLAR VAZIRLIGINING XAVFSIZ SHAHAR TIZIMLARINI RIVOJLANTIR DM endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `customer` score=10.0 reason=path~customer sample=O`ZBEKTELEKOM AJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `auction_type` score=10.0 reason=path~auction_type sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `auction_type` score=10.0 reason=path~auction_type sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Lot raqami -> `lot_display_no`
- `lot` score=10.0 reason=path~lot sample=26521007019600 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `lot` score=10.0 reason=path~lot sample=26521007013260 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `classifier` score=10.0 reason=path~classifier sample=Reaktiv quvvat kompensatsiyasi qurilmasi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.address` score=10.0 reason=path~classifier sample=Zangiota tum,Mustaqillik 20 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.classifier_id` score=10.0 reason=path~classifier sample=13249 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.count` score=10.0 reason=path~classifier sample=10.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.count_live` score=10.0 reason=path~classifier sample=0.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116

### Tovar/xizmatning texnik parametri -> `condition`
- `classifier_properties.description` score=40.0 reason=path~description, path~desc, path~properties, path~classifier_properties sample=Qurilma sanoat va tarqatish tarmoqlarida elektr energiyasi samaradorligini oshirish, quvvat koeffitsientini (cosF) yaxshilash va kuchlanishni barqarorlashtirish... endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.description` score=40.0 reason=path~description, path~desc, path~properties, path~classifier_properties sample=Генератор endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079
- `classifier_properties.address` score=20.0 reason=path~properties, path~classifier_properties sample=Zangiota tum,Mustaqillik 20 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.classifier_id` score=20.0 reason=path~properties, path~classifier_properties sample=13249 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.count` score=20.0 reason=path~properties, path~classifier_properties sample=10.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116

### Boshlang'ich summa -> `start_cost`
- `total_sum` score=12.0 reason=path~total_sum, numeric sample=925000000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `total_sum` score=12.0 reason=path~total_sum, numeric sample=2042492000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `classifier_properties.created_at` score=12.0 reason=path~created_at, date sample=2026-05-12 10:28:26 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.created_at` score=12.0 reason=path~created_at, date sample=2026-06-10 10:40:39 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:27:05 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `created_at` score=12.0 reason=path~created_at, date sample=2026-05-15 16:51:03 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Shartnoma sanasi -> `deal_date`
- `classifier_properties.created_at` score=12.0 reason=path~created_at, date sample=2026-05-12 10:28:26 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.created_at` score=12.0 reason=path~created_at, date sample=2026-06-10 10:40:39 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-17 16:27:05 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `created_at` score=12.0 reason=path~created_at, date sample=2026-05-15 16:51:03 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Shartnoma raqami -> `contract_number`
- `number` score=10.0 reason=path~number sample=XA26015487 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `number` score=10.0 reason=path~number sample=XA26012335 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Yetqazib beruvchi -> `provider_name`
- `producer` score=10.0 reason=path~producer sample=NOVA UNIQUE MCHJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `producer` score=10.0 reason=path~producer sample=YATT ALIMUXAMEDOVA SHAXNOZA ZAIDOVNA endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `quantity` score=12.0 reason=path~quantity, numeric sample=10.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `quantity` score=12.0 reason=path~quantity, numeric sample=5.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079
- `position_count` score=12.0 reason=path~position_count, numeric sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `position_count` score=12.0 reason=path~position_count, numeric sample=6 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `currency` score=10.0 reason=path~currency sample=000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### Shartnoma summasi -> `deal_cost`
- `total_offer_price` score=22.0 reason=path~price, path~total_offer_price, numeric sample=333000000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `total_offer_price` score=22.0 reason=path~price, path~total_offer_price, numeric sample=1102945680 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079
- `classifier_properties.tovarprice` score=12.0 reason=path~price, numeric sample=9250000000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `offer_price` score=12.0 reason=path~price, numeric sample=33300000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `price` score=12.0 reason=path~price, numeric sample=92500000 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116

### Shartnomaning holati -> `deal_status_name`
- `classifier_properties.status` score=10.0 reason=path~status sample=400 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116
- `classifier_properties.status` score=10.0 reason=path~status sample=400 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079
- `status` score=10.0 reason=path~status sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1
- `status` score=10.0 reason=path~status sample=2 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid.ebirja.uz/api/auth/session status=200
  - rows `$` count=1 shape=dict()
- `GET` https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1 status=200
  - rows `$.result.data` count=20 shape=dict(auction_type, created_at, currency, customer, id, lot, number, position_count, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=17079 status=200
  - rows `$.result.auction.auction_classifiers` count=1 shape=dict(classifier, classifier_properties, country_of_origin, description, offer_price, price, quantity, total_offer_price, total_sum)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=0&perPage=20&auction_type=1 status=200
  - rows `$.result.data` count=20 shape=dict(auction_type, created_at, currency, customer, id, lot, number, position_count, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-auction?expand=classifiers,moderating,history&currentPage=1&perPage=20&auction_type=1 status=200
  - rows `$.result.data` count=20 shape=dict(auction_type, created_at, currency, customer, id, lot, number, position_count, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-auction-view?id=14116 status=200
  - rows `$.result.auction.auction_classifiers` count=1 shape=dict(classifier, classifier_properties, country_of_origin, description, offer_price, price, quantity, total_offer_price, total_sum)
