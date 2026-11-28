# Deep Column Audit

URL: `https://stat-new.cooperation.uz/all-deals?tab=auction`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customerName` score=30.0 reason=path~customer, path~customername, path~customer_name sample="QO`QON TARMOQ SANITARIYA-EPIDEMIOLOGIYA STANSIYASI" FILIALI endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `customerDistrictId` score=10.0 reason=path~customer sample=3003 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `customerRegionId` score=10.0 reason=path~customer sample=30 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `customerTin` score=10.0 reason=path~customer sample=203855194 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- Topilmadi

### Lot raqami -> `lot_display_no`
- `lotNumber` score=30.0 reason=path~lot, path~lotnumber, path~lot_number sample=AL1000584 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `customerName` score=10.0 reason=path~name sample="QO`QON TARMOQ SANITARIYA-EPIDEMIOLOGIYA STANSIYASI" FILIALI endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `producerName` score=10.0 reason=path~name sample=YAKKA TARTIBDAGI TADBIRKOR endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `products[0]` score=10.0 reason=path~product sample=Laboratoriya stoli endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Tovar/xizmatning texnik parametri -> `condition`
- Topilmadi

### Boshlang'ich summa -> `start_cost`
- `startPrice` score=32.0 reason=path~start, path~startprice, path~start_price, numeric sample=40803714 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `beginDate` score=12.0 reason=path~begin, date sample=2026-06-08T17:37:16.283066 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Shartnoma sanasi -> `deal_date`
- `dealTime` score=22.0 reason=path~dealtime, path~deal_time, date sample=2026-06-15T18:17:31.017131 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `endDate` score=12.0 reason=path~enddate, date sample=2026-06-15T17:37:16.283 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Shartnoma raqami -> `contract_number`
- `contractNumber` score=40.0 reason=path~contractnumber, path~contract_number, path~number, path~contract sample=AK1000150 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `contractAmount` score=10.0 reason=path~contract sample=31826896.92 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `lotNumber` score=10.0 reason=path~number sample=AL1000584 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Yetqazib beruvchi -> `provider_name`
- `producerName` score=20.0 reason=path~producer, path~producername sample=YAKKA TARTIBDAGI TADBIRKOR endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `producerDistrictId` score=10.0 reason=path~producer sample=3017 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `producerRegionId` score=10.0 reason=path~producer sample=30 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `producerTin` score=10.0 reason=path~producer sample=311302875 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- `producerTin` score=30.0 reason=path~producer_tin, path~producertin, path~producer.tin sample=311302875 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Miqdori -> `amount`
- `amount` score=12.0 reason=path~amount, numeric sample=19 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `contractAmount` score=12.0 reason=path~amount, numeric sample=31826896.92 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- `contractAmount` score=22.0 reason=path~contractamount, path~contract_amount, numeric sample=31826896.92 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `price` score=12.0 reason=path~price, numeric sample=1675099.8378947368 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10
- `startPrice` score=12.0 reason=path~price, numeric sample=40803714 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### Shartnomaning holati -> `deal_status_name`
- `statusId` score=10.0 reason=path~status sample=1 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10 status=200
  - rows `$.content` count=10 shape=dict(amount, beginDate, contractAmount, contractNumber, customerDistrictId, customerName, customerRegionId, customerTin, dealTime, endDate, id, lotNumber, offerCount, price, producerDistrictId, producerName, producerRegionId, producerTin, products, startPrice)
  - rows `$.content[0].products` count=8 shape=dict(description, enktCode, id, measure, name, quantity, startPrice)
  - rows `$.content[1].products` count=1 shape=dict(description, enktCode, id, measure, name, quantity, startPrice)
  - rows `$.content[2].products` count=1 shape=dict(description, enktCode, id, measure, name, quantity, startPrice)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/References/GetRegions?skip=0&take=15 status=200
  - rows `$.content` count=14 shape=dict(countryId, countryModel, id, name, positionNumber)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?FilteringExpressions=ContractNumber%24%242345&FilteringExpressions=lotNumber%24%2423542&FilteringExpressions=CustomerTin%24%24234&FilteringExpressions=ProducerTin%24%24234&FilteringExpressions=contractAmount%3E%3D234&FilteringExpressions=contractAmount%3C%3D24323&FilteringExpressions=beginDate%3E%3D2026-06-17T00%3A00%3A00&FilteringExpressions=endDate%3C%3D2026-06-19T23%3A59%3A00&FilteringExpressions=customerRegionId%3D%3D33&FilteringExpressions=producerRegionId%3D%3D35&FilteringExpressions=productName%24%24non&skip=0&take=10 status=500
  - rows `$` count=1 shape=dict(code, content, error, id, modelStateError, total)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/auction-contracts?skip=0&take=10 status=200
  - rows `$.content` count=10 shape=dict(amount, beginDate, contractAmount, contractNumber, customerDistrictId, customerName, customerRegionId, customerTin, dealTime, endDate, id, lotNumber, offerCount, price, producerDistrictId, producerName, producerRegionId, producerTin, products, startPrice)
  - rows `$.content[0].products` count=8 shape=dict(description, enktCode, id, measure, name, quantity, startPrice)
  - rows `$.content[1].products` count=1 shape=dict(description, enktCode, id, measure, name, quantity, startPrice)
  - rows `$.content[2].products` count=1 shape=dict(description, enktCode, id, measure, name, quantity, startPrice)
