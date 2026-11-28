# Deep Column Audit

URL: `https://new.cooperation.uz/local-shop`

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
- `propertyName` score=10.0 reason=path~name sample=O'lchov birligi endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762
- `propertyValueName` score=10.0 reason=path~name sample=dona endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762
- `regionName` score=10.0 reason=path~name sample=FARG‘ONA VILOYATI endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762

### Tovar/xizmatning texnik parametri -> `condition`
- `propertyName` score=13.0 reason=path~property, parameter_value sample=O'lchov birligi endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762
- `enktPropertyId` score=10.0 reason=path~property sample=17319 endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762
- `enktPropertyValueId` score=10.0 reason=path~property sample=17390 endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762
- `propertyValueName` score=10.0 reason=path~property sample=dona endpoint=GET https://cabinet.cooperation.uz/api/local-offer/public/offers/2762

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

- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetByNotifications status=200
  - rows `$.result` count=1 shape=dict(createDate, id, lazyLoader, name, status)
- `GET` https://cabinet.cooperation.uz/api/common/Static/region status=200
  - rows `$.data` count=14 shape=dict(description, id, name)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?pageSize=15&pageIndex=1 status=200
  - rows `$.data` count=15 shape=dict(endDate, enktCode, enktProductId, id, maxQuantity, measure, minQuantity, name, offerNumber, photos, price, startDate, status, timeLeft, type)
  - rows `$.data[0].photos` count=1 shape=dict(id, path)
  - rows `$.data[1].photos` count=1 shape=dict(id, path)
  - rows `$.data[2].photos` count=1 shape=dict(id, path)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&pageSize=15&pageIndex=1 status=200
  - rows `$.data` count=15 shape=dict(endDate, enktCode, enktProductId, id, maxQuantity, measure, minQuantity, name, offerNumber, photos, price, startDate, status, timeLeft, type)
  - rows `$.data[0].photos` count=5 shape=dict(id, path)
  - rows `$.data[1].photos` count=1 shape=dict(id, path)
  - rows `$.data[2].photos` count=1 shape=dict(id, path)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&pageSize=15&pageIndex=1 status=200
  - rows `$.data` count=15 shape=dict(endDate, enktCode, enktProductId, id, maxQuantity, measure, minQuantity, name, offerNumber, photos, price, startDate, status, timeLeft, type)
  - rows `$.data[0].photos` count=5 shape=dict(id, path)
  - rows `$.data[1].photos` count=1 shape=dict(id, path)
  - rows `$.data[2].photos` count=1 shape=dict(id, path)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&pageSize=15&pageIndex=1 status=200
  - rows `$.data` count=15 shape=dict(endDate, enktCode, enktProductId, id, maxQuantity, measure, minQuantity, name, offerNumber, photos, price, startDate, status, timeLeft, type)
  - rows `$.data[0].photos` count=5 shape=dict(id, path)
  - rows `$.data[1].photos` count=1 shape=dict(id, path)
  - rows `$.data[2].photos` count=1 shape=dict(id, path)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&pageSize=15&pageIndex=1 status=200
  - rows `$.data` count=1 shape=dict(endDate, enktCode, enktProductId, id, maxQuantity, measure, minQuantity, name, offerNumber, photos, price, startDate, status, timeLeft, type)
  - rows `$.data[0].photos` count=1 shape=dict(id, path)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=24&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=24&MinQuantityTo=4&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=24&MinQuantityTo=434&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=24&MinQuantityTo=434&MaxQuantityFrom=34&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=2435&MinQuantityTo=434&MaxQuantityFrom=34&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=2435&MinQuantityTo=434&MaxQuantityFrom=34&MaxQuantityTo=353&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=2435&MinQuantityTo=434&MaxQuantityFrom=34&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=2435&MinQuantityTo=434&MaxQuantityFrom=3&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityFrom=243&MinQuantityTo=434&MaxQuantityFrom=3&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityTo=434&MaxQuantityFrom=3&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MinQuantityTo=43&MaxQuantityFrom=3&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&PriceFilterTo=23&MaxQuantityFrom=3&pageSize=15&pageIndex=1 status=200
  - rows `$` count=1 shape=dict(code, data, message, pagination)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers?OfferType=1&PriceFilterFrom=1&MaxQuantityFrom=3&pageSize=15&pageIndex=1 status=200
  - rows `$.data` count=15 shape=dict(endDate, enktCode, enktProductId, id, maxQuantity, measure, minQuantity, name, offerNumber, photos, price, startDate, status, timeLeft, type)
  - rows `$.data[0].photos` count=5 shape=dict(id, path)
  - rows `$.data[1].photos` count=1 shape=dict(id, path)
  - rows `$.data[2].photos` count=1 shape=dict(id, path)
- `GET` https://cabinet.cooperation.uz/api/local-offer/public/offers/2762 status=200
  - rows `$.data.supplyRegions` count=1 shape=dict(regionId, regionName)
  - rows `$.data.offerPropertyValues` count=3 shape=dict(enktPropertyId, enktPropertyValueId, id, propertyName, propertyValueName)
  - rows `$.data.photos` count=5 shape=dict(id, path)
  - rows `$.data.documents` count=1 shape=dict(files, id)
  - rows `$.data.documents[0].files` count=1 shape=dict(id, path)
