# Verification log (December 23, 2026)

All checks were run from the engine VPS with Python urllib or curl using a normal browser user agent and the `X-IE-Probe: 1` header. Prices are in the currency shown on each vendor page. No currency conversion is applied.

## Live source checks

| Source | HTTP | Result | Notes |
| --- | ---: | --- | --- |
| https://pricesentry.listingrail.com/ | 200 | Live | Home page lists $49/month for 500 SKUs, 4 checks a day, REST and MCP API included, free 5-URL checker with no card and no login, and read-only monitoring |
| https://pricesentry.listingrail.com/pricing | 200 | Live | Starter $49/month for 500 billable SKUs, 4x/day checks, email, Slack and HMAC-signed webhooks, MAP flags, 90-day history, REST and MCP API included ($0 surcharge), 14-day no-card trial; annual $490/yr; Growth $129/month and Scale $249/month |
| https://pricesentry.listingrail.com/mcp | 200 | Live | JSON-RPC 2.0 over HTTP at https://pricesentry.listingrail.com/mcp/rpc; setup snippets and 5 MCP tools listed |
| https://pricesentry.listingrail.com/openapi.json | 200 | Live | Public REST endpoints, bearer or X-API-Key auth, plans, free check, items, observations, MAP exceptions, exports, deliveries and webhooks |
| https://pricesentry.listingrail.com/mcp/tools | 200 | Live | check_urls, list_tracked_items, get_price_history, list_map_exceptions, get_run_health |
| https://apify.com/nexgendata/competitor-price-monitor | 200 | Live | Pricing from $25.00 per 1,000 price observations; $0.025 per priced offer; $0.00005 actor start; 500 URLs once a day about $12.50/day; actor does not diff runs itself; row fields exclude stock state; 5 total users, 1 monthly active user, 0 reviews |
| https://apify.com/herazur/sku-price-stock-watch | 200 | Live | $1.00 per 1,000 offer rows; Shopify and WooCommerce only; snapshot or changes mode; changes mode charges only delivered rows; 1 total user, 0 monthly active users, 0 reviews, 19 total runs, created December 1, 2026 |
| https://apify.com/herazur/sku-price-stock-watch/api/openapi | 200 | Live | OpenAPI definition page for the herazur actor, cited in the brief |
| https://apify.com/pricing | 200 | Live | Free $0 with $5 monthly credits; Starter $19/month with $19 usage; Scale $199/month; Business $999/month |
| https://api.apify.com/v2/acts/nexgendata~competitor-price-monitor | 200 | Live | Latest pay-per-event config $0.025 per dataset item plus $0.00005 actor start; 305 total runs; 5 total users; last modified 2026-11-05 |
| https://api.apify.com/v2/acts/herazur~sku-price-stock-watch | 200 | Live | Pay-per-event $0.001 per offer row; 1 total user; 0 monthly active users; created 2026-12-01; last modified 2026-12-19 |
| https://kwery.co/use-cases/competitor-price-monitoring | 200 | Live | 27 marketplaces, plans from EUR 79/month, free tier with 1,000 one-time credits, API and signed webhook delivery |
| https://kwery.co/pricing | 200 | Live | Free tier 1,000 credits no card; Starter EUR 79/month with 17,000 credits; Growth S EUR 399/month with 100,000 credits; Growth M EUR 699/month with 200,000 credits; Growth L EUR 999/month with 400,000 credits; 20% off annual; overage EUR 4.65, 3.99, 3.50, 2.50 per 1,000 credits; Amazon 4 SKUs per credit, Walmart, eBay, Google Shopping, AliExpress and Rakuten 2, others 1 |
| https://kwery.co/api | 200 | Live | API workflow with catalog modeling, configurable frequency, /sessions jobs, cache and 27 marketplaces |
| https://kwery.co/developers/mcp | 200 | Live | Remote MCP endpoint at https://api.kwery.co/mcp; page showed 26 marketplaces at check time while pricing and API pages showed 27 |
| https://kwery.co/developers/webhooks | 200 | Live | Signed HMAC-SHA256 batch webhooks with per-job secret, timestamp and delivery ID |
| https://usestring.ai/use-cases/competitor-monitoring | 200 | Live | Price and stock as JSON; $5 free credit with work email; self-published 99.8% benchmark over 100 bot-protected sites; n8n workflow; 2,000 pages/day with 1 in 10 premium costs $27.90/month on Starter |
| https://usestring.ai/pricing | 200 | Live | Free $0 no card ($5 work email, $1 personal, up to 20,000 standard fetches once); Starter $19/month with about 76,000 standard fetches; Growth $99/month; Scale $499/month; Volume $999/month; Enterprise from $2,500/month; standard fetch $0.25 per 1,000, premium $2.40, standard browser render $1.20, premium browser render $4.80, search $1.20 |
| https://www.octoparse.com/data-service/competitor-price-monitoring | 200 | Live | Managed service; free scoped sample in 1 to 2 business days; hourly or daily refresh; 99.9% SLA-backed delivery (vendor claim); from $699/project or $599/month recurring; delivery to Snowflake, BigQuery, S3, REST API, webhook, database, CSV, JSON, Excel; 1M+ sites (vendor claim) |
| https://www.octoparse.com/pricing | 200 | Live | Self-serve plans: Free 2,000 rows/month; Basic $19/month with 10,000 rows/month; Standard from $69/month; Professional $249/month; separate from the managed data service |
| https://webdatainsights.com/blogs/real-time-ecommerce-pricing-api/ | 200 | Live | Blog guide updated June 6, 2026; custom quote form; no self-serve price listed |
| https://www.taylorstitch.com/products/jack-in-smoke-oxford-2601 | 200 | Live | Public Shopify product page used for the live PriceSentry free check test |

