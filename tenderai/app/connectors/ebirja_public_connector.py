from __future__ import annotations

from typing import Any

import httpx

from app.connectors.common import area_path_to_text, build_raw_text, maybe_float, maybe_int, pick_region_name, pick_text
from app.schemas import Evidence


class EbirjaPublicConnector:
    API_BASE = "https://xarid-api.ebirja.uz"
    SITE_URL = "https://xarid.ebirja.uz/uz"

    DATASETS = [
        {
            "key": "shop-e-shop",
            "source_name": "xarid.ebirja.uz/e-shop",
            "source_type": "ebirja_shop_listing",
            "kind": "shop",
            "platform_display": "e-shop",
        },
        {
            "key": "shop-national-shop",
            "source_name": "xarid.ebirja.uz/national-shop",
            "source_type": "ebirja_shop_listing",
            "kind": "shop",
            "platform_display": "national-shop",
        },
        {
            "key": "auction-1",
            "source_name": "xarid.ebirja.uz/auction",
            "source_type": "ebirja_active_auction",
            "kind": "auction",
            "auction_type": 1,
        },
        {
            "key": "auction-2",
            "source_name": "xarid.ebirja.uz/local-auction",
            "source_type": "ebirja_active_auction",
            "kind": "auction",
            "auction_type": 2,
        },
        {
            "key": "tender-1",
            "source_name": "xarid.ebirja.uz/tender",
            "source_type": "ebirja_active_tender",
            "kind": "tender",
            "type": 1,
            "states": [45, 50],
        },
        {
            "key": "tender-2",
            "source_name": "xarid.ebirja.uz/selection",
            "source_type": "ebirja_active_tender",
            "kind": "tender",
            "type": 2,
            "states": [45, 50],
        },
        {
            "key": "offer-request",
            "source_name": "xarid.ebirja.uz/offer-request",
            "source_type": "ebirja_offer_request",
            "kind": "offer-request",
        },
        {
            "key": "contract-shop-e",
            "source_name": "xarid.ebirja.uz/contracts/e-shop",
            "source_type": "ebirja_contract_shop",
            "kind": "contract-shop",
            "contract_type": "e-shop",
        },
        {
            "key": "contract-shop-national",
            "source_name": "xarid.ebirja.uz/contracts/national-shop",
            "source_type": "ebirja_contract_shop",
            "kind": "contract-shop",
            "contract_type": "national-shop",
        },
        {
            "key": "contract-auction-1",
            "source_name": "xarid.ebirja.uz/contracts/auction",
            "source_type": "ebirja_contract_auction",
            "kind": "contract-auction",
            "auction_type": 1,
        },
        {
            "key": "contract-auction-2",
            "source_name": "xarid.ebirja.uz/contracts/local-auction",
            "source_type": "ebirja_contract_auction",
            "kind": "contract-auction",
            "auction_type": 2,
        },
        {
            "key": "contract-tender-1",
            "source_name": "xarid.ebirja.uz/contracts/tender",
            "source_type": "ebirja_contract_tender",
            "kind": "contract-tender",
            "type": 1,
        },
        {
            "key": "contract-tender-2",
            "source_name": "xarid.ebirja.uz/contracts/selection",
            "source_type": "ebirja_contract_tender",
            "kind": "contract-tender",
            "type": 2,
        },
        {
            "key": "contract-offer-request",
            "source_name": "xarid.ebirja.uz/contracts/offer-request",
            "source_type": "ebirja_contract_offer_request",
            "kind": "contract-offer-request",
        },
    ]

    HEADERS = {
        "Accept": "application/json",
        "Origin": "https://xarid.ebirja.uz",
        "Referer": "https://xarid.ebirja.uz/",
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 Chrome/120 Safari/537.36"
        ),
    }

    async def _get(self, client: httpx.AsyncClient, path: str, *, params: dict[str, Any]) -> dict[str, Any]:
        response = await client.get(
            f"{self.API_BASE}/{path}",
            params=params,
            headers=self.HEADERS,
            timeout=60,
        )
        response.raise_for_status()
        data = response.json()
        return data if isinstance(data, dict) else {}

    def _build_shop_evidence(self, dataset: dict[str, Any], row: dict[str, Any]) -> Evidence:
        classifier = row.get("classifier") if isinstance(row.get("classifier"), dict) else {}
        category = classifier.get("classifier_category") if isinstance(classifier.get("classifier_category"), dict) else {}
        quantity = maybe_float(row.get("quantity"))
        unit_price = maybe_float(row.get("unit_price"))
        raw_text = build_raw_text(
            [
                ("Manba", dataset["source_name"]),
                ("ID", row.get("id")),
                ("Sarlavha", row.get("title")),
                ("Mahsulot", classifier.get("title_uz") or classifier.get("title_ru")),
                ("Kod", classifier.get("code")),
                ("Miqdor", quantity),
                ("Birlik narx", unit_price),
                ("Mamlakat", row.get("made_in")),
                ("Faolsiz sana", row.get("inactive_date")),
            ]
        )
        return Evidence(
            source_name=dataset["source_name"],
            source_type=dataset["source_type"],
            source_url=self.SITE_URL,
            lot_id=str(row.get("id") or ""),
            lot_display_no=pick_text(row.get("title")) or None,
            product_name=pick_text(row.get("title")) or pick_text(classifier),
            category_name=pick_text(category) or pick_text(classifier),
            condition=pick_text(row.get("made_in")) or None,
            amount=quantity,
            deal_cost=None,
            unit_price=unit_price,
            currency="UZS",
            region=None,
            provider_name=None,
            deal_date=pick_text(row.get("inactive_date")) or None,
            deal_status_name=None,
            payment_status=None,
            raw_payload=row,
            raw_text=raw_text,
            participants_count=None,
            customer_name=None,
            customer_inn=None,
            provider_inn=None,
            start_cost=None,
            contract_file_name=None,
            contract_file_path=None,
            additional_protocol_file_name=None,
            additional_protocol_file_path=None,
            procedure_type=pick_text(row.get("platform_display")) or dataset["key"],
            contract_number=None,
            begin_date=None,
            end_date=pick_text(row.get("inactive_date")) or None,
            address=None,
            district=None,
            country=pick_text(row.get("made_in")) or None,
            measure=None,
            manufacturer_country=pick_text(row.get("made_in")) or None,
            status_code=None,
            time_left_seconds=None,
        )

    def _build_auction_evidence(self, dataset: dict[str, Any], row: dict[str, Any]) -> Evidence:
        company = row.get("company") if isinstance(row.get("company"), dict) else {}
        raw_text = build_raw_text(
            [
                ("Manba", dataset["source_name"]),
                ("Lot", row.get("lot")),
                ("Sarlavha", row.get("title")),
                ("Buyurtmachi", company.get("title")),
                ("Buyurtmachi STIR", company.get("tin")),
                ("Hudud", row.get("region")),
                ("Tuman", row.get("district")),
                ("Manzil", row.get("address")),
                ("Boshlanish", row.get("begin_date")),
                ("Tugash", row.get("auction_end")),
                ("Joriy narx", row.get("current_price")),
                ("Boshlang'ich summa", row.get("total_sum")),
                ("Takliflar", row.get("offer_count")),
            ]
        )
        return Evidence(
            source_name=dataset["source_name"],
            source_type=dataset["source_type"],
            source_url=self.SITE_URL,
            lot_id=str(row.get("id") or row.get("lot") or ""),
            lot_display_no=pick_text(row.get("lot")) or None,
            product_name=pick_text(row.get("title")) or None,
            category_name=None,
            condition=None,
            amount=maybe_float(row.get("position_count")),
            deal_cost=maybe_float(row.get("current_price")),
            unit_price=None,
            currency="UZS",
            region=pick_region_name(row.get("region")),
            provider_name=None,
            deal_date=pick_text(row.get("begin_date")) or None,
            deal_status_name=None,
            payment_status=None,
            raw_payload=row,
            raw_text=raw_text,
            participants_count=maybe_int(row.get("offer_count")),
            customer_name=pick_text(company.get("title")) or None,
            customer_inn=pick_text(company.get("tin")) or None,
            provider_inn=None,
            start_cost=maybe_float(row.get("total_sum")),
            contract_file_name=None,
            contract_file_path=None,
            additional_protocol_file_name=None,
            additional_protocol_file_path=None,
            procedure_type="auction",
            contract_number=None,
            begin_date=pick_text(row.get("begin_date")) or None,
            end_date=pick_text(row.get("auction_end")) or None,
            address=pick_text(row.get("address")) or None,
            district=pick_region_name(row.get("district")),
            country=None,
            measure=None,
            manufacturer_country=None,
            status_code=pick_text(row.get("type")) or None,
            time_left_seconds=None,
        )

    def _build_tender_evidences(self, dataset: dict[str, Any], row: dict[str, Any]) -> list[Evidence]:
        meta = row.get("meta") if isinstance(row.get("meta"), dict) else {}
        good_maps = meta.get("good_maps") if isinstance(meta.get("good_maps"), list) else []
        company_name = pick_text(meta.get("company_name")) or pick_text(row.get("company_name"))
        company_inn = pick_text(meta.get("company_inn")) or None
        region = area_path_to_text(meta.get("area_path")) or None
        evidences: list[Evidence] = []
        for good in good_maps or [None]:
            amount = maybe_float(good.get("amount")) if isinstance(good, dict) else None
            raw_text = build_raw_text(
                [
                    ("Manba", dataset["source_name"]),
                    ("ID", row.get("id")),
                    ("Protsedura", row.get("name")),
                    ("Mahsulot", good.get("name") if isinstance(good, dict) else row.get("name")),
                    ("Kod", good.get("id") if isinstance(good, dict) else None),
                    ("Miqdor", amount),
                    ("Narx", good.get("price") if isinstance(good, dict) else None),
                    ("Jami", good.get("totalcost_item") if isinstance(good, dict) else row.get("totalcost")),
                    ("Buyurtmachi", company_name),
                    ("Buyurtmachi STIR", company_inn),
                    ("Hudud", region),
                    ("E'lon qilingan", row.get("publicated_at")),
                    ("Yopilish", row.get("close_at")),
                ]
            )
            evidences.append(
                Evidence(
                    source_name=dataset["source_name"],
                    source_type=dataset["source_type"],
                    source_url=self.SITE_URL,
                    lot_id=str(row.get("id") or ""),
                    lot_display_no=pick_text(row.get("id")) or None,
                    product_name=pick_text(good.get("name")) if isinstance(good, dict) else pick_text(row.get("name")),
                    category_name=pick_text(good.get("category")) if isinstance(good, dict) else None,
                    condition=pick_text(row.get("name")) or None,
                    amount=amount,
                    deal_cost=maybe_float(good.get("totalcost_item")) if isinstance(good, dict) else maybe_float(row.get("totalcost")),
                    unit_price=maybe_float(good.get("price")) if isinstance(good, dict) else None,
                    currency=pick_text(row.get("currency")) or "UZS",
                    region=region,
                    provider_name=None,
                    deal_date=pick_text(row.get("publicated_at")) or None,
                    deal_status_name=pick_text(row.get("status")) or None,
                    payment_status=None,
                    raw_payload=row,
                    raw_text=raw_text,
                    participants_count=maybe_int(row.get("part_count")),
                    customer_name=company_name or None,
                    customer_inn=company_inn,
                    provider_inn=None,
                    start_cost=maybe_float(row.get("totalcost")),
                    contract_file_name=None,
                    contract_file_path=None,
                    additional_protocol_file_name=None,
                    additional_protocol_file_path=None,
                    procedure_type=dataset["source_name"].split("/")[-1],
                    contract_number=pick_text(row.get("contract_number")) or None,
                    begin_date=pick_text(row.get("publicated_at")) or None,
                    end_date=pick_text(row.get("close_at")) or None,
                    address=None,
                    district=None,
                    country=None,
                    measure=pick_text(good.get("unit")) if isinstance(good, dict) else None,
                    manufacturer_country=None,
                    status_code=pick_text(row.get("status")) or None,
                    time_left_seconds=maybe_int(row.get("remain_time")),
                )
            )
        return evidences

    def _build_offer_request_evidence(self, dataset: dict[str, Any], row: dict[str, Any]) -> Evidence:
        company = row.get("company") if isinstance(row.get("company"), dict) else {}
        raw_text = build_raw_text(
            [
                ("Manba", dataset["source_name"]),
                ("Lot", row.get("lot")),
                ("Sarlavha", row.get("title")),
                ("Buyurtmachi", company.get("title")),
                ("Buyurtmachi STIR", company.get("tin")),
                ("Hudud", row.get("region")),
                ("Tuman", row.get("district")),
                ("Manzil", row.get("address")),
                ("Boshlanish", row.get("begin_date")),
                ("Tugash", row.get("end_date")),
                ("Jami narx", row.get("total_price")),
            ]
        )
        return Evidence(
            source_name=dataset["source_name"],
            source_type=dataset["source_type"],
            source_url=self.SITE_URL,
            lot_id=str(row.get("id") or ""),
            lot_display_no=pick_text(row.get("lot")) or None,
            product_name=pick_text(row.get("title")) or None,
            category_name=None,
            condition=None,
            amount=maybe_float(row.get("position_count")),
            deal_cost=maybe_float(row.get("total_price")),
            unit_price=None,
            currency="UZS",
            region=pick_region_name(row.get("region")),
            provider_name=None,
            deal_date=pick_text(row.get("begin_date")) or None,
            deal_status_name=None,
            payment_status=None,
            raw_payload=row,
            raw_text=raw_text,
            participants_count=maybe_int(row.get("bids_count")),
            customer_name=pick_text(company.get("title")) or None,
            customer_inn=pick_text(company.get("tin")) or None,
            provider_inn=None,
            start_cost=maybe_float(row.get("total_price")),
            contract_file_name=None,
            contract_file_path=None,
            additional_protocol_file_name=None,
            additional_protocol_file_path=None,
            procedure_type="offer-request",
            contract_number=None,
            begin_date=pick_text(row.get("begin_date")) or None,
            end_date=pick_text(row.get("end_date")) or None,
            address=pick_text(row.get("address")) or None,
            district=pick_region_name(row.get("district")),
            country=None,
            measure=None,
            manufacturer_country=None,
            status_code=None,
            time_left_seconds=None,
        )

    def _build_contract_evidence(self, dataset: dict[str, Any], row: dict[str, Any]) -> Evidence:
        raw_text = build_raw_text(
            [
                ("Manba", dataset["source_name"]),
                ("Shartnoma", row.get("number")),
                ("Lot", row.get("order")),
                ("Buyurtmachi", row.get("customer")),
                ("Yetkazib beruvchi", row.get("producer")),
                ("Narx", row.get("price")),
                ("Sana", row.get("created_at")),
                ("Holat", row.get("status")),
            ]
        )
        order = row.get("order") if isinstance(row.get("order"), dict) else {}
        customer = row.get("customer") if isinstance(row.get("customer"), dict) else {}
        producer = row.get("producer") if isinstance(row.get("producer"), dict) else {}
        return Evidence(
            source_name=dataset["source_name"],
            source_type=dataset["source_type"],
            source_url=self.SITE_URL,
            lot_id=str(row.get("id") or row.get("number") or ""),
            lot_display_no=pick_text(order.get("lot_number")) or pick_text(row.get("number")) or None,
            product_name=pick_text(row.get("number")) or pick_text(order.get("lot_number")) or None,
            category_name=None,
            condition=None,
            amount=None,
            deal_cost=maybe_float(row.get("price")),
            unit_price=None,
            currency=pick_text(row.get("currency")) or "UZS",
            region=None,
            provider_name=pick_text(producer.get("title")) or None,
            deal_date=pick_text(row.get("created_at")) or None,
            deal_status_name=pick_text(row.get("status")) or None,
            payment_status=None,
            raw_payload=row,
            raw_text=raw_text,
            participants_count=None,
            customer_name=pick_text(customer.get("title")) or None,
            customer_inn=None,
            provider_inn=None,
            start_cost=None,
            contract_file_name=None,
            contract_file_path=None,
            additional_protocol_file_name=None,
            additional_protocol_file_path=None,
            procedure_type=dataset["source_name"].split("/")[-1],
            contract_number=pick_text(row.get("number")) or None,
            begin_date=None,
            end_date=None,
            address=None,
            district=None,
            country=None,
            measure=None,
            manufacturer_country=None,
            status_code=pick_text(row.get("status")) or None,
            time_left_seconds=None,
        )

    async def fetch_dataset_page(
        self,
        client: httpx.AsyncClient,
        dataset: dict[str, Any],
        *,
        page_index: int,
        page_size: int,
    ) -> tuple[list[Evidence], bool]:
        kind = dataset["kind"]
        if kind == "shop":
            payload = await self._get(
                client,
                "shop/product/announce-list",
                params={"currentPage": page_index, "perPage": page_size, "platform_display": dataset["platform_display"]},
            )
            rows = (((payload.get("result") or {}).get("data")) if isinstance(payload.get("result"), dict) else []) or []
            meta = ((payload.get("result") or {}).get("meta")) if isinstance(payload.get("result"), dict) else {}
            evidences = [self._build_shop_evidence(dataset, row) for row in rows if isinstance(row, dict)]
            page_count = maybe_int(meta.get("pageCount")) if isinstance(meta, dict) else None
            has_more = page_count is not None and page_index + 1 < page_count or len(rows) >= page_size
            return evidences, bool(has_more)

        if kind == "auction":
            payload = await self._get(
                client,
                "auction/auction/active",
                params={"currentPage": page_index, "perPage": page_size, "auction_type": dataset["auction_type"]},
            )
            rows = (((payload.get("result") or {}).get("data")) if isinstance(payload.get("result"), dict) else []) or []
            meta = ((payload.get("result") or {}).get("meta")) if isinstance(payload.get("result"), dict) else {}
            evidences = [self._build_auction_evidence(dataset, row) for row in rows if isinstance(row, dict)]
            page_count = maybe_int(meta.get("pageCount")) if isinstance(meta, dict) else None
            has_more = page_count is not None and page_index + 1 < page_count or len(rows) >= page_size
            return evidences, bool(has_more)

        if kind == "tender":
            all_rows: list[dict[str, Any]] = []
            has_more = False
            for state in dataset["states"]:
                payload = await self._get(
                    client,
                    "tender-v2/producer/active-lots",
                    params={"currentPage": page_index, "perPage": page_size, "type": dataset["type"], "state": state},
                )
                rows = (((payload.get("result") or {}).get("data")) if isinstance(payload.get("result"), dict) else []) or []
                meta = ((payload.get("result") or {}).get("meta")) if isinstance(payload.get("result"), dict) else {}
                all_rows.extend(row for row in rows if isinstance(row, dict))
                page_count = maybe_int(meta.get("pageCount")) if isinstance(meta, dict) else None
                has_more = has_more or bool(page_count is not None and page_index + 1 < page_count or len(rows) >= page_size)
            evidences: list[Evidence] = []
            for row in all_rows:
                evidences.extend(self._build_tender_evidences(dataset, row))
            return evidences, has_more

        if kind == "offer-request":
            payload = await self._get(
                client,
                "offer-request/offer-request/announce-list",
                params={"currentPage": page_index, "perPage": page_size},
            )
            rows = (((payload.get("result") or {}).get("data")) if isinstance(payload.get("result"), dict) else []) or []
            meta = ((payload.get("result") or {}).get("meta")) if isinstance(payload.get("result"), dict) else {}
            evidences = [self._build_offer_request_evidence(dataset, row) for row in rows if isinstance(row, dict)]
            page_count = maybe_int(meta.get("pageCount")) if isinstance(meta, dict) else None
            has_more = page_count is not None and page_index + 1 < page_count or len(rows) >= page_size
            return evidences, bool(has_more)

        if kind == "contract-shop":
            payload = await self._get(
                client,
                "common/contract/external-shop",
                params={"type": dataset["contract_type"], "currentPage": page_index, "perPage": page_size},
            )
        elif kind == "contract-auction":
            payload = await self._get(
                client,
                "common/contract/external-auction",
                params={"auction_type": dataset["auction_type"], "currentPage": page_index, "perPage": page_size, "expand": "classifiers,moderating,history"},
            )
        elif kind == "contract-tender":
            payload = await self._get(
                client,
                "common/contract/external-tender",
                params={"type": dataset["type"], "currentPage": page_index, "perPage": page_size},
            )
        else:
            payload = await self._get(
                client,
                "common/contract/external-offer-request",
                params={"currentPage": page_index, "perPage": page_size, "expand": "classifiers,moderating,history"},
            )

        rows = (((payload.get("result") or {}).get("data")) if isinstance(payload.get("result"), dict) else []) or []
        meta = ((payload.get("result") or {}).get("meta")) if isinstance(payload.get("result"), dict) else {}
        evidences = [self._build_contract_evidence(dataset, row) for row in rows if isinstance(row, dict)]
        page_count = maybe_int(meta.get("pageCount")) if isinstance(meta, dict) else None
        has_more = page_count is not None and page_index + 1 < page_count or len(rows) >= page_size
        return evidences, bool(has_more)
