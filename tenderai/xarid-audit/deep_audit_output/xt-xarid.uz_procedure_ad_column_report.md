# Deep Column Audit

URL: `https://xt-xarid.uz/procedure/ad`

## Column Candidates

### Buyurtmachi -> `customer_name`
- Topilmadi

### Portal -> `source_name`
- Topilmadi

### Savdo turi -> `procedure_type`
- `result.rights_list.activate_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.agree_objections_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.bind_procedure_with_obscura` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.cancel_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.check_docs_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Lot raqami -> `lot_display_no`
- `result.rights_list.get_lots` score=10.0 reason=path~lot sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.stop_lot` score=10.0 reason=path~lot sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `prop_name` score=10.0 reason=path~name sample=Единица измерения endpoint=POST https://api.xt-xarid.uz/rpc
- `prop_name` score=10.0 reason=path~name sample=Ўлчов бирлиги endpoint=POST https://api.xt-xarid.uz/rpc
- `prop_name` score=10.0 reason=path~name sample=Единица измерения endpoint=POST https://api.xt-xarid.uz/rpc
- `val_name` score=10.0 reason=path~name sample=шт endpoint=POST https://api.xt-xarid.uz/rpc
- `val_name` score=10.0 reason=path~name sample=дона endpoint=POST https://api.xt-xarid.uz/rpc

### Tovar/xizmatning texnik parametri -> `condition`
- `desc` score=10.0 reason=path~desc sample=Ушбу тизимда рўйхатдан ўтган давлат харидлари буюртмачилари, етказиб берувчилари ва бошқа иштирокчиларининг тўлиқ рўйхати endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Тизимнинг ишлаши ҳақида маълумот endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Ваколатли давлат органи билан имзоланган шартномага мувофиқ савдоларни ўтказиш учун операторнинг воситачилик йиғим миқдори endpoint=POST https://api.xt-xarid.uz/rpc
- `items[0].desc` score=10.0 reason=path~desc sample=Ваколатли давлат органи билан имзоланган шартномага мувофиқ савдоларни ўтказиш учун операторнинг воситачилик йиғим миқдори endpoint=POST https://api.xt-xarid.uz/rpc
- `result.rights_list.agree_with_conditions` score=10.0 reason=path~condition sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Boshlang'ich summa -> `start_cost`
- `result.017d1eda-fb94-fe04-913e-7c656c2a2f98.date_start` score=10.0 reason=path~start sample=2025-03-06T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.04747f53-3e21-2bd3-7457-97f22c407f8f.date_start` score=10.0 reason=path~start sample=2025-11-15T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.127dfdce-f9c0-6959-81b6-b4bc447329a3.date_start` score=10.0 reason=path~start sample=2026-01-25T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.12ad7a2f-8347-51b9-f114-1a0a963245d6.date_start` score=10.0 reason=path~start sample=2026-04-13T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.13830edb-e401-fb6a-8e15-823116045ba2.date_start` score=10.0 reason=path~start sample=2025-06-04T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- `result.rights_list.begin_agreement` score=10.0 reason=path~begin sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnoma sanasi -> `deal_date`
- Topilmadi

### Shartnoma raqami -> `contract_number`
- `result.rights_list.activate_exchange_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.activate_instant_transaction_by_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.bind_contract_to_proc` score=10.0 reason=path~contract sample=granted endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.callback_create_contract` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.contract_created` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi -> `provider_name`
- `result.rights_list.propose_price_to_seller` score=10.0 reason=path~seller sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `result.rights_list.change_price_and_amount_ad` score=10.0 reason=path~amount sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `result.23f91006-dabf-8c82-04c5-4a914528029c.en_US` score=5.0 reason=currency_value sample=<b>Attention, users!</b> Starting April 1st, updated commission fee terms apply to lots listed in the <b>BUSINESS PROCUREMENT</b> section on the <b>Hayot Birja<... endpoint=POST https://api.xt-xarid.uz/rpc

### Shartnoma summasi -> `deal_cost`
- `result.rights_list.change_price` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price_and_amount_ad` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.delete_price` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.delete_price_in_request` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.drop_all_old_prices` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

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
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:36:09 status=200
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
  - rows `$.result` count=10 shape=dict(amount, cart_proc_keys, close_at, currency, debug_info, green, id, images, is_self_ad, min_amount, name, owner_legal_area_id, owner_registration_status, price, product, product_name, remain_time, status, unit)
  - rows `$.result[0].product.product_properties` count=2 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[1].product.product_properties` count=1 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[2].product.product_properties` count=1 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=46 shape=dict(anno, code, gnk_code, is_normal, name, okei_id, plural, sort)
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
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=17 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=17 shape=dict(code, code2, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(amount, cart_proc_keys, close_at, currency, debug_info, green, id, images, is_self_ad, min_amount, name, owner_legal_area_id, owner_registration_status, price, product, product_name, remain_time, status, unit)
  - rows `$.result[0].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[1].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[2].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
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
  - rows `$.result` count=5 shape=dict(amount, cart_proc_keys, close_at, currency, debug_info, green, id, images, is_self_ad, min_amount, name, owner_legal_area_id, owner_registration_status, price, product, product_name, remain_time, status, unit)
  - rows `$.result[0].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[1].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[2].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.fields.license.dataSource` count=2 shape=dict(id, name)
  - rows `$.result.fields.__product_ktru.value` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.fields.header_type.source` count=1 shape=dict(icon, label)
  - rows `$.result.fields.product.value.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.fields.gtd.dataSource` count=2 shape=dict(id, name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:37:30 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(category_id, code, deleted_at, id, inserted_at, name, product_id, product_name, type, updated_at)
  - rows `$.result[0].name` count=3 shape=dict(LOCALE, VALUE)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=16 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=7 shape=dict(code, id, name, scope, type)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=17 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(amount, cart_proc_keys, close_at, currency, debug_info, green, id, images, is_self_ad, min_amount, name, owner_legal_area_id, owner_registration_status, price, product, product_name, remain_time, status, unit)
  - rows `$.result[0].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[1].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[2].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=46 shape=dict(anno, code, gnk_code, is_normal, name, okei_id, plural, sort)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:37:33 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.fields.license.dataSource` count=2 shape=dict(id, name)
  - rows `$.result.fields.__product_ktru.value` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.fields.header_type.source` count=1 shape=dict(icon, label)
  - rows `$.result.fields.product.value.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.fields.gtd.dataSource` count=2 shape=dict(id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:37:56 status=200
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
  - rows `$.result` count=1 shape=dict(category_id, code, deleted_at, id, inserted_at, name, product_id, product_name, type, updated_at)
  - rows `$.result[0].name` count=3 shape=dict(LOCALE, VALUE)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=7 shape=dict(code, id, name, scope, type)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=16 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=17 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(amount, cart_proc_keys, close_at, currency, debug_info, green, id, images, is_self_ad, min_amount, name, owner_legal_area_id, owner_registration_status, price, product, product_name, remain_time, status, unit)
  - rows `$.result[0].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[1].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[2].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/rpc status=429
  - rows `$` count=1 shape=dict(error)
- `POST` https://api.xt-xarid.uz/rpc status=429
  - rows `$` count=1 shape=dict(error)
- `POST` https://api.xt-xarid.uz/rpc status=429
  - rows `$` count=1 shape=dict(error)
- `POST` https://api.xt-xarid.uz/rpc status=429
  - rows `$` count=1 shape=dict(error)
- `POST` https://api.xt-xarid.uz/rpc status=429
  - rows `$` count=1 shape=dict(error)
- `POST` https://api.xt-xarid.uz/rpc status=429
  - rows `$` count=1 shape=dict(error)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:38:12 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(category_id, code, deleted_at, id, inserted_at, name, product_id, product_name, type, updated_at)
  - rows `$.result[0].name` count=3 shape=dict(LOCALE, VALUE)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=16 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=7 shape=dict(code, id, name, scope, type)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=17 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(amount, cart_proc_keys, close_at, currency, debug_info, green, id, images, is_self_ad, min_amount, name, owner_legal_area_id, owner_registration_status, price, product, product_name, remain_time, status, unit)
  - rows `$.result[0].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[1].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result[2].product.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=11 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=46 shape=dict(anno, code, gnk_code, is_normal, name, okei_id, plural, sort)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.fields.license.dataSource` count=2 shape=dict(id, name)
  - rows `$.result.fields.__product_ktru.value` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.fields.header_type.source` count=1 shape=dict(icon, label)
  - rows `$.result.fields.product.value.product_properties` count=6 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
  - rows `$.result.fields.gtd.dataSource` count=2 shape=dict(id, name)
