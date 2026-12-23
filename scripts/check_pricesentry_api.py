#!/usr/bin/env python3
"""Call the live PriceSentry free checker, plans endpoint and MCP tools endpoint.

This uses only the public no-card endpoints, so no API key is needed.
"""

from __future__ import annotations

import argparse
import json
import urllib.request
from pathlib import Path

USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/122.0 Safari/537.36"
)
BASE_URL = "https://pricesentry.listingrail.com"
DEFAULT_PRODUCT_URL = "https://www.taylorstitch.com/products/jack-in-smoke-oxford-2601"


def get_json(url: str, timeout: float = 20.0, payload: dict | None = None) -> dict:
    data = None
    headers = {"User-Agent": USER_AGENT, "X-IE-Probe": "1"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, data=data, headers=headers)
    with urllib.request.urlopen(request, timeout=timeout) as response:
        return json.loads(response.read().decode("utf-8"))


def run(product_url: str, timeout: float = 20.0) -> dict:
    plans = get_json(f"{BASE_URL}/api/plans", timeout=timeout)
    tools = get_json(f"{BASE_URL}/mcp/tools", timeout=timeout)
    if not tools.get("tools"):
        tools = get_json(f"{BASE_URL}/mcp/tools", timeout=timeout)
    check = get_json(
        f"{BASE_URL}/api/check",
        timeout=timeout,
        payload={"urls": [product_url]},
    )
    return {"plans": plans, "tools": tools, "check": check}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--url", default=DEFAULT_PRODUCT_URL)
    parser.add_argument("--timeout", type=float, default=20.0)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    result = run(args.url, timeout=args.timeout)
    plans = result["plans"].get("plans", [])
    starter = next((p for p in plans if p.get("slug") == "starter"), None)
    tools = result["tools"].get("tools", [])
    check = result["check"]
    rows = check.get("results", [])
    first = rows[0] if rows else {}
    ok = bool(
        check.get("ok")
        and check.get("free_checker")
        and check.get("billing_started") is False
        and first.get("fetch_status") == "ok"
        and first.get("advertised_price") is not None
        and starter is not None
        and len(tools) == 5
    )
    summary = {
        "ok": ok,
        "starter_plan": {
            "slug": starter.get("slug") if starter else None,
            "monthly_usd": starter.get("monthly_usd") if starter else None,
            "sku_limit": starter.get("sku_limit") if starter else None,
            "checks_per_day": starter.get("checks_per_day") if starter else None,
            "api_surcharge_usd": starter.get("api_surcharge_usd") if starter else None,
            "trial_days": starter.get("trial_days") if starter else None,
        },
        "mcp_tools": [t.get("name") for t in tools],
        "free_check": {
            "http_ok": first.get("fetch_status"),
            "title": first.get("title"),
            "matched_sku": first.get("matched_sku"),
            "matched_variant_title": first.get("matched_variant_title"),
            "advertised_price": first.get("advertised_price"),
            "currency": first.get("currency"),
            "stock_state": first.get("stock_state"),
            "observed_at": first.get("observed_at"),
        },
    }
    if args.json:
        print(json.dumps(summary, indent=2))
    else:
        print(f"PriceSentry API check: {'PASS' if ok else 'FAIL'}")
        print(f"Starter plan: {starter.get('monthly_usd') if starter else None} USD, {starter.get('sku_limit') if starter else None} SKUs, {starter.get('checks_per_day') if starter else None} checks/day")
        print(f"MCP tools: {', '.join(summary['mcp_tools'])}")
        print(
            "Free check row: "
            f"{first.get('title')} | SKU {first.get('matched_sku')} | "
            f"{first.get('advertised_price')} {first.get('currency')} | "
            f"{first.get('stock_state')} | {first.get('observed_at')}"
        )
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
