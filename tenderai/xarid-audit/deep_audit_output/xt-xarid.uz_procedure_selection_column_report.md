# Deep Column Audit

URL: `https://xt-xarid.uz/procedure/selection`

## Column Candidates

### Buyurtmachi -> `customer_name`
- Topilmadi

### Portal -> `source_name`
- `fields.item_delivery_period` score=10.0 reason=path~site sample=90 endpoint=POST https://api.xt-xarid.uz/urpc
- `host` score=10.0 reason=path~host sample=api.xt-xarid.uz:443 endpoint=POST https://api.xt-xarid.uz/urpc
- `host` score=10.0 reason=path~host sample=proc endpoint=POST https://api.xt-xarid.uz/urpc
- `host` score=10.0 reason=path~host sample=proc endpoint=POST https://api.xt-xarid.uz/urpc
- `host` score=10.0 reason=path~host sample=proc endpoint=POST https://api.xt-xarid.uz/urpc

### Savdo turi -> `procedure_type`
- `result.rights_list.activate_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.agree_objections_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.bind_procedure_with_obscura` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.cancel_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.check_docs_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Lot raqami -> `lot_display_no`
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/rpc
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/rpc
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=10.0 reason=path~lot sample=336000000 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=10.0 reason=path~lot sample=0 endpoint=POST https://api.xt-xarid.uz/rpc

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `fields.product` score=10.0 reason=path~product sample=Пружина большая endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.product_commercial` score=10.0 reason=path~product sample=Пружина большая endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.product_properties` score=10.0 reason=path~product sample=32.30.15.140_00027, 12.0, шт endpoint=POST https://api.xt-xarid.uz/urpc
- `node_name` score=10.0 reason=path~name sample=ms_pp endpoint=POST https://api.xt-xarid.uz/urpc
- `prop_name` score=10.0 reason=path~name sample=Код товара endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning texnik parametri -> `condition`
- `fields.product_properties` score=30.0 reason=path~properties, path~product_properties, path~field sample=32.30.15.140_00027, 12.0, шт endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.spec` score=20.0 reason=path~spec, path~field sample=Пружина грохота ПФГ-27 FALCON (720005) endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.spec_l2` score=20.0 reason=path~spec, path~field sample=Пружина грохота ПФГ-27 FALCON (720005) endpoint=POST https://api.xt-xarid.uz/urpc
- `desc` score=10.0 reason=path~desc sample=Ушбу тизимда рўйхатдан ўтган давлат харидлари буюртмачилари, етказиб берувчилари ва бошқа иштирокчиларининг тўлиқ рўйхати endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Тизимнинг ишлаши ҳақида маълумот endpoint=POST https://api.xt-xarid.uz/rpc

### Boshlang'ich summa -> `start_cost`
- `total_sum_lot` score=12.0 reason=path~total_sum, numeric sample=336000000 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=12.0 reason=path~total_sum, numeric sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=12.0 reason=path~total_sum, numeric sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `result.017d1eda-fb94-fe04-913e-7c656c2a2f98.date_start` score=10.0 reason=path~start sample=2025-03-06T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.04747f53-3e21-2bd3-7457-97f22c407f8f.date_start` score=10.0 reason=path~start sample=2025-11-15T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc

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
- `fields.amount_clone` score=10.0 reason=path~amount sample=12.00 шт endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price_and_amount_ad` score=10.0 reason=path~amount sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### O'lchov birligi -> `measure`
- `fields.unit_clone` score=10.0 reason=path~unit sample=шт endpoint=POST https://api.xt-xarid.uz/urpc

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `result.23f91006-dabf-8c82-04c5-4a914528029c.en_US` score=5.0 reason=currency_value sample=<b>Attention, users!</b> Starting April 1st, updated commission fee terms apply to lots listed in the <b>BUSINESS PROCUREMENT</b> section on the <b>Hayot Birja<... endpoint=POST https://api.xt-xarid.uz/rpc
- `sum` score=5.0 reason=currency_value sample=220 850.00 USD endpoint=POST https://api.xt-xarid.uz/urpc

