# Deep Column Audit

URL: `https://xt-xarid.uz/procedure/reduction`

## Column Candidates

### Buyurtmachi -> `customer_name`
- `meta.company_name` score=20.0 reason=path~companyname, path~company_name sample="NAVOIYURAN" Davlat korxonasi endpoint=POST https://api.xt-xarid.uz/rpc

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
- `result.rights_list.get_lots` score=10.0 reason=path~lot sample=granted endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.stop_lot` score=10.0 reason=path~lot sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning kategoriyasi -> `category_name`
- `category` score=10.0 reason=path~category sample=Трафареты для копировальных аппаратов и формы офсетные (пластины) из бумаги endpoint=POST https://api.xt-xarid.uz/urpc
- `category` score=10.0 reason=path~category sample=Трафареты для копировальных аппаратов и формы офсетные (пластины) из бумаги endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning nomi -> `product_name`
- `product_name` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=Трафарет для букв и цифр endpoint=POST https://api.xt-xarid.uz/urpc
- `product_name` score=40.0 reason=path~product, path~product_name, path~productname, path~name sample=Трафарет для букв и цифр endpoint=POST https://api.xt-xarid.uz/urpc
- `product_properties[0].prop_name` score=20.0 reason=path~product, path~name sample=Единица измерения endpoint=POST https://api.xt-xarid.uz/urpc
- `product_properties[0].prop_name` score=20.0 reason=path~product, path~name sample=Единица измерения endpoint=POST https://api.xt-xarid.uz/urpc
- `product_properties[0].val_name` score=20.0 reason=path~product, path~name sample=шт endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning texnik parametri -> `condition`
- `fields.product_properties` score=30.0 reason=path~properties, path~product_properties, path~field sample=17.23.11.140_00003, шт endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.spec` score=23.0 reason=path~spec, path~field, parameter_value sample=Material: Sintofleks. O‘lchami: 93x190 sm. Qalinligi: 0,4 mm. Uchta tekis qismdan iborat. Bochkalarni bo‘yash uchun ishlatiladi. Trafaret buyurtmachi tomonidan ... endpoint=POST https://api.xt-xarid.uz/urpc
- `product_properties` score=20.0 reason=path~properties, path~product_properties sample=Единица измерения: шт endpoint=POST https://api.xt-xarid.uz/urpc
- `product_properties` score=20.0 reason=path~properties, path~product_properties sample=Единица измерения: шт endpoint=POST https://api.xt-xarid.uz/urpc
- `product_properties[0].prop_id` score=20.0 reason=path~properties, path~product_properties sample=cc9c819e-6fa3-4345-9f6d-cfc180bc59c2 endpoint=POST https://api.xt-xarid.uz/urpc

### Boshlang'ich summa -> `start_cost`
- `start_price` score=32.0 reason=path~start, path~startprice, path~start_price, numeric sample=10950000.0 endpoint=POST https://api.xt-xarid.uz/rpc
- `result.017d1eda-fb94-fe04-913e-7c656c2a2f98.date_start` score=10.0 reason=path~start sample=2025-03-06T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.04747f53-3e21-2bd3-7457-97f22c407f8f.date_start` score=10.0 reason=path~start sample=2025-11-15T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.127dfdce-f9c0-6959-81b6-b4bc447329a3.date_start` score=10.0 reason=path~start sample=2026-01-25T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.12ad7a2f-8347-51b9-f114-1a0a963245d6.date_start` score=10.0 reason=path~start sample=2026-04-13T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `publicated_at` score=12.0 reason=path~publicated, date sample=2026-06-11T05:17:09.254Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.rights_list.begin_agreement` score=10.0 reason=path~begin sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnoma sanasi -> `deal_date`
- Topilmadi

