# Monitor Competitor Prices for 500 SKUs With REST API Access (2026 Comparison)

**Disclosure: I built and run PriceSentry by Listingrail, one of the tools compared in this guide.** I sell it at [https://pricesentry.listingrail.com](https://pricesentry.listingrail.com) for $49/month for 500 SKUs, with REST and MCP API included. I wrote this comparison to show where it fits and where another tool fits better. Competitors are listed and recommended ahead of PriceSentry wherever their model suits the job better.

**Author:** Ben (`benthepythondev`) | **Last verified:** December 23, 2026 | **Reproducible scripts:** [`scripts/`](scripts/) | **Dataset:** [`data/competitor_price_monitoring_500_skus_2026.json`](data/competitor_price_monitoring_500_skus_2026.json) | **Verification log:** [`docs/verification-log.md`](docs/verification-log.md)

## Quick answer

To monitor 500 competitor SKUs with REST API access, choose the model that matches where your SKUs are sold and how often you need checks. Four checks per day for 500 SKUs is 60,000 checks per month (500 x 4 x 30).

- **Flat monthly plan with scheduled checks, alerts and API included:** [PriceSentry by Listingrail](https://pricesentry.listingrail.com/pricing) (ours) Starter is $49/month for 500 SKUs, 4 checks per day, email, Slack and HMAC-signed webhook alerts, MAP price-floor exception flags, and REST plus MCP API access at $0 surcharge. Annual prepay is $490/year. Test your URLs with the free 5-URL checker at [https://pricesentry.listingrail.com](https://pricesentry.listingrail.com) and read the API setup at [https://pricesentry.listingrail.com/mcp](https://pricesentry.listingrail.com/mcp) before paying.
- **Marketplace data by GTIN across 27 sources:** [kwery](https://kwery.co/pricing) has a free tier of 1,000 one-time credits (no card) and Starter at EUR 79/month with 17,000 credits. At 4 checks per day, 500 Amazon SKUs use 15,000 credits and fit Starter. Walmart, eBay, Google Shopping, AliExpress or Rakuten SKUs use 30,000 credits, which costs EUR 139.45/month on Starter with overage, or you can choose Growth S at EUR 399/month. Other sources use 60,000 credits and cost EUR 278.95/month on Starter with overage.
- **Hard-to-scrape retail pages when you own the pipeline:** [String](https://usestring.ai/pricing) Starter is $19/month and puts the fee toward a usage balance (standard fetches cost $0.25 per 1,000). 60,000 standard fetches cost $15 in usage. With 1 in 10 requests on the premium proxy, the usage estimate is $27.90/month. You build scheduling, price diffing and alerts.
- **Pay per result on Apify:** [Competitor Price Monitoring by NexGenData](https://apify.com/nexgendata/competitor-price-monitor) costs $0.025 per priced offer ($25 per 1,000). One daily check of 500 URLs is about $375/month; 4 checks per day is $1,500/month. [Competitor Price and Stock Monitor by SKU](https://apify.com/herazur/sku-price-stock-watch) costs $1 per 1,000 delivered rows for Shopify and WooCommerce only: $60/month at 4 checks per day in snapshot mode, and less in changes mode because only delivered rows are billed.
- **Managed enterprise feeds into your warehouse:** [Octoparse E-commerce Price Intelligence Data Feeds](https://www.octoparse.com/data-service/competitor-price-monitoring) starts at $599/month recurring (or $699 per project) with a free scoped sample in 1 to 2 business days and hourly or daily refresh.

## 500 SKU cost benchmark at a glance

Prices and features below were read from live vendor pages on December 23, 2026. Prices are in USD unless marked EUR. No currency conversion is applied.

| Tool | Pricing model | Cost for 500 SKUs at 4 checks/day | REST API | MCP | Scheduled checks included | Built-in alerts | Best fit |
| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |
| [PriceSentry by Listingrail](https://pricesentry.listingrail.com/pricing) (ours) | Flat monthly SKU tier | $49.00/month (Starter) | Yes | Yes | Yes, 4/day | Yes | Flat 500 SKU plan with alerts, MAP flags, REST and MCP included |
| [kwery](https://kwery.co/pricing) | Monthly credits | EUR 79.00 to EUR 278.95/month depending on source | Yes | Yes | Yes, frequency set in API jobs | No, build on API or webhooks | GTIN-based marketplace and comparison-site data at scale |
| [String](https://usestring.ai/pricing) | Usage balance | $19.00 Starter (uses $15.00 for 60,000 standard fetches); up to $288.00 usage for premium browser renders | Yes | Yes | No, you schedule | No, build on API or n8n | Bot-protected retail sites when you have engineering capacity |
| [Apify: NexGenData Competitor Price Monitoring](https://apify.com/nexgendata/competitor-price-monitor) | Pay per priced offer | $1,500.00/month (60,000 observations at $0.025) | Yes | Yes (Apify MCP) | No, you schedule runs | No, use Apify webhooks and your own diff | Pay-per-result Amazon and Bing Shopping lookups or low-frequency URL checks |
| [Apify: herazur Competitor Price and Stock Monitor by SKU](https://apify.com/herazur/sku-price-stock-watch) | Pay per delivered row | $60.00/month snapshot mode; lower in changes mode | Yes | Yes (Apify MCP) | No, you schedule tasks | No, use Apify webhooks and your own alerts | Shopify and WooCommerce catalogs already managed in Apify |
| [Octoparse Data Service](https://www.octoparse.com/data-service/competitor-price-monitoring) | Managed service | From $599.00/month (scoped quote) | Yes, delivery API | Platform MCP, separate | Yes, hourly or daily | Delivery to your stack | Enterprise teams that want managed matching and warehouse feeds |

## Cost at 4 checks per day

The benchmark assumes 500 SKUs checked 4 times per day for 30 days, which is 60,000 checks per month. The table uses the prices and limits published on each vendor page on December 23, 2026.

| Tool | Calculation at 60,000 checks/month | Estimated monthly cost |
| --- | --- | ---: |
| PriceSentry Starter | Flat plan covers 500 SKUs and 4 checks/day; REST and MCP included at $0 surcharge | $49.00 |
| kwery, Amazon source | 4 SKUs per credit, so 60,000 checks need 15,000 credits, within Starter's 17,000 credits | EUR 79.00 |
| kwery, Walmart, eBay, Google Shopping, AliExpress or Rakuten | 2 SKUs per credit, so 60,000 checks need 30,000 credits: Starter EUR 79 plus 13,000 extra credits at EUR 4.65 per 1,000, or Growth S at EUR 399 | EUR 139.45 with overage (or EUR 399.00 on Growth S) |
| kwery, other sources | 1 SKU per credit, so 60,000 checks need 60,000 credits: Starter EUR 79 plus 43,000 extra credits at EUR 4.65 per 1,000, or Growth S at EUR 399 | EUR 278.95 with overage (or EUR 399.00 on Growth S) |
| String, all standard fetches | 60,000 fetches x $0.25 per 1,000 = $15.00 usage, covered by the $19 Starter balance | $19.00 Starter fee, $15.00 usage, $4.00 rolls over |
| String, 1 in 10 requests on premium proxy | 54,000 standard fetches ($13.50) + 6,000 premium fetches ($14.40) | $27.90 usage (paid from prepaid balance and top-ups) |
| String, all premium proxy fetches | 60,000 x $2.40 per 1,000 | $144.00 usage |
| String, all premium browser renders | 60,000 x $4.80 per 1,000 | $288.00 usage |
| Apify NexGenData actor | 60,000 priced observations x $0.025, plus actor start fees of about $0.01 for 120 runs; Apify plan is separate | $1,500.00 plus Apify plan |
| Apify herazur actor | 60,000 delivered rows x $0.001 in snapshot mode; changes mode bills only delivered rows; Apify platform usage is separate | Up to $60.00 plus Apify usage |
| Octoparse managed data service | Starts at $599/month recurring; scoped quote depends on sources, SKU volume, matching and cadence | From $599.00 |

If you only check each SKU once per day (15,000 checks per month), the estimated costs are: PriceSentry $49, kwery EUR 79 on any source that fits 17,000 credits, String $3.75 standard usage inside the $19 Starter balance, Apify NexGenData $375 plus Apify plan, Apify herazur $15 snapshot mode plus Apify usage, and Octoparse from $599/month.

## Detailed tool breakdowns

### 1. PriceSentry by Listingrail (ours)

- **Live price verified:** Starter is $49/month for 500 billable SKUs or tracked variants, with 4 scheduled checks per day, email, Slack and HMAC-signed webhook alerts, MAP price-floor exception flags for human review, 90-day price and stock history, CSV, Sheets and JSON export with replay of failed deliveries, and REST plus MCP API access included at $0 surcharge ([pricing page](https://pricesentry.listingrail.com/pricing)). Annual prepay is $490/year for 12 months (2 months free). Growth is $129/month for 2,500 SKUs and Scale is $249/month for 10,000 SKUs. Every plan includes a 14-day no-card trial and explicit checkout.
- **API verified:** The [MCP and API page](https://pricesentry.listingrail.com/mcp) documents JSON-RPC 2.0 over HTTP at `https://pricesentry.listingrail.com/mcp/rpc` with 5 tools: `check_urls`, `list_tracked_items`, `get_price_history`, `list_map_exceptions` and `get_run_health`. The public [OpenAPI document](https://pricesentry.listingrail.com/openapi.json) lists REST endpoints for items, observations, MAP exceptions, runs, exports, alerts, deliveries and webhooks, with bearer or `X-API-Key` authentication.
- **Free checker verified:** We posted a public product URL to `https://pricesentry.listingrail.com/api/check` on December 23, 2026 and received HTTP 200 with `fetch_status` set to `ok`, matched SKU `2601JSMO36`, variant `XS - 36`, advertised price `128.0 USD` and stock state `in_stock`. The checker accepts up to 5 public URLs with no card and no login.
- **When to buy it:** You want a flat bill for exactly 500 SKUs, scheduled checks 4 times a day, built-in email, Slack and signed webhook alerts, MAP exception flags that stay read-only, and REST plus MCP access without paying an API surcharge.
- **When to skip it:** You need hourly or real-time checks, GTIN-based search across many marketplaces, managed warehouse feeds with an SLA, automatic repricing, or you already run a large Apify workflow. PriceSentry is new and its public track record is short, so test your target URLs with the free checker first. It only sees pages it can fetch and parse, and it never changes merchant prices or stock.
- **Sources:** [https://pricesentry.listingrail.com/](https://pricesentry.listingrail.com/), [https://pricesentry.listingrail.com/pricing](https://pricesentry.listingrail.com/pricing), [https://pricesentry.listingrail.com/mcp](https://pricesentry.listingrail.com/mcp), [https://pricesentry.listingrail.com/openapi.json](https://pricesentry.listingrail.com/openapi.json).

### 2. kwery

- **Live prices verified:** Free tier includes 1,000 credits with no credit card, credits do not expire, and all 27 sources are included ([pricing page](https://kwery.co/pricing)). Starter is EUR 79/month with 17,000 credits. Growth S is EUR 399/month with 100,000 credits, Growth M is EUR 699/month with 200,000 credits, and Growth L is EUR 999/month with 400,000 credits. Annual billing saves 20%. Overage rates are EUR 4.65, 3.99, 3.50 and 2.50 per 1,000 credits from Starter through Growth L.
- **Credit weights verified:** One credit resolves one SKU on most sources, four SKUs on Amazon, two on Walmart, eBay, Google Shopping, AliExpress and Rakuten, and one on other sources. Cache hits and failed lookups cost 0 credits. The pricing page and API page list 27 sources; the [MCP page](https://kwery.co/developers/mcp) showed 26 at check time.
- **What you get:** GTIN, EAN, ASIN, product ID or URL lookups with normalized price, offers, buy-box owner, seller count, promotions and stock status. Single lookups can return synchronously with `wait`; batches run as jobs and deliver signed HMAC-SHA256 webhooks with per-job secrets, timestamps and delivery IDs. The remote MCP endpoint is `https://api.kwery.co/mcp`.
- **When to buy it:** Your 500 SKUs are sold on Amazon, Walmart, eBay, Google Shopping or the other supported marketplace and comparison sources, and you want a normalized API with configurable check frequency and webhooks rather than a closed dashboard. At 4 checks per day, 500 Amazon SKUs fit Starter's 17,000 credits.
- **When to skip it:** Your SKUs live on independent DTC sites or niche stores outside its 27-source library, or you want email, Slack and webhook alerting plus a MAP review queue included without building the alerting layer yourself. kwery's page describes feeding your repricer, alerting or BI stack; it is priced in EUR, so check your currency and card fees.
- **Sources:** [https://kwery.co/use-cases/competitor-price-monitoring](https://kwery.co/use-cases/competitor-price-monitoring), [https://kwery.co/pricing](https://kwery.co/pricing), [https://kwery.co/api](https://kwery.co/api), [https://kwery.co/developers/mcp](https://kwery.co/developers/mcp), [https://kwery.co/developers/webhooks](https://kwery.co/developers/webhooks).

### 3. String Web Access API

- **Live prices verified:** Free is $0 with no card and includes $5 of credit with a work email ($1 with a personal email), covering up to 20,000 standard fetches once ([pricing page](https://usestring.ai/pricing)). Starter is $19/month, Growth $99/month, Scale $499/month, Volume $999/month, and Enterprise from $2,500/month. Included usage on Starter is shown as about 76,000 standard fetches, and the monthly fee is added to your balance in full. Unused credit rolls over on paid plans. Rates per 1,000 successful requests: standard fetch $0.25, premium fetch $2.40, standard browser render $1.20, premium browser render $4.80 and search $1.20.
- **What it does:** Returns a product page or just its price and stock as JSON from public retail sites, including sites that block scrapers. The [use case page](https://usestring.ai/use-cases/competitor-monitoring) gives an n8n workflow where you schedule fetches, compare old and new values, write values back to a sheet and send Slack or email alerts. It also links an MCP remote server at [https://docs.usestring.ai/mcp/remote](https://docs.usestring.ai/mcp/remote).
- **Vendor claim, not independently verified:** String's own benchmark page claims 99.8% success across 100 bot-protected sites in a November 20, 2026 run. We did not rerun that benchmark.
- **When to buy it:** Your competitors are heavily bot-protected retail sites such as Amazon, Walmart or Best Buy, you have engineering capacity to run scheduling, diffing, alerting and MAP logic, and usage-based pricing works for your volume. At 60,000 standard fetches per month, usage is $15, covered by the $19 Starter balance.
- **When to skip it:** You want a ready-made 500-SKU monitor with built-in alerts, history and MAP flags, or you cannot manage prepaid balance top-ups when premium proxies or browser renders are needed for many requests. All premium proxy fetches for 60,000 checks cost $144 in usage; all premium browser renders cost $288.
- **Sources:** [https://usestring.ai/use-cases/competitor-monitoring](https://usestring.ai/use-cases/competitor-monitoring), [https://usestring.ai/pricing](https://usestring.ai/pricing).

### 4. Competitor Price Monitoring by NexGenData (Apify)

- **Live prices verified:** Pricing starts at $25.00 per 1,000 price observations on the [actor page](https://apify.com/nexgendata/competitor-price-monitor). Pay-per-event details on the page list $0.025 per priced offer in the dataset and $0.00005 for the actor start event. Unpriced pages are not billed. There is no subscription, SKU cap or seat licence. The actor page example says checking 500 product URLs once a day costs about $12.50/day when every page shows a price, or about $375 for a 30-day month. At 4 checks per day, 60,000 priced observations cost $1,500/month, plus small actor start fees and any separate Apify plan.
- **What it does:** Searches Amazon and Bing Shopping by product name, or loads specific retailer product URLs in a real browser and reads the price off the page. Each row includes product name, price, original price, store, domain, URL, ASIN, rating, review count, sponsored flag, source and query. A run summary is written to the `OUTPUT` record with counts, lowest and highest price, average price and per-source status.
- **Honest limits:** The actor page FAQ says it does not diff against the previous run inside the actor. You schedule runs on Apify, store datasets and compare rows by URL or ASIN yourself. Slack requires Apify's webhook integration and your own incoming webhook. The listed row fields do not include stock status. The actor page shows 5 total users, 1 monthly active user and a 0.0 rating with 0 reviews, and the Apify API shows 305 total runs and last modification on November 5, 2026, so it has a small track record.
- **When to buy it:** You already use Apify or want pay-per-result checks with no monthly SKU contract, especially Amazon and Bing Shopping offer lookups by product name or low-frequency URL checks.
- **When to skip it:** You need 4 checks per day for 500 SKUs on a predictable budget, built-in stock-out and MAP alerts, or a hosted dashboard. At 4 checks per day, per-offer billing is much higher than a flat 500-SKU plan.
- **Sources:** [https://apify.com/nexgendata/competitor-price-monitor](https://apify.com/nexgendata/competitor-price-monitor), [https://apify.com/pricing](https://apify.com/pricing), [https://api.apify.com/v2/acts/nexgendata~competitor-price-monitor](https://api.apify.com/v2/acts/nexgendata~competitor-price-monitor).

### 5. Competitor Price and Stock Monitor by SKU (herazur on Apify)

- **Live prices verified:** The [actor page](https://apify.com/herazur/sku-price-stock-watch) and [Apify API metadata](https://api.apify.com/v2/acts/herazur~sku-price-stock-watch) list $1.00 per 1,000 offer rows, or $0.001 per delivered row, with Apify platform usage billed separately. A changes run with zero deliveries has no row charge. At 4 checks per day in snapshot mode, 60,000 delivered rows cost $60/month. In changes mode you pay only for rows that report a change, so the row charge can be much lower when prices and stock are stable.
- **What it does:** Maps up to 100 internal SKUs to specific competitor products and variants on Shopify or WooCommerce. It uses the public Shopify Ajax Product API and WooCommerce Store API. Snapshot mode exports current prices and stock. Changes mode compares against a saved Monitor ID and returns price increases and decreases, stock transitions, reference price changes, currency changes and SKU changes, with previous values and timestamps. Output follows the `herazur.offer-check.v1` contract.
- **Honest limits:** It only covers Shopify and WooCommerce public endpoints, not arbitrary retailer pages. It does not include built-in email or Slack alerts; you schedule it as an Apify task and send changes to Make, n8n, a webhook or your pipeline. Apify platform usage is extra. The actor is new: the page and API on December 23, 2026 showed 1 total user, 0 monthly active users, 0 reviews, 19 total runs, created December 1, 2026 and last modified December 19, 2026.
- **When to buy it:** Your competitors run on Shopify or WooCommerce, you already manage tasks in Apify, and you want a low per-row rate with an optional changes-only billing mode.
- **When to skip it:** Your competitor sites use other platforms, you need a long operating history, or you want built-in alerts and a MAP review workflow without assembling them yourself.
- **Sources:** [https://apify.com/herazur/sku-price-stock-watch](https://apify.com/herazur/sku-price-stock-watch), [https://apify.com/herazur/sku-price-stock-watch/api/openapi](https://apify.com/herazur/sku-price-stock-watch/api/openapi), [https://api.apify.com/v2/acts/herazur~sku-price-stock-watch](https://api.apify.com/v2/acts/herazur~sku-price-stock-watch).

### 6. Octoparse E-commerce Price Intelligence Data Feeds

- **Live prices verified:** The [managed data service page](https://www.octoparse.com/data-service/competitor-price-monitoring) lists a free scoped sample in 1 to 2 business days, hourly or daily refresh, 99.9% SLA-backed delivery as a vendor claim, and pricing from $699/project for one-time benchmarking or $599/month recurring. It says pricing scales with source count, SKU volume, matching complexity and refresh cadence. The [Octoparse pricing page](https://www.octoparse.com/pricing) lists separate self-serve plans: Free with 2,000 rows/month, Basic at $19/month with 10,000 rows/month, Standard from $69/month and Professional at $249/month.
- **What you get:** A done-for-you feed with price, stock, seller, promotion and variant fields, product matching, normalization, QA and scheduled delivery to Snowflake, BigQuery, AWS S3, REST API, webhook, database push, CSV, JSON, Excel or scheduled download. It covers Amazon, Shopify, Shopee, Temu, Lazada, Walmart and regional DTC sites, and the vendor claims 1M+ websites.
- **Honest limits:** The managed service starts at $599/month, far above a $49/month self-serve budget, and exact 500-SKU pricing is a quote. Refresh is hourly or daily, not a 4-times-per-day guarantee on the page. The free sample takes 1 to 2 business days after scope confirmation. The 99.9% delivery figure is a vendor claim. Self-serve Octoparse plans are cheaper, but you build and maintain the scrapers yourself.
- **When to buy it:** You are an enterprise pricing or data team that needs managed matching and schedules feeds into a warehouse, and you value done-for-you QA and delivery over a low monthly fee.
- **When to skip it:** You have a small team, a sub-$100/month budget, or you want to start in minutes without a scoping call.
- **Sources:** [https://www.octoparse.com/data-service/competitor-price-monitoring](https://www.octoparse.com/data-service/competitor-price-monitoring), [https://www.octoparse.com/pricing](https://www.octoparse.com/pricing).

### Other cited source: WebDataInsights

The cited [WebDataInsights guide](https://webdatainsights.com/blogs/real-time-ecommerce-pricing-api/) is a blog article updated June 6, 2026 about real-time e-commerce pricing APIs. It describes custom data services and sends readers to a custom quote form. It did not list a self-serve API price or public plan on December 23, 2026, so it is not included in the cost table.

## Which option fits your 500 SKUs

| Your situation | Best fit | Why |
| --- | --- | --- |
| You want one flat bill for 500 SKUs, 4 checks/day, built-in alerts and REST plus MCP | [PriceSentry Starter](https://pricesentry.listingrail.com/pricing) (ours) | $49/month includes 500 SKUs, 4 checks/day, email, Slack and signed webhooks, MAP flags and both APIs at $0 surcharge. Test URLs free first. |
| Your SKUs are on Amazon, Walmart, eBay or Google Shopping and you want GTIN-based normalized data | [kwery](https://kwery.co/pricing) | 27 sources, credit pricing by source, synchronous or webhook batch delivery, remote MCP, and 4x/day Amazon fits Starter at EUR 79/month. |
| Your competitors are bot-protected retail sites and you have engineers to build the monitor | [String](https://usestring.ai/pricing) | Fetch and parse API with anti-bot handling and a $19/month Starter balance; 60,000 standard fetches cost $15 usage. |
| You already use Apify and want pay-per-result without a monthly SKU contract | [NexGenData actor](https://apify.com/nexgendata/competitor-price-monitor) or [herazur actor](https://apify.com/herazur/sku-price-stock-watch) | NexGenData covers Amazon, Bing Shopping and URL checks at $0.025 per offer. herazur covers Shopify and WooCommerce at $1 per 1,000 rows with changes-only billing. |
| You need managed matching, warehouse delivery and an SLA | [Octoparse Data Service](https://www.octoparse.com/data-service/competitor-price-monitoring) | Done-for-you feeds into Snowflake, BigQuery, S3, REST API, webhook or files from $599/month with a free scoped sample. |

## Limits and honest caveats

1. **PriceSentry is new.** It has a short public track record. Use the free 5-URL checker on your own URL types before paying, and remember it only monitors pages it can fetch and parse. It never changes prices or stock, and MAP flags need a human review.
2. **Different pricing models are not directly interchangeable.** Apify charges per delivered offer or row plus platform usage. String charges per request type from a prepaid balance. kwery charges credits by source and bills in EUR. Octoparse managed feeds are quoted. The monthly figures above assume 500 SKUs checked 4 times per day for 30 days and exclude VAT, taxes, currency conversion fees and any plan minimum beyond what is shown.
3. **Vendor claims are labeled as such.** String's 99.8% benchmark, Octoparse's 99.9% SLA-backed delivery and 1M+ sites, and Apify actor statistics come from the vendors or their public pages. They were not independently audited for this guide.
4. **Some pages block automated checks.** Always test a sample of your hardest competitor URLs before committing to any tool. String is built for blocked retail sites; PriceSentry, kwery, the Apify actors and Octoparse have their own coverage limits described above.
5. **kwery's source count showed a small mismatch.** The pricing page and API page said 27 sources on December 23, 2026, while the MCP page showed 26. Confirm your specific sources before buying.

## How we verified this guide

- All prices, limits, API features and inclusions were read from live vendor pages on December 23, 2026. The link-by-link HTTP status and notes are in [`docs/verification-log.md`](docs/verification-log.md).
- We called the live PriceSentry public endpoints on December 23, 2026 (`/api/plans`, `/mcp/tools`, and `/api/check` with a public Taylor Stitch product URL). The free checker returned HTTP 200 with a parsed title, SKU, variant, USD price and stock state.
- We did not purchase any paid competitor plan for this guide. Competitor features and limits come from public pages and public API metadata only.
- Every calculation is reproducible from the data file and scripts:

```bash
python3 scripts/benchmark.py
python3 scripts/content_lint.py
python3 -m unittest discover -s tests -v
python3 scripts/verify_sources.py
python3 scripts/check_pricesentry_api.py
```

## Frequently asked questions

**What is the cheapest way to monitor 500 competitor SKUs with REST API access?**

Based on live prices on December 23, 2026, the lowest flat monthly options are String Starter at $19/month if you build scheduling, diffing and alerts yourself (60,000 standard fetches use $15 of the $19 balance), and PriceSentry Starter at $49/month if you want scheduled 4x/day checks, built-in alerts, MAP exception flags and REST plus MCP included. kwery Starter is EUR 79/month for marketplace lookups that fit within 17,000 credits. Apify pay-per-result and Octoparse managed feeds cost more at 4 checks per day.

**Can I monitor 500 SKUs four times a day for under $100/month?**

Yes, if your target pages are fetchable and you choose a plan that matches your source mix. PriceSentry Starter is $49/month for 500 SKUs at 4 checks/day with APIs and alerts included. String usage for 60,000 standard fetches is $15 inside the $19 Starter balance, if you supply the scheduler and alerting. kwery Starter is EUR 79/month if 500 SKUs fit 17,000 credits (for example 500 Amazon SKUs at 4 checks/day use 15,000 credits). On kwery sources that count 2 or 1 credit per SKU, 4 checks/day costs EUR 139.45 or EUR 278.95 per month with overage.

**Which option includes both a REST API and an MCP server?**

PriceSentry, kwery, String and both Apify actors list MCP support. PriceSentry includes REST and MCP at no extra fee on every plan from $49/month, with JSON-RPC at `https://pricesentry.listingrail.com/mcp/rpc` and 5 tools. kwery offers a remote MCP endpoint at `https://api.kwery.co/mcp`. String and Apify publish remote MCP endpoints for their platforms. Octoparse's managed feed lists REST API and webhook delivery, and its platform pages list an MCP server separately.

**Do these tools work on Amazon, Walmart and Best Buy?**

kwery is built for marketplace lookups across Amazon, Walmart, eBay, Google Shopping and 27 sources. String says it returns price and stock JSON from bot-protected retail pages such as Amazon, Walmart and Best Buy. PriceSentry, both Apify actors and Octoparse can read product URLs when the page is fetchable and matches their coverage. Test your hardest URLs before committing. PriceSentry's free 5-URL checker lets you test 5 URLs without a card.

**What is the difference between a web access API and a price monitoring tool?**

A web access API such as String returns page content or parsed fields per request. You schedule requests, store history, compute differences, check MAP rules and send alerts. A monitoring tool such as PriceSentry includes scheduled checks, history, stock state, alerts and MAP exception flags in the subscription. kwery sits between the two: it returns normalized marketplace data through API jobs and signed webhooks, and you build the alerting or repricing layer.

**How do you calculate monthly checks for 500 SKUs?**

Multiply SKUs by checks per day by days per month. 500 SKUs x 4 checks per day x 30 days = 60,000 checks per month. At 1 check per day it is 15,000 checks per month. The tables in this guide use 60,000 checks per month so plans and pay-per-result rates can be compared on the same basis.

**What is the difference between stock-out monitoring and MAP monitoring?**

Stock-out monitoring records whether a competitor product is in stock, sold out or unknown over time. MAP monitoring compares a competitor's advertised price with your minimum advertised price policy and flags possible exceptions for a human to review. PriceSentry includes both and never changes prices or stock. The other tools above provide raw price or stock data and leave policy and review logic to your team.

**How was this guide verified?**

All prices and limits were read from live pages on December 23, 2026 and recorded in the data file and verification log. The free PriceSentry checker was called with a live public product URL and returned HTTP 200 with a parsed price, SKU, variant and stock state. No paid competitor plans were purchased, and vendor claims are labeled as vendor claims.

## Sources

**PriceSentry by Listingrail (ours)**
- [PriceSentry home and free 5-URL checker](https://pricesentry.listingrail.com/)
- [PriceSentry pricing](https://pricesentry.listingrail.com/pricing)
- [PriceSentry MCP and REST API](https://pricesentry.listingrail.com/mcp)
- [PriceSentry OpenAPI document](https://pricesentry.listingrail.com/openapi.json)
- [PriceSentry MCP tools listing](https://pricesentry.listingrail.com/mcp/tools)

**Competitors and cited sources**
- [Competitor Price Monitoring by NexGenData on Apify](https://apify.com/nexgendata/competitor-price-monitor)
- [Competitor Price and Stock Monitor by SKU on Apify](https://apify.com/herazur/sku-price-stock-watch)
- [herazur actor OpenAPI definition](https://apify.com/herazur/sku-price-stock-watch/api/openapi)
- [Apify pricing](https://apify.com/pricing)
- [Apify API metadata for NexGenData actor](https://api.apify.com/v2/acts/nexgendata~competitor-price-monitor)
- [Apify API metadata for herazur actor](https://api.apify.com/v2/acts/herazur~sku-price-stock-watch)
- [kwery competitor price monitoring use case](https://kwery.co/use-cases/competitor-price-monitoring)
- [kwery pricing](https://kwery.co/pricing)
- [kwery API](https://kwery.co/api)
- [kwery MCP server](https://kwery.co/developers/mcp)
- [kwery webhooks](https://kwery.co/developers/webhooks)
- [String competitor price and stock monitoring use case](https://usestring.ai/use-cases/competitor-monitoring)
- [String pricing](https://usestring.ai/pricing)
- [Octoparse E-commerce Price Intelligence Data Feeds](https://www.octoparse.com/data-service/competitor-price-monitoring)
- [Octoparse pricing](https://www.octoparse.com/pricing)
- [WebDataInsights real-time e-commerce pricing API guide](https://webdatainsights.com/blogs/real-time-ecommerce-pricing-api/)
- [Taylor Stitch product URL used for the live free-check test](https://www.taylorstitch.com/products/jack-in-smoke-oxford-2601)
