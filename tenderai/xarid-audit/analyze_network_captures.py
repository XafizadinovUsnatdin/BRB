from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
from urllib.parse import parse_qsl, urlparse


OUTPUT_DIR = Path("audit_output")
DOCS_DIR = Path("docs")


SITE_NOTES = {
    "xarid.ebirja.uz_uz": (
        "Current capture is shallow. It mostly contains Next.js route prefetches and a single "
        "statistics API call. Capture `/uz/shop`, `/uz/auction`, `/uz/tender`, `/uz/contracts/*`, "
        "`/uz/offer-request`, `/uz/prices`, `/uz/suppliers`, and `/uz/procurement-subjects` separately."
    ),
    "ebirja.uz_ru": (
        "This capture already includes the public EBIRJA procurement API family under "
        "`xarid-api.ebirja.uz` plus public content endpoints under `api.ebirja.uz`."
    ),
    "new-xarid.uzex.uz_home": (
        "Current capture exposes references, statistics, and completed auction deals. "
        "Login-driven captures are still needed for provider requests, bids, and private flows."
    ),
    "new.cooperation.uz_auction": (
        "Public auction and offer endpoints are already usable. Bid history and some provider flows "
        "still require authorization."
    ),
    "stat-new.cooperation.uz_all-deals": (
        "This is a ready-made public archive source. JSON list endpoints and XLSX exports are already public."
    ),
    "xt-xarid.uz_home": (
        "This capture shows a richer public JSON-RPC surface than the earlier static bundle probe. "
        "Public lists, procedure details, lookup tables, and file downloads are visible."
    ),
}


def now_iso() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def safe_stem(path: Path) -> str:
    name = path.name
    if name.endswith("_network.json"):
        return name[: -len("_network.json")]
    return path.stem


