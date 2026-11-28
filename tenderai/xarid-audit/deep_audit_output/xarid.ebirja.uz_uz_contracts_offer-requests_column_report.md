# Deep Column Audit

URL: `https://xarid.ebirja.uz/uz/contracts/offer-requests`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customer` score=10.0 reason=path~customer sample="Ўзбекистон" локомотив депоси endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- Topilmadi

### Lot raqami -> `lot_display_no`
- Topilmadi

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `classifier` score=10.0 reason=path~classifier sample=Erkaklar uchun forma shimi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifierProperty` score=10.0 reason=path~classifier sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifier_properties.classifier` score=10.0 reason=path~classifier sample=Erkaklar uchun forma shimi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifier_properties.description` score=10.0 reason=path~classifier sample=Эркаклар учун махсус кийим тўплами endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifier_properties.plan_schedule_classifier_id` score=10.0 reason=path~classifier sample=46825 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19

### Tovar/xizmatning texnik parametri -> `condition`
- `classifier_properties.description` score=40.0 reason=path~description, path~desc, path~properties, path~classifier_properties sample=Эркаклар учун махсус кийим тўплами endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifier_properties.unit[0].classifierProperty` score=33.0 reason=path~properties, path~property, path~classifier_properties, parameter_value sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifier_properties.classifier` score=20.0 reason=path~properties, path~classifier_properties sample=Erkaklar uchun forma shimi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `classifier_properties.plan_schedule_classifier_id` score=20.0 reason=path~properties, path~classifier_properties sample=46825 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `description` score=20.0 reason=path~description, path~desc sample=Эркаклар учун махсус кийим тўплами endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19

### Boshlang'ich summa -> `start_cost`
- `total_sum` score=12.0 reason=path~total_sum, numeric sample=559801520 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-16 15:49:50 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### Shartnoma sanasi -> `deal_date`
- `created_at` score=12.0 reason=path~created_at, date sample=2026-06-16 15:49:50 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### Shartnoma raqami -> `contract_number`
- `number` score=10.0 reason=path~number sample=26521138015921 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### Yetqazib beruvchi -> `provider_name`
- `producer` score=10.0 reason=path~producer sample=TEMIRYO‘LINFRATUZILMA AJ endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `quantity` score=12.0 reason=path~quantity, numeric sample=2000.00 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `position_count` score=12.0 reason=path~position_count, numeric sample=1 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### O'lchov birligi -> `measure`
- `classifier_properties.unit[0].classifierProperty` score=10.0 reason=path~unit sample=O'lchov birligi endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- `total_offer_price` score=22.0 reason=path~price, path~total_offer_price, numeric sample=559801520 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `offer_price` score=12.0 reason=path~price, numeric sample=279900.76 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `price` score=12.0 reason=path~price, numeric sample=279900.76 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19
- `price` score=12.0 reason=path~price, numeric sample=559801520 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### Shartnomaning holati -> `deal_status_name`
- `status` score=10.0 reason=path~status sample=3 endpoint=GET https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid.ebirja.uz/api/auth/session status=200
  - rows `$` count=1 shape=dict()
- `GET` https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=19 shape=dict(created_at, customer, id, number, offer_request, position_count, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-offer-request-view?id=19 status=200
  - rows `$.result.offer_request.offer_request_classifiers` count=1 shape=dict(classifier, classifier_properties, description, offer_price, price, quantity, total_offer_price, total_sum)
  - rows `$.result.offer_request.offer_request_classifiers[0].classifier_properties.unit` count=3 shape=dict(classifierProperty)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=19 shape=dict(created_at, customer, id, number, offer_request, position_count, price, producer, status)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20&search=sha status=200
  - rows `$` count=1 shape=dict(errors, result)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-offer-request?expand=classifiers,moderating,history&currentPage=0&perPage=20 status=200
  - rows `$.result.data` count=19 shape=dict(created_at, customer, id, number, offer_request, position_count, price, producer, status)
