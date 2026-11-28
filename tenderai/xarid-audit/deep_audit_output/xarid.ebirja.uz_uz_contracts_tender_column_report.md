# Deep Column Audit

URL: `https://xarid.ebirja.uz/uz/contracts/tender`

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
- Topilmadi

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://xarid.ebirja.uz/api/auth/session status=200
  - rows `$` count=1 shape=dict()
- `GET` https://xarid.ebirja.uz/api/auth/session status=200
  - rows `$` count=1 shape=dict()
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=1&currentPage=0&perPage=20 status=200
  - rows `$` count=1 shape=dict(errors, result)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=1&currentPage=0&perPage=20&search=derbfgkjefb status=200
  - rows `$` count=1 shape=dict(errors, result)
- `GET` https://xarid-api.ebirja.uz/common/contract/external-tender?type=1&currentPage=0&perPage=20 status=200
  - rows `$` count=1 shape=dict(errors, result)
