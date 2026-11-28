# Deep Column Audit

URL: `https://stat-new.cooperation.uz/all-deals?tab=e-catalog`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `customerName` score=30.0 reason=path~customer, path~customername, path~customer_name sample=TOSHKENT SHAHAR VETERINARIYA VA CHORVACHILIKNI RIVOJLANTIR endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `customerDistrict` score=10.0 reason=path~customer sample=YAKKASAROY TUMANI endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `customerDistrictId` score=10.0 reason=path~customer sample=2604 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `customerRegion` score=10.0 reason=path~customer sample=TOSHKЕNT SHAHAR endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `customerRegionId` score=10.0 reason=path~customer sample=26 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `typeOffer` score=10.0 reason=path~typeoffer sample=3 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Lot raqami -> `lot_display_no`
- `lotNumber` score=30.0 reason=path~lot, path~lotnumber, path~lot_number sample=SL1551600 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `productName` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=Devorga o'rnatilgan maishiy konditsioner endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `customerName` score=10.0 reason=path~name sample=TOSHKENT SHAHAR VETERINARIYA VA CHORVACHILIKNI RIVOJLANTIR endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `producerName` score=10.0 reason=path~name sample=OLTINBEK MCHJ endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `statusName` score=10.0 reason=path~name sample=To`lov kutilmoqda endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Tovar/xizmatning texnik parametri -> `condition`
- Topilmadi

### Boshlang'ich summa -> `start_cost`
- `startPrice` score=32.0 reason=path~start, path~startprice, path~start_price, numeric sample=3820000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `beginDate` score=12.0 reason=path~begin, date sample=2026-06-15T17:57:37.008545 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `createdAt` score=12.0 reason=path~created_at, date sample=2026-06-17T12:58:23.340973 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Shartnoma sanasi -> `deal_date`
- `contractDate` score=22.0 reason=path~contractdate, path~contract_date, date sample=2026-06-17T17:58:22.811526 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `createdAt` score=12.0 reason=path~created_at, date sample=2026-06-17T12:58:23.340973 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `endDate` score=12.0 reason=path~enddate, date sample=2026-06-17T17:57:37.008545 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Shartnoma raqami -> `contract_number`
- `contractNumber` score=40.0 reason=path~contractnumber, path~contract_number, path~number, path~contract sample=B1292659 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `contractAmount` score=10.0 reason=path~contract sample=3820000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `contractDate` score=10.0 reason=path~contract sample=2026-06-17T17:58:22.811526 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `lotNumber` score=10.0 reason=path~number sample=SL1551600 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Yetqazib beruvchi -> `provider_name`
- `producerName` score=20.0 reason=path~producer, path~producername sample=OLTINBEK MCHJ endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `producerDistrict` score=10.0 reason=path~producer sample=ANDIJON SHAHAR endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `producerDistrictId` score=10.0 reason=path~producer sample=301 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `producerRegion` score=10.0 reason=path~producer sample=ANDIJON VILOYATI endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `producerRegionId` score=10.0 reason=path~producer sample=3 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- `producerTin` score=30.0 reason=path~producer_tin, path~producertin, path~producer.tin sample=200227684 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Miqdori -> `amount`
- `amount` score=12.0 reason=path~amount, numeric sample=1 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `contractAmount` score=12.0 reason=path~amount, numeric sample=3820000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### O'lchov birligi -> `measure`
- `measure` score=10.0 reason=path~measure sample=штук endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- `contractAmount` score=22.0 reason=path~contractamount, path~contract_amount, numeric sample=3820000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `startPrice` score=12.0 reason=path~price, numeric sample=3820000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `unitPrice` score=12.0 reason=path~price, numeric sample=3820000 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### Shartnomaning holati -> `deal_status_name`
- `statusName` score=30.0 reason=path~status, path~status_name, path~statusname sample=To`lov kutilmoqda endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10
- `statusId` score=10.0 reason=path~status sample=102 endpoint=GET https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?skip=0&take=10 status=200
  - rows `$.content` count=10 shape=dict(amount, beginDate, cancelType, contractAmount, contractDate, contractNumber, createdAt, customerDistrict, customerDistrictId, customerName, customerRegion, customerRegionId, customerTin, docId, endDate, enktCode, factExecuteAmount, factExecutePercent, fromNew, hsCode)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/References/GetRegions?skip=0&take=15 status=200
  - rows `$.content` count=14 shape=dict(countryId, countryModel, id, name, positionNumber)
- `GET` https://stat-new.cooperation.uz/gateway/api-stat/contracts/getAll?FilteringExpressions=ContractNumber%24%2434&FilteringExpressions=lotNumber%24%24353&FilteringExpressions=CustomerTin%24%24345&FilteringExpressions=ProducerTin%24%24345&FilteringExpressions=contractAmount%3E%3D234&FilteringExpressions=contractAmount%3C%3D243&FilteringExpressions=contractDate%3E%3D2026-06-08T00%3A00%3A00&FilteringExpressions=contractDate%3C%3D2026-06-25T23%3A59%3A00&FilteringExpressions=customerRegionId%3D%3D35&FilteringExpressions=producerRegionId%3D%3D35&FilteringExpressions=productName%24%24non+&skip=0&take=10 status=200
  - rows `$` count=1 shape=dict(code, content, error, id, modelStateError, total)
