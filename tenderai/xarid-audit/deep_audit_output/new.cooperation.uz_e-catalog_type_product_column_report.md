# Deep Column Audit

URL: `https://new.cooperation.uz/e-catalog?type=product`

## Column Candidates

### Buyurtmachi -> `customer_name`
- Topilmadi

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `typeOffer` score=10.0 reason=path~typeoffer sample=3 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Lot raqami -> `lot_display_no`
- Topilmadi

### Tovar/xizmatning kategoriyasi -> `category_name`
- `category` score=10.0 reason=path~category sample=Mashina, uskuna va mexanizmlar; elektrotexnik uskuna; ularning qismlari endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10
- `companyTnvedName` score=10.0 reason=path~companytnvedname sample=8516291000 Бўшлиқни ва тупроқни иситиш электроускуналари:– – бошқалар:– – – суюқлик билан тўлдирилган радиаторлар endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Tovar/xizmatning nomi -> `product_name`
- `productName` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=Yog‘li elektr isitgich endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10
- `productNameCyrl` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=YoG'LI ELEKTR ISITGICh endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10
- `productNameUz` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=YOG‘LI ELEKTR ISITGICH endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10
- `companyTnvedName` score=10.0 reason=path~name sample=8516291000 Бўшлиқни ва тупроқни иситиш электроускуналари:– – бошқалар:– – – суюқлик билан тўлдирилган радиаторлар endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10
- `measureName` score=10.0 reason=path~name sample=штук endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Tovar/xizmatning texnik parametri -> `condition`
- Topilmadi

### Boshlang'ich summa -> `start_cost`
- Topilmadi

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `statusDate` score=12.0 reason=path~statusdate, date sample=2026-06-17T17:45:45.553977 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Shartnoma sanasi -> `deal_date`
- `publicEndDate` score=12.0 reason=path~enddate, date sample=2026-07-08T17:45:45.553979 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Shartnoma raqami -> `contract_number`
- `offerNumber` score=10.0 reason=path~number sample=O1874471 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Yetqazib beruvchi -> `provider_name`
- Topilmadi

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `productQuantity` score=22.0 reason=path~quantity, path~productquantity, numeric sample=500 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### O'lchov birligi -> `measure`
- `measureName` score=20.0 reason=path~measure, path~measurename sample=штук endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- Topilmadi

### Shartnoma summasi -> `deal_cost`
- `unitPrice` score=12.0 reason=path~price, numeric sample=688000 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### Shartnomaning holati -> `deal_status_name`
- `statusDate` score=10.0 reason=path~status sample=2026-06-17T17:45:45.553977 endpoint=GET https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `GET` https://new.cooperation.uz/ocelot/api-client/Client/ShopOffertDealsCount status=200
  - rows `$` count=1 shape=dict(error, id, result, statusCode)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetByNotifications status=200
  - rows `$.result` count=1 shape=dict(createDate, id, lazyLoader, name, status)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllTnVedCategory?take=100&skip=0 status=200
  - rows `$.result.data` count=24 shape=dict(count, id, name, photo)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllTnVedCategory?take=100&skip=0 status=200
  - rows `$.result.data` count=24 shape=dict(count, id, name, photo)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=noq status=200
  - rows `$` count=1 shape=dict(error, id, result, statusCode)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllTnVedCategory?take=100&skip=0 status=200
  - rows `$.result.data` count=24 shape=dict(count, id, name, photo)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10 status=200
  - rows `$.result.data` count=12 shape=dict(category, code, company, companyEnktName, companyRegionId, companyTnvedName, firstCompanyEnktCode, firstTnvedCategoryId, hasDisability, id, isCertificate, isInnovative, isSertificate, maxPart, measureName, minPart, offerNumber, photos, productName, productNameCyrl)
- `GET` https://cabinet.cooperation.uz/api/common/Static/region status=200
  - rows `$.data` count=14 shape=dict(description, id, name)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10 status=200
  - rows `$.result.data` count=12 shape=dict(category, code, company, companyEnktName, companyRegionId, companyTnvedName, firstCompanyEnktCode, firstTnvedCategoryId, hasDisability, id, isCertificate, isInnovative, isSertificate, maxPart, measureName, minPart, offerNumber, photos, productName, productNameCyrl)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetAllOffer?OfferType=1&skip=0&take=12&productName=&firstTnvedCategoryId=10 status=200
  - rows `$.result.data` count=12 shape=dict(category, code, company, companyEnktName, companyRegionId, companyTnvedName, firstCompanyEnktCode, firstTnvedCategoryId, hasDisability, id, isCertificate, isInnovative, isSertificate, maxPart, measureName, minPart, offerNumber, photos, productName, productNameCyrl)
- `GET` https://new.cooperation.uz/ocelot/api-admin/Reference/GetAllDistrict?skip=0&take=500 status=200
  - rows `$.result.data` count=210 shape=dict(districtCode, id, name, positionNumber, regionId, regionModel, soato)
- `GET` https://new.cooperation.uz/ocelot/api-client/Client/GetByOffer?offerNumber=O1874471 status=200
  - rows `$.result.offerDeliveryList` count=14 shape=dict(districtId, districtName, id, regionId, regionName)
- `GET` https://new.cooperation.uz/ocelot/api-shop/LotRequest/CheckRequest?offerId=850523 status=200
  - rows `$` count=1 shape=dict(error, id, result, statusCode)
