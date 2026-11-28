# Deep Column Audit

URL: `https://stat-new.cooperation.uz/all-deals?tab=eshop`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customerName` score=30.0 reason=path~customer, path~customername, path~customer_name sample=RESPUBLIKA SHOSHILINCH TIBBIY YORDAM ILMIY MARKAZI endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `customerTin` score=10.0 reason=path~customer sample=200794313 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `offerType` score=10.0 reason=path~offer_type sample=3 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Lot raqami -> `lot_display_no`
- `lotNumber` score=30.0 reason=path~lot, path~lotnumber, path~lot_number sample=ML1010859 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `productName` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=Tibbiy uskunalarni attestatsiyadan o‘tkazish xizmati endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `customerName` score=10.0 reason=path~name sample=RESPUBLIKA SHOSHILINCH TIBBIY YORDAM ILMIY MARKAZI endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `producerName` score=10.0 reason=path~name sample="X-RAY METROLOGY SERVIS" MCHJ endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Tovar/xizmatning texnik parametri -> `condition`
- Topilmadi

### Boshlang'ich summa -> `start_cost`
- Topilmadi

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `beginDate` score=12.0 reason=path~begin, date sample=2026-06-12T17:06:02.827289 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Shartnoma sanasi -> `deal_date`
- `dealTime` score=22.0 reason=path~dealtime, path~deal_time, date sample=2026-06-17T17:35:22.711685 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `endDate` score=12.0 reason=path~enddate, date sample=2026-06-16T17:06:02.827 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Shartnoma raqami -> `contract_number`
- `contractNumber` score=40.0 reason=path~contractnumber, path~contract_number, path~number, path~contract sample=MB1000582 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `contractAmount` score=10.0 reason=path~contract sample=16770000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `lotNumber` score=10.0 reason=path~number sample=ML1010859 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Yetqazib beruvchi -> `provider_name`
- `producerName` score=20.0 reason=path~producer, path~producername sample="X-RAY METROLOGY SERVIS" MCHJ endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `producerTin` score=10.0 reason=path~producer sample=308556773 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- `producerTin` score=30.0 reason=path~producer_tin, path~producertin, path~producer.tin sample=308556773 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Miqdori -> `amount`
- `amount` score=12.0 reason=path~amount, numeric sample=13 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `contractAmount` score=12.0 reason=path~amount, numeric sample=16770000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### O'lchov birligi -> `measure`
- `measure` score=10.0 reason=path~measure sample=dona endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- `contractAmount` score=22.0 reason=path~contractamount, path~contract_amount, numeric sample=16770000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10
- `price` score=12.0 reason=path~price, numeric sample=1290000.0 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### Shartnomaning holati -> `deal_status_name`
- `statusId` score=10.0 reason=path~status sample=1 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?skip=0&take=10 status=200
  - rows `$.content` count=10 shape=dict(amount, beginDate, contractAmount, contractNumber, customerName, customerTin, dealTime, endDate, enktCode, id, lotNumber, manufacturerCountry, measure, offerType, price, producerName, producerTin, productName, statusId, terminationReason)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/References/GetRegions?skip=0&take=15 status=200
  - rows `$.content` count=14 shape=dict(countryId, countryModel, id, name, positionNumber)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/eshop-contracts?FilteringExpressions=ContractNumber%24%24345&FilteringExpressions=lotNumber%24%242345&FilteringExpressions=CustomerTin%24%243245&FilteringExpressions=ProducerTin%24%24345&FilteringExpressions=contractAmount%3E%3D234&FilteringExpressions=contractAmount%3C%3D234&FilteringExpressions=beginDate%3E%3D2026-06-11T00%3A00%3A00&FilteringExpressions=endDate%3C%3D2026-06-19T23%3A59%3A00&FilteringExpressions=customerRegionId%3D%3D35&FilteringExpressions=producerRegionId%3D%3D35&FilteringExpressions=productName%24%24non&skip=0&take=10 status=200
  - rows `$` count=1 shape=dict(code, content, error, id, modelStateError, total)
