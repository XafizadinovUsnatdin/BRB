# Deep Column Audit

URL: `https://xt-xarid.uz/procedure/local_reduction`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `meta.company_name` score=20.0 reason=path~companyname, path~company_name sample=Чикиндиларни бошкариш ва циркуляр иктисодиётни ривожлантириш агентлиги Навоий вилояти бошкармаси endpoint=POST https://api.xt-xarid.uz/rpc

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `result.rights_list.activate_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.agree_objections_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.bind_procedure_with_obscura` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.cancel_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.check_docs_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Lot raqami -> `lot_display_no`
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/urpc
- `lot_item_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/urpc
- `lot_item_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/urpc
- `lot_item_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/urpc
- `position_ids[0].lot_item_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `meta.company_name` score=10.0 reason=path~name sample=Чикиндиларни бошкариш ва циркуляр иктисодиётни ривожлантириш агентлиги Навоий вилояти бошкармаси endpoint=POST https://api.xt-xarid.uz/rpc
- `fields.product` score=10.0 reason=path~product sample=Стол офисный endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.product_properties` score=10.0 reason=path~product sample=31.01.12.110-00002, 1, 1, 0, 1 endpoint=POST https://api.xt-xarid.uz/urpc
- `prop_name` score=10.0 reason=path~name sample=Код товара endpoint=POST https://api.xt-xarid.uz/urpc
- `val_name` score=10.0 reason=path~name sample=31.01.12.110-00002 endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning texnik parametri -> `condition`
- `fields.product_properties` score=30.0 reason=path~properties, path~product_properties, path~field sample=31.01.12.110-00002, 1, 1, 0, 1 endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.spec` score=20.0 reason=path~spec, path~field sample=Стол однотумбовый буйи 130 см Эни 70 см баландлиги 75 см 2 дона Тумбани уртасида 1 та полка булиши керак ЦВЕТ ВЕНГЕ МАТОВЫЙ endpoint=POST https://api.xt-xarid.uz/urpc
- `desc` score=10.0 reason=path~desc sample=Ушбу тизимда рўйхатдан ўтган давлат харидлари буюртмачилари, етказиб берувчилари ва бошқа иштирокчиларининг тўлиқ рўйхати endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Тизимнинг ишлаши ҳақида маълумот endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Ваколатли давлат органи билан имзоланган шартномага мувофиқ савдоларни ўтказиш учун операторнинг воситачилик йиғим миқдори endpoint=POST https://api.xt-xarid.uz/rpc

### Boshlang'ich summa -> `start_cost`
- `start_price` score=32.0 reason=path~start, path~startprice, path~start_price, numeric sample=1600000.0 endpoint=POST https://api.xt-xarid.uz/rpc
- `result.017d1eda-fb94-fe04-913e-7c656c2a2f98.date_start` score=10.0 reason=path~start sample=2025-03-06T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.04747f53-3e21-2bd3-7457-97f22c407f8f.date_start` score=10.0 reason=path~start sample=2025-11-15T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.127dfdce-f9c0-6959-81b6-b4bc447329a3.date_start` score=10.0 reason=path~start sample=2026-01-25T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.12ad7a2f-8347-51b9-f114-1a0a963245d6.date_start` score=10.0 reason=path~start sample=2026-04-13T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `publicated_at` score=12.0 reason=path~publicated, date sample=2026-06-16T05:00:30.120Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.rights_list.begin_agreement` score=10.0 reason=path~begin sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnoma sanasi -> `deal_date`
- Topilmadi