def load_json(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def unique_preserve(values: list[str]) -> list[str]:
    seen: set[str] = set()
    output: list[str] = []
    for value in values:
        if not value or value in seen:
            continue
        seen.add(value)
        output.append(value)
    return output


def extract_query_keys(url: str) -> list[str]:
    parsed = urlparse(url)
    return sorted({key for key, _ in parse_qsl(parsed.query, keep_blank_values=True) if key})


def endpoint_key(row: dict[str, Any]) -> str:
    parsed = urlparse(row.get("url") or "")
    return f"{row.get('method') or 'GET'} {parsed.scheme}://{parsed.netloc}{parsed.path}"


def parse_post_json(post_data: str | None) -> dict[str, Any] | list[Any] | None:
    if not post_data:
        return None
    try:
        parsed = json.loads(post_data)
    except Exception:
        return None
    return parsed if isinstance(parsed, (dict, list)) else None


def parse_preview_json(response_preview: str | None) -> dict[str, Any] | list[Any] | None:
    if not response_preview:
        return None
    try:
        parsed = json.loads(response_preview)
    except Exception:
        return None
    return parsed if isinstance(parsed, (dict, list)) else None


def keys_of_dict(value: Any, limit: int = 25) -> list[str]:
    if not isinstance(value, dict):
        return []
    return sorted(str(key) for key in list(value.keys())[:limit])


def sample_item_keys(items: Any, limit: int = 25) -> list[str]:
    if not isinstance(items, list) or not items:
        return []
    first = items[0]
    if not isinstance(first, dict):
        return []
    return sorted(str(key) for key in list(first.keys())[:limit])


def response_shape(preview_json: dict[str, Any] | list[Any] | None) -> dict[str, Any]:
    if preview_json is None:
        return {}

    if isinstance(preview_json, list):
        return {
            "type": "list",
            "item_keys": sample_item_keys(preview_json),
        }

    shape: dict[str, Any] = {
        "type": "object",
        "keys": keys_of_dict(preview_json),
    }

    for key in ("result", "data", "content", "meta", "errors"):
        value = preview_json.get(key)
        if isinstance(value, dict):
            shape[f"{key}_keys"] = keys_of_dict(value)
        elif isinstance(value, list):
            shape[f"{key}_item_keys"] = sample_item_keys(value)

    if isinstance(preview_json.get("result"), dict):
        result = preview_json["result"]
        data = result.get("data")
        if isinstance(data, list):
            shape["result_data_item_keys"] = sample_item_keys(data)
        elif isinstance(data, dict):
            shape["result_data_keys"] = keys_of_dict(data)

    return shape


def classify_endpoint(host: str, path: str, rpc_methods: list[str]) -> list[str]:
    values = [host.lower(), path.lower(), *[method.lower() for method in rpc_methods]]
    joined = " ".join(values)
    families: list[str] = []

    def add(label: str) -> None:
        if label not in families:
            families.append(label)

    if "statistics" in joined or "getfullstatistics" in joined or "server-time" in joined:
        add("statistics")
    if "news" in joined or "digest" in joined or "video-materials" in joined:
        add("content")
    if "region" in joined or "district" in joined or "country" in joined or "locale" in joined or "currency" in joined:
        add("references")
    if "categories" in joined or "classifier" in joined or "catalog" in joined:
        add("catalog")
    if "announce-list" in joined or "online_shop_public" in joined or "offers" in joined:
        add("shop_or_offer_list")
    if "product-view" in joined or "get_items" in joined:
        add("item_detail")
    if "auction" in joined and ("active" in joined or "public/lots" in joined or "auction-view" in joined or "history" in joined):
        add("auction")
    if "tender" in joined or "active-lots" in joined or "ref_tender_public" in joined:
        add("tender")
    if "request_proposals" in joined or "offer-request" in joined:
        add("request_or_offer")
    if "master_agreement" in joined:
        add("master_agreement")
    if "contract" in joined or "completeddeals" in joined:
        add("contracts_or_deals")
    if "file" in joined or "download" in joined or path.lower().endswith(".pdf"):
        add("files")
    if "get_proc" in joined or "get_lots" in joined or "get_rights" in joined:
        add("procedure_detail")

    return families


def summarize_capture(path: Path) -> dict[str, Any]:
    rows = load_json(path)
    stem = safe_stem(path)
    per_endpoint: dict[str, dict[str, Any]] = {}
    hosts = Counter()
    statuses = Counter()
    rpc_methods = Counter()

    for row in rows:
        url = row.get("url") or ""
        parsed = urlparse(url)
        host = parsed.netloc
        endpoint = endpoint_key(row)
        hosts[host] += 1
        statuses[int(row.get("status") or 0)] += 1

        entry = per_endpoint.setdefault(
            endpoint,
            {
                "method": row.get("method") or "GET",
                "host": host,
                "path": parsed.path,
                "sample_urls": [],
                "statuses": Counter(),
                "content_types": Counter(),
                "resource_types": Counter(),
                "query_keys": set(),
                "rpc_methods": Counter(),
                "request_param_keys": set(),
                "response_shapes": [],
            },
        )

        entry["sample_urls"].append(url)
        entry["statuses"][int(row.get("status") or 0)] += 1
        entry["content_types"][row.get("content_type") or ""] += 1
        entry["resource_types"][row.get("resource_type") or ""] += 1
        entry["query_keys"].update(extract_query_keys(url))

        post_json = parse_post_json(row.get("post_data"))
        if isinstance(post_json, dict):
            method_name = str(post_json.get("method") or "").strip()
            if method_name:
                entry["rpc_methods"][method_name] += 1
                rpc_methods[method_name] += 1
            params = post_json.get("params")
            if isinstance(params, dict):
                entry["request_param_keys"].update(str(key) for key in params.keys())

        preview_json = parse_preview_json(row.get("response_preview"))
        shape = response_shape(preview_json)
        if shape:
            entry["response_shapes"].append(shape)

    endpoints: list[dict[str, Any]] = []
    public_families: list[str] = []
    auth_only_endpoints: list[str] = []

    for _, raw in sorted(per_endpoint.items(), key=lambda item: (item[1]["host"], item[1]["path"], item[1]["method"])):
        endpoint_rpc_methods = sorted(raw["rpc_methods"].keys())
        families = classify_endpoint(raw["host"], raw["path"], endpoint_rpc_methods)
        public_families.extend(families)

        shape_examples = raw["response_shapes"][:2]
        status_keys = sorted(raw["statuses"].keys())
        if status_keys and all(status in {401, 403} for status in status_keys):
            auth_only_endpoints.append(f"{raw['method']} {raw['host']}{raw['path']}")

        endpoints.append(
            {
                "method": raw["method"],
                "host": raw["host"],
                "path": raw["path"],
                "families": families,
                "sample_urls": unique_preserve(raw["sample_urls"])[:3],
                "statuses": dict(raw["statuses"]),
                "content_types": dict(raw["content_types"]),
                "resource_types": dict(raw["resource_types"]),
                "query_keys": sorted(raw["query_keys"]),
                "rpc_methods": endpoint_rpc_methods,
                "request_param_keys": sorted(raw["request_param_keys"]),
                "response_shapes": shape_examples,
            }
        )

    return {
        "capture_file": path.name,
        "capture_key": stem,
        "site_note": SITE_NOTES.get(stem),
        "request_count": len(rows),
        "hosts": dict(hosts),
        "statuses": dict(statuses),
        "public_families": sorted(set(public_families)),
        "rpc_methods": dict(rpc_methods),
        "auth_only_endpoints": auth_only_endpoints[:20],
        "endpoints": endpoints,
    }


def build_markdown(report: dict[str, Any]) -> str:
    lines: list[str] = []
    lines.append(f"# Network Capture Catalog ({report['generated_at']})")
    lines.append("")
    lines.append("This file is generated from `audit_output/*_network.json` captures.")
    lines.append("")

    for capture in report["captures"]:
        lines.append(f"## {capture['capture_file']}")
        lines.append("")
        lines.append(f"- Requests: `{capture['request_count']}`")
        lines.append(f"- Hosts: `{', '.join(sorted(capture['hosts'].keys()))}`")
        lines.append(f"- Public families: `{', '.join(capture['public_families']) or 'none detected'}`")
        if capture.get("site_note"):
            lines.append(f"- Note: {capture['site_note']}")
        if capture["auth_only_endpoints"]:
            lines.append(f"- Auth-only endpoints seen: `{len(capture['auth_only_endpoints'])}`")
        lines.append("")

        lines.append("| Method | Host | Path | Families | Statuses | RPC Methods |")
        lines.append("| --- | --- | --- | --- | --- | --- |")
        for endpoint in capture["endpoints"]:
            families = ", ".join(endpoint["families"]) or "-"
            statuses = ", ".join(f"{key}:{value}" for key, value in endpoint["statuses"].items()) or "-"
            rpc = ", ".join(endpoint["rpc_methods"]) or "-"
            lines.append(
                f"| {endpoint['method']} | {endpoint['host']} | `{endpoint['path']}` | {families} | {statuses} | {rpc} |"
            )
        lines.append("")

    return "\n".join(lines).strip() + "\n"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Summarize interactive network capture files.")
    parser.add_argument(
        "--input-dir",
        default=str(OUTPUT_DIR),
        help="Directory that contains *_network.json capture files.",
    )
    parser.add_argument(
        "--json-out",
        default=None,
        help="Optional JSON output path. Defaults to audit_output/network_capture_catalog_<date>.json",
    )
    parser.add_argument(
        "--md-out",
        default=None,
        help="Optional Markdown output path. Defaults to docs/network_capture_catalog_<date>.md",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_dir = Path(args.input_dir)
    date_tag = datetime.now().strftime("%Y-%m-%d")
    json_out = Path(args.json_out) if args.json_out else OUTPUT_DIR / f"network_capture_catalog_{date_tag}.json"
    md_out = Path(args.md_out) if args.md_out else DOCS_DIR / f"network_capture_catalog_{date_tag}.md"

    captures = [summarize_capture(path) for path in sorted(input_dir.glob("*_network.json"))]
    report = {
        "generated_at": now_iso(),
        "capture_count": len(captures),
        "captures": captures,
    }

    json_out.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    md_out.write_text(build_markdown(report), encoding="utf-8")

    print(json_out)
    print(md_out)


if __name__ == "__main__":
    main()