### Shartnoma summasi -> `deal_cost`
- `fields.price` score=10.0 reason=path~price sample=900.00 АҚШ доллари endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.totalcost_item` score=10.0 reason=path~totalcost sample=10 800.00 АҚШ доллари endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.change_price_and_amount_ad` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.delete_price` score=10.0 reason=path~price sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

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
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:32:25 status=200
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
  - rows `$.result` count=17 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=51 shape=dict(close_at, close_docs_objections_at, currency, docs_objections_remain_time, good_count, green, id, lang, lot_count, meta, name, part_count, publicated_at, remain_time, status, totalcost)
  - rows `$.result[0].meta.lots` count=1 shape=dict(item_count, lot_id, total_sum_lot)
  - rows `$.result[0].meta.good_maps` count=1 shape=dict(amount, category, category_id, category_type, id, lot_id, name, price, totalcost_item, unit)
  - rows `$.result[0].meta.area_path` count=4 shape=dict(name, path)
  - rows `$.result[1].meta.lots` count=1 shape=dict(item_count, lot_id, total_sum_lot)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=6 shape=dict(anno, code, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=24 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.fields.proc_custom4.value` count=1 shape=dict(id, meta, name)
  - rows `$.result.fields.proc_custom8.wrapper.info` count=2 shape=dict(content, label, title)
  - rows `$.result.fields.proc_custom8.wrapper.description` count=8 shape=dict(label, text)
  - rows `$.result.fields.proc_optional_1.wrapper.info` count=1 shape=dict(content, label, title)
  - rows `$.result.fields.proc_optional_1.wrapper.description` count=3 shape=dict(label, link, text)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.lots` count=1 shape=dict(fields, id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:32:54 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.childs.reference_edit.params.list` count=13 shape=dict(id, name)
  - rows `$.result.childs.partners.params.list` count=5 shape=dict(href, img, title)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:32:55 status=200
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
  - rows `$.result.fields.proc_custom4.value` count=1 shape=dict(id, meta, name)
  - rows `$.result.fields.proc_custom8.wrapper.info` count=2 shape=dict(content, label, title)
  - rows `$.result.fields.proc_custom8.wrapper.description` count=8 shape=dict(label, text)
  - rows `$.result.fields.proc_optional_1.wrapper.info` count=1 shape=dict(content, label, title)
  - rows `$.result.fields.proc_optional_1.wrapper.description` count=3 shape=dict(label, link, text)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.lots` count=1 shape=dict(fields, id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=24 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(data, deleted_at, id, inserted_at, meta, status, type, updated_at)
  - rows `$.result[0].data.content` count=6 shape=dict(items, title)
  - rows `$.result[0].data.content[0].items` count=1 shape=dict(ru, uz)
  - rows `$.result[0].data.content[1].items` count=7 shape=dict(ru, uz)
  - rows `$.result[0].data.content[2].items` count=5 shape=dict(ru, uz)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(code, has_children, id, name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=16 shape=dict(fields, id, item_id, lot_id)
  - rows `$.result[0].fields.product_properties.value` count=3 shape=dict(prop_name, val_name)
  - rows `$.result[1].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
  - rows `$.result[2].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=16 shape=dict(fields, id, item_id, lot_id)
  - rows `$.result[0].fields.product_properties.value` count=3 shape=dict(prop_name, val_name)
  - rows `$.result[1].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
  - rows `$.result[2].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=16 shape=dict(fields, id, item_id, lot_id)
  - rows `$.result[0].fields.product_properties.value` count=3 shape=dict(prop_name, val_name)
  - rows `$.result[1].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
  - rows `$.result[2].fields.product_properties.value` count=5 shape=dict(prop_name, val_name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(data, deleted_at, id, inserted_at, meta, status, type, updated_at)
  - rows `$.result[0].data.content` count=6 shape=dict(items, title)
  - rows `$.result[0].data.content[0].items` count=1 shape=dict(ru, uz)
  - rows `$.result[0].data.content[1].items` count=7 shape=dict(ru, uz)
  - rows `$.result[0].data.content[2].items` count=5 shape=dict(ru, uz)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
