# Deep Column Audit

URL: `https://xt-xarid.uz/procedure/request_proposals`

## Column Candidates

### Buyurtmachi -> `customer_name`
- Topilmadi

### Portal -> `source_name`
- `fields.item_delivery_period` score=10.0 reason=path~site sample=365 endpoint=POST https://api.xt-xarid.uz/urpc
- `host` score=10.0 reason=path~host sample=proc endpoint=POST https://api.xt-xarid.uz/urpc

### Savdo turi -> `procedure_type`
- `result.rights_list.cancel_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.freeze_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.get_internal_procedure_state` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.init_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.log_procedure` score=20.0 reason=path~procedure, path~proc sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Lot raqami -> `lot_display_no`
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/rpc
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/rpc
- `lot_id` score=10.0 reason=path~lot sample=1 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=10.0 reason=path~lot sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=10.0 reason=path~lot sample=0 endpoint=POST https://api.xt-xarid.uz/rpc

### Tovar/xizmatning kategoriyasi -> `category_name`
- Topilmadi

### Tovar/xizmatning nomi -> `product_name`
- `fields.product` score=10.0 reason=path~product sample=Услуга по техническому обслуживанию железнодорожных локомотивов и подвижного состава endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.product_code` score=10.0 reason=path~product sample=33.17.11.000_00003 endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.product_properties` score=10.0 reason=path~product sample=d27af2f1-9e89-485c-8c41-13b36c00720d endpoint=POST https://api.xt-xarid.uz/urpc
- `prop_name` score=10.0 reason=path~name sample=Единица измерения endpoint=POST https://api.xt-xarid.uz/urpc
- `val_name` score=10.0 reason=path~name sample=усл.ед endpoint=POST https://api.xt-xarid.uz/urpc

### Tovar/xizmatning texnik parametri -> `condition`
- `fields.product_properties` score=30.0 reason=path~properties, path~product_properties, path~field sample=d27af2f1-9e89-485c-8c41-13b36c00720d endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.spec` score=20.0 reason=path~spec, path~field sample=Услуги по текущей ремонту (ТР) грузовых вагонов endpoint=POST https://api.xt-xarid.uz/urpc
- `desc` score=10.0 reason=path~desc sample=Ушбу тизимда рўйхатдан ўтган давлат харидлари буюртмачилари, етказиб берувчилари ва бошқа иштирокчиларининг тўлиқ рўйхати endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Тизимнинг ишлаши ҳақида маълумот endpoint=POST https://api.xt-xarid.uz/rpc
- `desc` score=10.0 reason=path~desc sample=Ваколатли давлат органи билан имзоланган шартномага мувофиқ савдоларни ўтказиш учун операторнинг воситачилик йиғим миқдори endpoint=POST https://api.xt-xarid.uz/rpc

### Boshlang'ich summa -> `start_cost`
- `total_sum_lot` score=12.0 reason=path~total_sum, numeric sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=12.0 reason=path~total_sum, numeric sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `total_sum_lot` score=12.0 reason=path~total_sum, numeric sample=0 endpoint=POST https://api.xt-xarid.uz/rpc
- `result.017d1eda-fb94-fe04-913e-7c656c2a2f98.date_start` score=10.0 reason=path~start sample=2025-03-06T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc
- `result.04747f53-3e21-2bd3-7457-97f22c407f8f.date_start` score=10.0 reason=path~start sample=2025-11-15T19:00:00.000Z endpoint=POST https://api.xt-xarid.uz/rpc

### Lot bosilgan/E'lon joylashtirilgan sana -> `begin_date`
- Topilmadi

### Shartnoma sanasi -> `deal_date`
- Topilmadi

