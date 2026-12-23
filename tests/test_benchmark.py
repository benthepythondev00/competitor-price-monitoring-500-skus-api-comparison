from __future__ import annotations

import sys
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = REPO_DIR / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import benchmark  # noqa: E402
import content_lint  # noqa: E402


class DatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.data = benchmark.load_data()
        cls.tools = {p["id"]: p for p in cls.data["tools"]}

    def test_has_six_expected_tools(self) -> None:
        expected = {
            "pricesentry",
            "kwery",
            "apify-nexgendata-competitor-price-monitor",
            "apify-herazur-sku-price-stock-watch",
            "string",
            "octoparse-data-service",
        }
        self.assertEqual(set(self.tools), expected)

    def test_disclosure_and_verified_date(self) -> None:
        self.assertEqual(self.data["verified_date"], "2026-12-23")
        self.assertTrue(
            self.data["disclosure"].startswith(
                "Disclosure: I built and run PriceSentry by Listingrail"
            )
        )
        self.assertTrue(self.tools["pricesentry"]["is_ours"])
        self.assertEqual(
            sum(1 for t in self.data["tools"] if t.get("is_ours")), 1
        )

    def test_verified_prices_and_limits(self) -> None:
        ps = self.tools["pricesentry"]
        self.assertEqual(ps["monthly_usd"], 49.0)
        self.assertEqual(ps["annual_usd"], 490.0)
        self.assertEqual(ps["sku_limit"], 500)
        self.assertEqual(ps["checks_per_day_included"], 4)
        self.assertEqual(ps["api_surcharge_usd"], 0.0)
        self.assertTrue(ps["rest_api"])
        self.assertTrue(ps["mcp_server"])

        kw = self.tools["kwery"]
        self.assertEqual(kw["monthly_eur"], 79.0)
        self.assertEqual(kw["included_credits"], 17000)
        self.assertEqual(kw["free_credits"], 1000)
        self.assertEqual(kw["skus_per_credit"]["amazon"], 4)
        self.assertEqual(
            kw["skus_per_credit"]["walmart_ebay_google_shopping_aliexpress_rakuten"],
            2,
        )

        ng = self.tools["apify-nexgendata-competitor-price-monitor"]
        self.assertEqual(ng["price_per_observation_usd"], 0.025)
        hz = self.tools["apify-herazur-sku-price-stock-watch"]
        self.assertEqual(hz["price_per_row_usd"], 0.001)
        st = self.tools["string"]
        self.assertEqual(st["starter_monthly_usd"], 19.0)
        self.assertEqual(st["rates_per_1000_usd"]["standard_fetch"], 0.25)
        self.assertEqual(st["rates_per_1000_usd"]["premium_fetch"], 2.4)
        oc = self.tools["octoparse-data-service"]
        self.assertEqual(oc["managed_recurring_from_usd"], 599.0)
        self.assertEqual(oc["managed_project_from_usd"], 699.0)

    def test_cited_third_party_sources_match_brief(self) -> None:
        expected = {
            "https://apify.com/nexgendata/competitor-price-monitor",
            "https://webdatainsights.com/blogs/real-time-ecommerce-pricing-api/",
            "https://usestring.ai/use-cases/competitor-monitoring",
            "https://www.octoparse.com/data-service/competitor-price-monitoring",
            "https://apify.com/herazur/sku-price-stock-watch/api/openapi",
            "https://kwery.co/use-cases/competitor-price-monitoring",
        }
        self.assertEqual(set(self.data["cited_third_party_sources"]), expected)
        source_urls = {s["url"] for s in self.data["sources"]}
        self.assertTrue(expected.issubset(source_urls))

    def test_benchmark_500_skus_at_4_checks_per_day(self) -> None:
        result = benchmark.compute(self.data, sku_count=500, checks_per_day=4, days=30)
        self.assertEqual(result["assumptions"]["checks_per_month"], 60000)
        rows = {r["id"]: r for r in result["rows"]}
        self.assertEqual(rows["pricesentry"]["monthly_cost"], 49.0)
        self.assertEqual(rows["kwery"]["monthly_cost"], 79.0)
        self.assertEqual(rows["apify-nexgendata-competitor-price-monitor"]["monthly_cost"], 1500.0)
        self.assertEqual(rows["apify-herazur-sku-price-stock-watch"]["monthly_cost"], 60.0)
        self.assertEqual(rows["string"]["monthly_cost"], 19.0)
        self.assertEqual(rows["octoparse-data-service"]["monthly_cost"], 599.0)

        kw = {r["source_class"]: r for r in result["kwery_by_source"]}
        self.assertEqual(kw["amazon"]["credits"], 15000)
        self.assertEqual(kw["amazon"]["monthly_eur"], 79.0)
        self.assertEqual(
            kw["walmart_ebay_google_shopping_aliexpress_rakuten"]["credits"], 30000
        )
        self.assertEqual(
            kw["walmart_ebay_google_shopping_aliexpress_rakuten"]["monthly_eur"], 139.45
        )
        self.assertEqual(kw["other_sources"]["credits"], 60000)
        self.assertEqual(kw["other_sources"]["monthly_eur"], 278.95)

        cases = result["string_usage_cases"]
        self.assertEqual(cases["standard_fetch_usd"], 15.0)
        self.assertEqual(cases["premium_proxy_one_in_ten_usd"], 27.9)
        self.assertEqual(cases["premium_fetch_all_usd"], 144.0)
        self.assertEqual(cases["premium_browser_render_all_usd"], 288.0)

    def test_benchmark_500_skus_at_1_check_per_day(self) -> None:
        result = benchmark.compute(self.data, sku_count=500, checks_per_day=1, days=30)
        self.assertEqual(result["assumptions"]["checks_per_month"], 15000)
        rows = {r["id"]: r for r in result["rows"]}
        self.assertEqual(rows["apify-nexgendata-competitor-price-monitor"]["monthly_cost"], 375.0)
        self.assertEqual(rows["apify-herazur-sku-price-stock-watch"]["monthly_cost"], 15.0)
        self.assertEqual(rows["string"]["monthly_cost"], 19.0)
        self.assertEqual(result["string_usage_cases"]["standard_fetch_usd"], 3.75)
        for kw_row in result["kwery_by_source"]:
            self.assertLessEqual(kw_row["credits"], 17000)
            self.assertEqual(kw_row["monthly_eur"], 79.0)

    def test_sources_are_https_and_unique(self) -> None:
        urls = [s["url"] for s in self.data["sources"]]
        self.assertEqual(len(urls), len(set(urls)))
        for url in urls:
            self.assertTrue(url.startswith("https://"), url)


class ContentLintTests(unittest.TestCase):
    def test_readme_passes_content_lint(self) -> None:
        data = benchmark.load_data()
        readme = (REPO_DIR / "README.md").read_text(encoding="utf-8")
        log_text = (REPO_DIR / "docs" / "verification-log.md").read_text(encoding="utf-8")
        problems = content_lint.lint_readme(readme, data, log_text)
        self.assertEqual(problems, [])

    def test_readme_claims_match_benchmark_table(self) -> None:
        readme = (REPO_DIR / "README.md").read_text(encoding="utf-8")
        for phrase in (
            "$49/month for 500 SKUs",
            "60,000 checks per month",
            "EUR 139.45",
            "EUR 278.95",
            "$1,500/month",
            "$60/month at 4 checks per day",
            "$27.90/month",
            "From $599.00/month",
        ):
            self.assertIn(phrase, readme)


if __name__ == "__main__":
    unittest.main()
