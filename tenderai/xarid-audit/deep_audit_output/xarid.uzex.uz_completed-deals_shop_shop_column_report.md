# Deep Column Audit

URL: `https://xarid.uzex.uz/completed-deals/shop/shop`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customer_name` score=30.0 reason=path~customer, path~customername, path~customer_name sample=RES.IXTISOSLASH.DERMAT.VA KOSM endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `customer_inn` score=10.0 reason=path~customer sample=201178674 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `customer_region_name` score=10.0 reason=path~customer sample=город Ташкент endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `type_name` score=10.0 reason=path~type_name sample=Корпоратив endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Lot raqami -> `lot_display_no`
- `lot_display_no` score=30.0 reason=path~lot, path~lot_display_no, path~display_no sample=261210085344363 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `lot_id` score=10.0 reason=path~lot sample=5344363 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Tovar/xizmatning kategoriyasi -> `category_name`
- `category_name` score=30.0 reason=path~category, path~category_name, path~category.name sample=Вещества химические и продукты химические endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Tovar/xizmatning nomi -> `product_name`
- `product_name` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=Эссенция для питания и ухода за кожей лица endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `category_name` score=10.0 reason=path~name sample=Вещества химические и продукты химические endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `customer_name` score=10.0 reason=path~name sample=RES.IXTISOSLASH.DERMAT.VA KOSM endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `customer_region_name` score=10.0 reason=path~name sample=город Ташкент endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `deal_status_name` score=10.0 reason=path~name sample=Новая endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Tovar/xizmatning texnik parametri -> `condition`
- `condition` score=13.0 reason=path~condition, parameter_value sample=Mahsulot: Bilimdon intellektual ilovasiga uchun promokod va stol o'yini to'plami Tili: O'zbekcha Turi: Mobil ilova va intellektual stol o'yini Tavsif: 3-10 kish... endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Boshlang'ich summa -> `start_cost`
- Topilmadi

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- Topilmadi

### Shartnoma sanasi -> `deal_date`
- `deal_date` score=12.0 reason=path~deal_date, date sample=2026-06-17T16:29:52 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Shartnoma raqami -> `contract_number`
- Topilmadi

### Yetqazib beruvchi -> `provider_name`
- `provider_name` score=20.0 reason=path~provider, path~provider_name sample="BELLA SYSTECH" MCHJ endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `provider_inn` score=10.0 reason=path~provider sample=307349588 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `provider_region_name` score=10.0 reason=path~provider sample=город Ташкент endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- `provider_inn` score=10.0 reason=path~provider_inn sample=307349588 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Miqdori -> `amount`
- `amount` score=12.0 reason=path~amount, numeric sample=200.0 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- `deal_cost` score=22.0 reason=path~deal_cost, path~deal_cost, numeric sample=34000000.0 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### Shartnomaning holati -> `deal_status_name`
- `deal_status_name` score=40.0 reason=path~status, path~status_name, path~statusname, path~deal_status sample=Новая endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `kazna_status` score=20.0 reason=path~status, path~kazna_status sample=Договор Незарегистрирован endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `kazna_status_id` score=20.0 reason=path~status, path~kazna_status sample=0 endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals
- `kazna_payment_status` score=10.0 reason=path~status sample=Не оплачен endpoint=POST https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid-api-shop.uzex.uz/Common/GetDealStatuses status=200
  - rows `$` count=8 shape=dict(id, name)
- `POST` https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals status=200
  - rows `$` count=11 shape=dict(amount, beneficiary, category_name, condition, customer_inn, customer_name, customer_region_name, deal_cost, deal_date, deal_id, deal_status_name, display_on_national, display_on_shop, founder, is_budget, js_properties, kazna_created_date, kazna_payment_status, kazna_status, kazna_status_id)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetRegions status=200
  - rows `$` count=14 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetCategories status=200
  - rows `$` count=88 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Common/GetNews status=200
  - rows `$` count=50 shape=dict(content, created_date, ext, file_path, id, lang_id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetDistricts/487 status=200
  - rows `$` count=14 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetProducts/107919?keyword= status=200
  - rows `$` count=200 shape=dict(category_id, category_name, id, name, product_code, rn, total_count, type_id)
- `POST` https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals status=200
- `POST` https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals status=200
  - rows `$` count=11 shape=dict(amount, beneficiary, category_name, condition, customer_inn, customer_name, customer_region_name, deal_cost, deal_date, deal_id, deal_status_name, display_on_national, display_on_shop, founder, is_budget, js_properties, kazna_created_date, kazna_payment_status, kazna_status, kazna_status_id)
- `POST` https://xarid-api-shop.uzex.uz/Common/GetCompletedDeals status=200
  - rows `$` count=12 shape=dict(amount, beneficiary, category_name, condition, customer_inn, customer_name, customer_region_name, deal_cost, deal_date, deal_id, deal_status_name, display_on_national, display_on_shop, founder, is_budget, js_properties, kazna_created_date, kazna_payment_status, kazna_status, kazna_status_id)