Source check result: 22 live, 0 bot-challenged, 0 failed.

## Live PriceSentry API check

Run on December 23, 2026 with `python3 scripts/check_pricesentry_api.py`:

- `GET /api/plans`: Starter 49 USD/month, 500 SKUs, 4 checks/day, API surcharge 0 USD, trial 14 days.
- `GET /mcp/tools`: 5 tools returned (`check_urls`, `list_tracked_items`, `get_price_history`, `list_map_exceptions`, `get_run_health`).
- `POST /api/check` with `{"urls": ["https://www.taylorstitch.com/products/jack-in-smoke-oxford-2601"]}`: HTTP 200, `ok: true`, `free_checker: true`, `billing_started: false`, `fetch_status: ok`, title `The Jack in Smoke Oxford`, matched SKU `2601JSMO36`, variant `XS - 36`, advertised price `128.0` USD, stock state `in_stock`, observed at `2026-12-23T00:36:56+00:00`.

## Cost calculation check

Run on December 23, 2026 with `python3 scripts/benchmark.py`:

- 500 SKUs x 4 checks/day x 30 days = 60,000 checks/month.
- PriceSentry Starter: $49.00.
- kwery: Amazon 15,000 credits = EUR 79.00; Walmart, eBay, Google Shopping, AliExpress or Rakuten 30,000 credits = EUR 139.45 on Starter with overage; other sources 60,000 credits = EUR 278.95 on Starter with overage.
- Apify NexGenData: 60,000 priced observations x $0.025 = $1,500.00 plus actor start fees and Apify plan.
- Apify herazur: 60,000 delivered rows x $0.001 = $60.00 in snapshot mode; lower in changes mode; Apify usage separate.
- String: 60,000 standard fetches = $15.00 usage inside the $19.00 Starter balance; 1 in 10 premium = $27.90 usage; all premium = $144.00 usage; all premium browser render = $288.00 usage.
- Octoparse managed service: from $599.00/month recurring, scoped quote.

## What was measured versus read from vendor pages

- Measured directly: PriceSentry public plans, MCP tool list and one live free-check response; HTTP status of all 22 source URLs.
- Read from live vendor pages: all prices, plan limits, feature lists, credit weights, request rates, usage notes and vendor claims.
- Not purchased or opened: paid plans from PriceSentry, kwery, String, Apify, Octoparse or WebDataInsights. No paid review or trial copy was used.

## Known page issues and conflicts found during verification

- kwery pricing and API pages list 27 sources, while the kwery MCP page showed 26 marketplaces on December 23, 2026. The guide notes this mismatch.
- String's 99.8% success figure and Octoparse's 99.9% delivery and 1M+ sites figures are vendor-published claims and are labeled as such.
- Apify's NexGenData actor page says the actor description supports MAP-compliance checks, but its row fields do not include stock status and the FAQ says it does not diff runs itself. The guide states those limits.
- The herazur actor is very new (created December 1, 2026) and had 1 total user and 0 monthly active users at check time. The guide labels its small track record.
- WebDataInsights publishes a guide and custom quote form with no self-serve price, so it is listed as a background source instead of a priced tool.
