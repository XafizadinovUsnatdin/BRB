# Deep Column Audit

URL: `https://new.cooperation.uz/auction`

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
- `propertyName` score=10.0 reason=path~name sample=O'lchov birligi endpoint=GET https://cabinet.cooperation.uz/api/auction/public/lots/579
- `valueName` score=10.0 reason=path~name sample=dona endpoint=GET https://cabinet.cooperation.uz/api/auction/public/lots/579

### Tovar/xizmatning texnik parametri -> `condition`
- `propertyName` score=13.0 reason=path~property, parameter_value sample=O'lchov birligi endpoint=GET https://cabinet.cooperation.uz/api/auction/public/lots/579
- `propertyId` score=10.0 reason=path~property sample=3903 endpoint=GET https://cabinet.cooperation.uz/api/auction/public/lots/579
- `propertyNumber` score=10.0 reason=path~property sample=-1 endpoint=GET https://cabinet.cooperation.uz/api/auction/public/lots/579

### Boshlang'ich summa -> `start_cost`
- Topilmadi

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- Topilmadi

### Shartnoma sanasi -> `deal_date`
- Topilmadi

### Shartnoma raqami -> `contract_number`
- `propertyNumber` score=10.0 reason=path~number sample=-1 endpoint=GET https://cabinet.cooperation.uz/api/auction/public/lots/579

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

- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetByNotifications status=200
  - rows `$.result` count=1 shape=dict(createDate, id, lazyLoader, name, status)
- `GET` https://cabinet.cooperation.uz/api/common/Static/region status=200
  - rows `$.data` count=14 shape=dict(description, id, name)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1 status=200
  - rows `$.data` count=10 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&filter=na status=200
  - rows `$.data` count=1 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1 status=200
  - rows `$.data` count=10 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1 status=200
  - rows `$.data` count=10 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&PriceFilterFrom=12 status=200
  - rows `$.data` count=10 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&PriceFilterFrom=12&PriceFilterTo=234 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&PriceFilterFrom=12&PriceFilterTo=234&MinQuantityFrom=24 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&PriceFilterFrom=12&PriceFilterTo=234&MinQuantityFrom=24&MaxQuantityFrom=234 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&PriceFilterFrom=12&PriceFilterTo=234&MinQuantityFrom=24&MinQuantityTo=234&MaxQuantityFrom=234 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1&PriceFilterFrom=12&PriceFilterTo=234&MinQuantityFrom=24&MinQuantityTo=234&MaxQuantityFrom=234&MaxQuantityTo=24 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1 status=200
  - rows `$.data` count=10 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots/579 status=200
  - rows `$.data.lotProducts` count=1 shape=dict(code, currentPrice, description, enktCode, id, measure, name, nextPrice, properties, quantity, startPrice)
  - rows `$.data.lotProducts[0].properties` count=7 shape=dict(propertyId, propertyName, propertyNumber, valueId, valueName)
  - rows `$.data.specialConditions` count=4 shape=dict(comment, id, name)
- `GET` https://cabinet.cooperation.uz/api/common/Static/region status=200
  - rows `$.data` count=14 shape=dict(description, id, name)
- `GET` https://cabinet.cooperation.uz/api/auction/public/lots?pageSize=10&pageIndex=1 status=200
  - rows `$.data` count=10 shape=dict(address, beginDate, companyName, endDate, id, lotNumber, name, price, productQuantity, providerCount, region, startPrice, statusId, timeLeft)