### Shartnoma raqami -> `contract_number`
- `contract_pay_percent` score=10.0 reason=path~contract sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `error.error_number` score=10.0 reason=path~number sample=2d2818b8-6792-47e9-ad53-d4339354ca9e endpoint=POST https://api.xt-xarid.uz/rpc
- `error.error_number` score=10.0 reason=path~number sample=2c5bf0df-7e0c-472b-972d-77e22526c82a endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.activate_exchange_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.activate_instant_transaction_by_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi -> `provider_name`
- `result.rights_list.propose_price_to_seller` score=10.0 reason=path~seller sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `amount` score=12.0 reason=path~amount, numeric sample=30.0 endpoint=POST https://api.xt-xarid.uz/urpc
- `amount` score=12.0 reason=path~amount, numeric sample=30.0 endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.amount` score=10.0 reason=path~amount sample=30.00 шт endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price_and_amount_ad` score=10.0 reason=path~amount sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### O'lchov birligi -> `measure`
- `unit` score=10.0 reason=path~unit sample=шт endpoint=POST https://api.xt-xarid.uz/urpc
- `unit` score=10.0 reason=path~unit sample=шт endpoint=POST https://api.xt-xarid.uz/urpc

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `currency` score=15.0 reason=path~currency, currency_value sample=UZS endpoint=POST https://api.xt-xarid.uz/rpc
- `result.23f91006-dabf-8c82-04c5-4a914528029c.en_US` score=5.0 reason=currency_value sample=<b>Attention, users!</b> Starting April 1st, updated commission fee terms apply to lots listed in the <b>BUSINESS PROCUREMENT</b> section on the <b>Hayot Birja<... endpoint=POST https://api.xt-xarid.uz/rpc
- `text` score=5.0 reason=currency_value sample=10 512 000 UZS endpoint=POST https://api.xt-xarid.uz/urpc
- `text` score=5.0 reason=currency_value sample=10 731 000 UZS endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnoma summasi -> `deal_cost`
- `last_price` score=12.0 reason=path~price, numeric sample=10512000.0 endpoint=POST https://api.xt-xarid.uz/rpc
- `start_price` score=12.0 reason=path~price, numeric sample=10950000.0 endpoint=POST https://api.xt-xarid.uz/rpc
- `fields.last_price` score=12.0 reason=path~price, numeric sample=350400.0 endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.price` score=12.0 reason=path~price, numeric sample=365000.0 endpoint=POST https://api.xt-xarid.uz/urpc
- `price` score=12.0 reason=path~price, numeric sample=365000.0 endpoint=POST https://api.xt-xarid.uz/urpc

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
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:33:49 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=51 shape=dict(close_at, contract_pay_percent, currency, good_count, green, id, last_price, meta, part_count, publicated_at, remain_time, start_price, status)
  - rows `$.result[0].meta.good_maps` count=1 shape=dict(category, category_id, category_type, desc, id, name)
  - rows `$.result[0].meta.area_path` count=4 shape=dict(name, path)
  - rows `$.result[1].meta.good_maps` count=6 shape=dict(category, category_id, category_type, desc, id, name)
  - rows `$.result[1].meta.area_path` count=4 shape=dict(name, path)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=51 shape=dict(close_at, contract_pay_percent, currency, good_count, green, id, last_price, meta, part_count, publicated_at, remain_time, start_price, status)
  - rows `$.result[0].meta.good_maps` count=1 shape=dict(category, category_id, category_type, desc, id, name)
  - rows `$.result[0].meta.area_path` count=4 shape=dict(name, path)
  - rows `$.result[1].meta.good_maps` count=6 shape=dict(category, category_id, category_type, desc, id, name)
  - rows `$.result[1].meta.area_path` count=4 shape=dict(name, path)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=51 shape=dict(category_id, code, deleted_at, id, inserted_at, name, product_id, product_name, type, updated_at)
  - rows `$.result[0].name` count=3 shape=dict(LOCALE, VALUE)
  - rows `$.result[1].name` count=3 shape=dict(LOCALE, VALUE)
  - rows `$.result[2].name` count=3 shape=dict(LOCALE, VALUE)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=16 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=7 shape=dict(code, id, name, scope, type)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=17 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=51 shape=dict(close_at, contract_pay_percent, currency, good_count, green, id, last_price, meta, part_count, publicated_at, remain_time, start_price, status)
  - rows `$.result[0].meta.good_maps` count=1 shape=dict(category, category_id, category_type, desc, id, name)
  - rows `$.result[0].meta.area_path` count=4 shape=dict(name, path)
  - rows `$.result[1].meta.good_maps` count=6 shape=dict(category, category_id, category_type, desc, id, name)
  - rows `$.result[1].meta.area_path` count=4 shape=dict(name, path)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.purchase_positions` count=1 shape=dict(category_id, company_id, count, count_goods, count_service, currency, deleted_at, expense_item_code, goods, id, inserted_at, meta, month_begin, month_end, name, proc_id, proc_type, status, total_price, type)
  - rows `$.result.purchase_positions[0].goods` count=1 shape=dict(amount, category, deleted_at, id, inserted_at, positions_id, price, product_id, product_name, product_properties, type, type_item, unit, updated_at)
  - rows `$.result.purchase_positions[0].goods[0].product_properties` count=1 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.position.goods` count=1 shape=dict(amount, category, deleted_at, id, inserted_at, positions_id, price, product_id, product_name, product_properties, type, type_item, unit, updated_at)
  - rows `$.result.position.goods[0].product_properties` count=1 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.lots` count=1 shape=dict(id, opts)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=1 shape=dict(fields, id, item_id, lot_id)
  - rows `$.result[0].fields.product_properties.value` count=2 shape=dict(prop_name, val_name)
  - rows `$.result[0].fields.month_delivery.dataSource` count=12 shape=dict(id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=4 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(code, has_children, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=400
  - rows `$` count=1 shape=dict(error, jsonrpc)
- `POST` https://api.xt-xarid.uz/urpc status=400
  - rows `$` count=1 shape=dict(error, jsonrpc)
