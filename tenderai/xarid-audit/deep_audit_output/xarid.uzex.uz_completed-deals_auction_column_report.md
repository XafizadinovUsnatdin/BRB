# Deep Column Audit

URL: `https://xarid.uzex.uz/completed-deals/auction`

## Column Candidates

### Buyurtmachi -> `customer_name`
- Topilmadi

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- Topilmadi

### Lot raqami -> `lot_display_no`
- Topilmadi

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- Topilmadi

### Tovar/xizmatning texnik parametri -> `condition`
- Topilmadi

### Boshlang'ich summa -> `start_cost`
- Topilmadi

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- Topilmadi

### Shartnoma sanasi -> `deal_date`
- Topilmadi

### Shartnoma raqami -> `contract_number`
- Topilmadi

### Yetqazib beruvchi -> `provider_name`
- Topilmadi

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- Topilmadi

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- Topilmadi

### Shartnomaning holati -> `deal_status_name`
- `status` score=10.0 reason=path~status sample=500 endpoint=POST https://xarid-api-auction.uzex.uz/Common/GetCompletedDeals

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid-api-trade.uzex.uz/Common/GetNews status=200
  - rows `$` count=50 shape=dict(content, created_date, ext, file_path, id, lang_id, name)
- `POST` https://xarid-api-auction.uzex.uz/Common/GetCompletedDeals status=500
  - rows `$` count=1 shape=dict(message, status)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetRegions status=200
  - rows `$` count=14 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetCategories status=200
  - rows `$` count=88 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetDistricts/242 status=200
  - rows `$` count=14 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetProducts/108163?keyword= status=200
  - rows `$` count=20 shape=dict(category_id, category_name, id, name, product_code, rn, total_count, type_id)
- `POST` https://xarid-api-auction.uzex.uz/Common/GetCompletedDeals status=500
  - rows `$` count=1 shape=dict(message, status)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetRegions status=200
  - rows `$` count=14 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Lib/GetCategories status=200
  - rows `$` count=88 shape=dict(id, name)
- `GET` https://xarid-api-trade.uzex.uz/Common/GetNews status=200
  - rows `$` count=50 shape=dict(content, created_date, ext, file_path, id, lang_id, name)
- `POST` https://xarid-api-auction.uzex.uz/Common/GetCompletedDeals status=500
  - rows `$` count=1 shape=dict(message, status)
- `POST` https://xarid-api-auction.uzex.uz/Common/GetCompletedDeals status=500
  - rows `$` count=1 shape=dict(message, status)