### Shartnoma raqami -> `contract_number`
- `result.rights_list.bind_contract_to_proc` score=10.0 reason=path~contract sample=granted endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.contracts_panel` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.edit_exchange_contract_call` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.repeat_exchange_contract_call` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc
- `result.rights_list.self_bind_contract_to_proc` score=10.0 reason=path~contract sample=denied endpoint=POST https://api.xt-xarid.uz/urpc

### Yetqazib beruvchi -> `provider_name`
- Topilmadi

### Yetqazib beruvchi STIR raqami -> `provider_inn`
- Topilmadi

### Miqdori -> `amount`
- `fields.amount` score=12.0 reason=path~amount, numeric sample=500.0 endpoint=POST https://api.xt-xarid.uz/urpc

### O'lchov birligi -> `measure`
- Topilmadi

### Valyuta (UZS,USD,EURO,GBP,RUB) -> `currency`
- `result.23f91006-dabf-8c82-04c5-4a914528029c.en_US` score=5.0 reason=currency_value sample=<b>Attention, users!</b> Starting April 1st, updated commission fee terms apply to lots listed in the <b>BUSINESS PROCUREMENT</b> section on the <b>Hayot Birja<... endpoint=POST https://api.xt-xarid.uz/rpc

### Shartnoma summasi -> `deal_cost`
- `fields.price` score=10.0 reason=path~price sample=11 000 000.00 Ўзбек сўми endpoint=POST https://api.xt-xarid.uz/urpc
- `fields.totalcost_item` score=10.0 reason=path~totalcost sample=5 500 000 000.00 Ўзбек сўми endpoint=POST https://api.xt-xarid.uz/urpc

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
- `GET` https://xt-xarid.uz/lng/uz_UZ@cyrillic.json?d=18.06.2026,%2000:40:24 status=200
  - rows `$` count=1 shape=dict(domain, locale_data)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result.data.top_menu` count=4 shape=dict(items, label)
  - rows `$.result.data.top_menu[0].items` count=15 shape=dict(icon, label)
  - rows `$.result.data.top_menu[1].items` count=12 shape=dict(icon, label)
  - rows `$.result.data.top_menu[2].items` count=3 shape=dict(desc, label, url)
  - rows `$.result.data.top_links` count=5 shape=dict(desc, title, url)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=5 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=14 shape=dict(has_children, id, name, parent_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=51 shape=dict(area, close_at, company_id, company_name, contract_id, contract_number, currency, good, good_count, green, id, is_new_multilot, lang, lot_count, meta, multilot, name, part_count, publicated_at, remain_time)
  - rows `$.result[0].meta.lots` count=1 shape=dict(item_count, lot_id, total_sum_lot)
  - rows `$.result[0].meta.good_maps` count=1 shape=dict(amount, id, lot_id, name, price, totalcost_item, unit)
  - rows `$.result[1].meta.lots` count=1 shape=dict(item_count, lot_id, total_sum_lot)
  - rows `$.result[1].meta.good_maps` count=1 shape=dict(amount, id, lot_id, name, price, totalcost_item, unit)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=10 shape=dict(code, id, name)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.fields.tech_task_additional_files.value` count=1 shape=dict(id, meta, name)
  - rows `$.result.fields.start_price_file.value` count=1 shape=dict(id, meta, name)
  - rows `$.result.fields.sources_of_finance.value` count=1 shape=dict(group, host, id, lang, method, name, now, proc_id, sum, time, user_ip)
  - rows `$.result.fields.sources_of_finance.dataSource.store` count=1 shape=dict(actions, group, host, id, lang, method, name, now, proc_id, sum, time, user_ip)
  - rows `$.result.fields.sources_of_finance.attr.columns` count=2 shape=dict(field, label)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result.lots` count=1 shape=dict(fields, id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$.result` count=1 shape=dict(blocked, blocked_from, blocked_to, buyer_type_id, deleted_at, director_name, email, fulltitle, id, inn, legal_address, legal_area_id, meta, postal_address, postal_area_id, registration_status, title)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=1 shape=dict(fields, id, item_id, lot_id)
  - rows `$.result[0].fields.product_properties.value` count=1 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
- `POST` https://api.xt-xarid.uz/rpc status=200
  - rows `$` count=1 shape=dict(id, jsonrpc, result)
- `POST` https://api.xt-xarid.uz/urpc status=200
  - rows `$.result` count=1 shape=dict(fields, id, item_id, lot_id)
  - rows `$.result[0].fields.product_properties.value` count=1 shape=dict(prop_id, prop_name, prop_numb, val_name, val_numb, value_id)
