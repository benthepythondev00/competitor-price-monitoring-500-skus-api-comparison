#!/usr/bin/env python3
"""Cost and capability benchmark for monitoring 500 competitor SKUs with API access.

Uses only the Python standard library. Reads ../data/competitor_price_monitoring_500_skus_2026.json.
All rates come from the data file, which was filled from live vendor pages on 2026-12-23.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR.parent / "data" / "competitor_price_monitoring_500_skus_2026.json"


def load_data(path: Path = DATA_PATH) -> dict:
    with path.open(encoding="utf-8") as fh:
        return json.load(fh)


def checks_per_month(data: dict, sku_count: int, checks_per_day: int, days: int) -> int:
    return sku_count * checks_per_day * days


def money(value: float) -> str:
    return f"${value:,.2f}"


def eur(value: float) -> str:
    return f"EUR {value:,.2f}"


def unit_price(value: float) -> str:
    if value < 1:
        return f"${f'{value:.4f}'.rstrip('0').rstrip('.')}"
    return money(value)


def kwery_credits(tool: dict, checks: int, source_class: str) -> int:
    weight = tool["skus_per_credit"][source_class]
    return (checks + weight - 1) // weight


def kwery_cost(tool: dict, credits: int) -> tuple[str, float, int]:
    """Return the cheapest self-serve monthly option and any overage credits."""
    best: tuple[str, float, int] | None = None
    for plan in tool["plans"]:
        included = int(plan["included_credits"])
        overage = max(0, credits - included)
        cost = float(plan["monthly_eur"]) + overage / 1000.0 * float(plan["overage_eur_per_1000"])
        candidate = (plan["name"], round(cost, 2), overage)
        if best is None or candidate[1] < best[1]:
            best = candidate
    assert best is not None
    return best


def string_usage(tool: dict, checks: int, request_type: str) -> float:
    rate = float(tool["rates_per_1000_usd"][request_type])
    return checks / 1000.0 * rate


def compute(data: dict, sku_count: int | None = None, checks_per_day: int | None = None, days: int | None = None) -> dict:
    assumptions = data["benchmark_assumptions"]
    skus = int(sku_count if sku_count is not None else assumptions["sku_count"])
    per_day = int(checks_per_day if checks_per_day is not None else assumptions["checks_per_day"])
    month_days = int(days if days is not None else assumptions["days_per_month"])
    checks = checks_per_month(data, skus, per_day, month_days)
    tools = {t["id"]: t for t in data["tools"]}
    rows: list[dict] = []

    ps = tools["pricesentry"]
    ps_cost = float(ps["monthly_usd"]) if skus <= int(ps["sku_limit"]) and per_day <= int(ps["checks_per_day_included"]) else None
    rows.append(
        {
            "id": "pricesentry",
            "name": ps["name"],
            "is_ours": True,
            "currency": "USD",
            "monthly_cost": ps_cost,
            "display": money(ps_cost) if ps_cost is not None else "Above Starter SKU or check limit",
            "detail": f"Starter flat plan, {ps['sku_limit']} SKUs, {ps['checks_per_day_included']} checks/day, REST + MCP included",
        }
    )

    kw = tools["kwery"]
    kw_rows = []
    for source_class, label in (
        ("amazon", "Amazon"),
        ("walmart_ebay_google_shopping_aliexpress_rakuten", "Walmart, eBay, Google Shopping, AliExpress or Rakuten"),
        ("other_sources", "Other kwery sources"),
    ):
        credits = kwery_credits(kw, checks, source_class)
        plan_name, cost, overage = kwery_cost(kw, credits)
        kw_rows.append(
            {
                "source_class": source_class,
                "label": label,
                "credits": credits,
                "plan": plan_name,
                "overage_credits": overage,
                "monthly_eur": cost,
                "display": eur(cost),
            }
        )
    amazon = next(r for r in kw_rows if r["source_class"] == "amazon")
    rows.append(
        {
            "id": "kwery",
            "name": kw["name"],
            "is_ours": False,
            "currency": "EUR",
            "monthly_cost": amazon["monthly_eur"],
            "display": (
                f"{amazon['display']} on Amazon; "
                f"{next(r for r in kw_rows if r['source_class'] == 'walmart_ebay_google_shopping_aliexpress_rakuten')['display']} "
                "on Walmart, eBay, Google Shopping, AliExpress or Rakuten; "
                f"{next(r for r in kw_rows if r['source_class'] == 'other_sources')['display']} on other sources"
            ),
            "detail": (
                "Credit estimate by source class is shown below; "
                f"Starter included {kw['included_credits']:,} credits and "
                f"EUR {kw['overage_eur_per_1000']:.2f} per 1,000 extra credits"
            ),
        }
    )

    ng = tools["apify-nexgendata-competitor-price-monitor"]
    ng_cost = checks * float(ng["price_per_observation_usd"])
    rows.append(
        {
            "id": ng["id"],
            "name": ng["name"],
            "is_ours": False,
            "currency": "USD",
            "monthly_cost": round(ng_cost, 2),
            "display": money(ng_cost),
            "detail": f"{checks:,} priced observations at {unit_price(ng['price_per_observation_usd'])} each; actor start fees are cents; Apify plan is separate",
        }
    )

    hz = tools["apify-herazur-sku-price-stock-watch"]
    hz_cost = checks * float(hz["price_per_row_usd"])
    rows.append(
        {
            "id": hz["id"],
            "name": hz["name"],
            "is_ours": False,
            "currency": "USD",
            "monthly_cost": round(hz_cost, 2),
            "display": f"{money(hz_cost)} snapshot mode; lower in changes mode",
            "detail": f"{checks:,} delivered rows at {unit_price(hz['price_per_row_usd'])} each; changes mode bills only delivered rows; Apify platform usage is separate; Shopify and WooCommerce only",
        }
    )

    st = tools["string"]
    std = string_usage(st, checks, "standard_fetch")
    prem10 = 0.9 * std + 0.1 * string_usage(st, checks, "premium_fetch")
    premall = string_usage(st, checks, "premium_fetch")
    browser_std = string_usage(st, checks, "standard_browser_render")
    browser_prem = string_usage(st, checks, "premium_browser_render")
    rows.append(
        {
            "id": "string",
            "name": st["name"],
            "is_ours": False,
            "currency": "USD",
            "monthly_cost": round(max(std, float(st["starter_monthly_usd"])), 2),
            "display": f"{money(max(std, float(st['starter_monthly_usd'])))} Starter for all standard fetches ({money(std)} usage); {money(prem10)} usage with 1 in 10 on premium proxy; {money(premall)} usage if all premium; {money(browser_prem)} if all premium browser render",
            "detail": f"Starter fee {money(st['starter_monthly_usd'])} goes to usage balance; unused credit rolls over; free $5 work-email credit",
        }
    )

    oc = tools["octoparse-data-service"]
    rows.append(
        {
            "id": oc["id"],
            "name": oc["name"],
            "is_ours": False,
            "currency": "USD",
            "monthly_cost": float(oc["managed_recurring_from_usd"]),
            "display": f"From {money(oc['managed_recurring_from_usd'])}/month scoped quote",
            "detail": f"Managed data service starts at {money(oc['managed_project_from_usd'])} per project or {money(oc['managed_recurring_from_usd'])} per month recurring; free sample in 1 to 2 business days; hourly or daily refresh; self-serve Octoparse plans start at {money(oc['self_serve_basic_from_usd'])}/month separately",
        }
    )

    cited = data.get("cited_third_party_sources", [])
    return {
        "verified_date": data["verified_date"],
        "assumptions": {
            "sku_count": skus,
            "checks_per_day": per_day,
            "days_per_month": month_days,
            "checks_per_month": checks,
        },
        "rows": rows,
        "kwery_by_source": kw_rows,
        "string_usage_cases": {
            "standard_fetch_usd": round(std, 2),
            "premium_proxy_one_in_ten_usd": round(prem10, 2),
            "premium_fetch_all_usd": round(premall, 2),
            "standard_browser_render_all_usd": round(browser_std, 2),
            "premium_browser_render_all_usd": round(browser_prem, 2),
        },
        "cited_third_party_source_count": len(cited),
    }


def render_markdown(result: dict, data: dict) -> str:
    a = result["assumptions"]
    lines = [
        f"Cost benchmark for {a['sku_count']} SKUs at {a['checks_per_day']} checks per day for {a['days_per_month']} days ({a['checks_per_month']:,} checks per month). Verified {result['verified_date']}.",
        "",
        "| Tool | Estimated cost at 4 checks/day | Notes |",
        "| --- | ---: | --- |",
    ]
    for row in result["rows"]:
        lines.append(f"| {row['name']} | {row['display']} | {row['detail']} |")
    lines.extend(
        [
            "",
            "kwery credit estimate by source class:",
            "",
            "| Source class | Credits needed | Plan | Overage credits | Monthly cost |",
            "| --- | ---: | --- | ---: | ---: |",
        ]
    )
    for r in result["kwery_by_source"]:
        lines.append(
            f"| {r['label']} | {r['credits']:,} | {r['plan']} | {r['overage_credits']:,} | {r['display']} |"
        )
    lines.extend(
        [
            "",
            f"Sources in dataset: {len(data['sources'])}. Cited third-party sources: {result['cited_third_party_source_count']}.",
        ]
    )
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DATA_PATH)
    parser.add_argument("--skus", type=int, default=None)
    parser.add_argument("--checks-per-day", type=int, default=None)
    parser.add_argument("--days", type=int, default=None)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()

    data = load_data(args.data)
    result = compute(data, args.skus, args.checks_per_day, args.days)
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(render_markdown(result, data))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
