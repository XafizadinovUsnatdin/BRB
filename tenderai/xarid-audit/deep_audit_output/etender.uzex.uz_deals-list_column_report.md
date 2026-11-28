# Deep Column Audit

URL: `https://etender.uzex.uz/deals-list`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customer_name` score=30.0 reason=path~customer, path~customername, path~customer_name sample=Гулистон ва Театр журналлари бирлашган тахририяти давлат муассасаси endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `customer_inn` score=10.0 reason=path~customer sample=307774449 endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `customer_type_name` score=10.0 reason=path~customer sample=Budget buyurtmachi endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `customer_type_name` score=10.0 reason=path~type_name sample=Budget buyurtmachi endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Lot raqami -> `lot_display_no`
- `display_no` score=10.0 reason=path~display_no sample=26110012495594 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Tovar/xizmatning kategoriyasi -> `category_name`
- `category_name` score=30.0 reason=path~category, path~category_name, path~category.name sample=“Guliston” Va “Teatr” jurnallarining 2026-yil 3-sonlarini choп etish xizmati uchun endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Tovar/xizmatning nomi -> `product_name`
- `category_name` score=10.0 reason=path~name sample=“Guliston” Va “Teatr” jurnallarining 2026-yil 3-sonlarini choп etish xizmati uchun endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `currency_name` score=10.0 reason=path~name sample=Сум endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `customer_name` score=10.0 reason=path~name sample=Гулистон ва Театр журналлари бирлашган тахририяти давлат муассасаси endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `customer_type_name` score=10.0 reason=path~name sample=Budget buyurtmachi endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `deal_contract_kazna_status_name` score=10.0 reason=path~name sample=Yuborilmadi endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Tovar/xizmatning texnik parametri -> `condition`
- Topilmadi

### Boshlang'ich summa -> `start_cost`
- `start_cost` score=12.0 reason=path~start, numeric sample=168300000.0 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- Topilmadi

### Shartnoma sanasi -> `deal_date`
- `deal_date` score=12.0 reason=path~deal_date, date sample=2026-06-17T16:50:13 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Shartnoma raqami -> `contract_number`
- `deal_contract_kazna_status_id` score=10.0 reason=path~contract sample=0 endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `deal_contract_kazna_status_name` score=10.0 reason=path~contract sample=Yuborilmadi endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `deal_contract_status_name` score=10.0 reason=path~contract sample=Biriktirilmagan endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Yetqazib beruvchi -> `provider_name`
- `provider_name` score=20.0 reason=path~provider, path~provider_name sample=MChJ SILVER STAR PRINT endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `provider_inn` score=10.0 reason=path~provider sample=303001178 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- `provider_inn` score=10.0 reason=path~provider_inn sample=303001178 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Miqdori -> `amount`
- Topilmadi

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `currency_name` score=20.0 reason=path~currency, path~currency_name sample=Сум endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `value` score=5.0 reason=currency_value sample=USD - Доллар США endpoint=GET https://apietender.uzex.uz/api/Libs/GetCurrencies

### Shartnoma summasi -> `deal_cost`
- `deal_cost` score=22.0 reason=path~deal_cost, path~deal_cost, numeric sample=158400000.0 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### Shartnomaning holati -> `deal_status_name`
- `deal_contract_kazna_status_name` score=40.0 reason=path~status, path~status_name, path~statusname, path~kazna_status sample=Yuborilmadi endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `deal_status_name` score=40.0 reason=path~status, path~status_name, path~statusname, path~deal_status sample=Bayonnoma shakllantirilgan endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `deal_contract_status_name` score=30.0 reason=path~status, path~status_name, path~statusname sample=Biriktirilmagan endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `proposal_status_name` score=30.0 reason=path~status, path~status_name, path~statusname sample=Протокол сформирован endpoint=POST https://apietender.uzex.uz/api/common/DealsList
- `deal_contract_kazna_status_id` score=20.0 reason=path~status, path~kazna_status sample=0 endpoint=POST https://apietender.uzex.uz/api/common/DealsList

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://apietender.uzex.uz/api/Libs/GetCategories status=200
  - rows `$` count=35 shape=dict(id, name)
- `GET` https://apietender.uzex.uz/api/Libs/GetRegions status=200
  - rows `$` count=14 shape=dict(id, name)
- `GET` https://apietender.uzex.uz/api/Libs/GetCurrencies status=200
  - rows `$` count=8 shape=dict(id, name)
- `POST` https://apietender.uzex.uz/api/Common/GetNotifications status=200
- `GET` https://apietender.uzex.uz/api/Common/GetDealStatus status=200
  - rows `$` count=15 shape=dict(id, name)
- `POST` https://apietender.uzex.uz/api/common/DealsList status=200
  - rows `$` count=19 shape=dict(additional_protocol_file_date, additional_protocol_file_ext, additional_protocol_file_name, additional_protocol_file_path, additional_protocol_file_sizes, beneficiary, can_comment, category_name, contract_file_date, contract_file_ext, contract_file_name, contract_file_path, contract_file_sizes, currency_name, customer_inn, customer_name, customer_type_name, deal_contract_date, deal_contract_kazna_status_id, deal_contract_kazna_status_name)
- `POST` https://apietender.uzex.uz/api/common/DealsList status=200
  - rows `$` count=19 shape=dict(additional_protocol_file_date, additional_protocol_file_ext, additional_protocol_file_name, additional_protocol_file_path, additional_protocol_file_sizes, beneficiary, can_comment, category_name, contract_file_date, contract_file_ext, contract_file_name, contract_file_path, contract_file_sizes, currency_name, customer_inn, customer_name, customer_type_name, deal_contract_date, deal_contract_kazna_status_id, deal_contract_kazna_status_name)
- `GET` https://apietender.uzex.uz/api/Common/GetCriteriaFiles/488705 status=200
  - rows `$` count=12 shape=dict(bids, field_id, name)
- `GET` https://apietender.uzex.uz/api/Libs/GetDistricts?regionId=2 status=200
  - rows `$` count=19 shape=dict(id, name)
- `GET` https://apietender.uzex.uz/api/Libs/GetDistricts?regionId=3049 status=200
  - rows `$` count=20 shape=dict(id, name)
- `GET` https://apietender.uzex.uz/api/Libs/GetDistricts?regionId=12 status=200
- `POST` https://apietender.uzex.uz/api/common/DealsList status=200
- `POST` https://apietender.uzex.uz/api/common/DealsList status=200
  - rows `$` count=19 shape=dict(additional_protocol_file_date, additional_protocol_file_ext, additional_protocol_file_name, additional_protocol_file_path, additional_protocol_file_sizes, beneficiary, can_comment, category_name, contract_file_date, contract_file_ext, contract_file_name, contract_file_path, contract_file_sizes, currency_name, customer_inn, customer_name, customer_type_name, deal_contract_date, deal_contract_kazna_status_id, deal_contract_kazna_status_name)