### Shartnoma raqami -> `contract_number`
- `error.error_number` score=10.0 reason=path~number sample=2465f4be-6280-4587-b4fb-f7ef7563088b endpoint=POST https://api.xt-xarid.uz/rpc
- `error.error_number` score=10.0 reason=path~number sample=5de6efb5-82cd-4f16-be11-4f6f3fba6105 endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.activate_exchange_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.activate_instant_transaction_by_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.bind_contract_to_proc` score=10.0 reason=path~contract sample=granted endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi -> `provider_name`
- `result.rights_list.propose_price_to_seller` score=10.0 reason=path~seller sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `fields.amount` score=10.0 reason=path~amount sample=2 шт endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price_and_amount_ad` score=10.0 reason=path~amount sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `currency` score=15.0 reason=path~currency, currency_value sample=UZS endpoint=POST https://api.xt-xarid.uz/rpc
- `result.23f91006-dabf-8c82-04c5-4a914528029c.en_US` score=5.0 reason=currency_value sample=<b>Attention, users!</b> Starting April 1st, updated commission fee terms apply to lots listed in the <b>BUSINESS PROCUREMENT</b> section on the <b>Hayot Birja<... endpoint=POST https://api.xt-xarid.uz/rpc
- `sum` score=5.0 reason=currency_value sample=1 600 000.00 UZS endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnoma summasi -> `deal_cost`
- `last_price` score=12.0 reason=path~price, numeric sample=1600000.0 endpoint=POST https://api.xt-xarid.uz/rpc
- `start_price` score=12.0 reason=path~price, numeric sample=1600000.0 endpoint=POST https://api.xt-xarid.uz/rpc
- `fields.last_price` score=12.0 reason=path~price, numeric sample=800000.0 endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.price` score=12.0 reason=path~price, numeric sample=800000.0 endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnomaning holati -> `deal_status_name`
- `result.017d1eda-fb94-fe04-913e-7c656c2a2f98.status_type` score=10.0 reason=path~status sample=info endpoint=POST https://api.xt-xarid.uz/rpc
- `result.04747f53-3e21-2bd3-7457-97f22c407f8f.status_type` score=10.0 reason=path~status sample=info endpoint=POST https://api.xt-xarid.uz/rpc
- `result.127dfdce-f9c0-6959-81b6-b4bc447329a3.status_type` score=10.0 reason=path~status sample=info endpoint=POST https://api.xt-xarid.uz/rpc
- `result.12ad7a2f-8347-51b9-f114-1a0a963245d6.status_type` score=10.0 reason=path~status sample=success endpoint=POST https://api.xt-xarid.uz/rpc
- `result.13830edb-e401-fb6a-8e15-823116045ba2.status_type` score=10.0 reason=path~status sample=info endpoint=POST https://api.xt-xarid.uz/rpc

### To'lov qilingan sana -> `payment_date`
- Topilmadi

### Jarima summasi -> `penalty_amount`
- Topilmadi

## JSON Endpoints

- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:35:23 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(close_at, contract_pay_percent, currency, good_count, green, id, last_price, meta, part_count, publicated_at, remain_time, start_price, status)
  - rows `$.result[0].meta.good_maps` count=1 shape=dict(desc, id, name)
  - rows `$.result[0].meta.area_path` count=4 shape=dict(name, path)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.fields.sources_of_finance.value` count=1 shape=dict(name, sum)
  - rows `$.result.fields.sources_of_finance.dataSource.store` count=1 shape=dict(actions, name, sum)
  - rows `$.result.fields.sources_of_finance.attr.columns` count=2 shape=dict(field, label)
  - rows `$.result.fields.gr_pay.value` count=1 shape=dict(_marker, advance_payment, base, details, group, id, month, position_ids, sum, year)
  - rows `$.result.fields.gr_pay.value[0].position_ids` count=1 shape=dict(lot_item_id)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.lots` count=1 shape=dict(id, opts)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=4 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=1 shape=dict(fields, id, item_id, lot_id, lot_item_id)
  - rows `$.result[0].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
  - rows `$.result[0].fields.month_delivery.dataSource` count=12 shape=dict(id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(code, code2, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(code, has_children, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=400
  - rows `$` count=1 shape=dict(error, jsonrpc)
- `POST` https://api.xt-xarid.uz/urpc status=400
  - rows `$` count=1 shape=dict(error, jsonrpc)
