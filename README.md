# HK Grocery Price Watch (Sample Data Demo)

**GitHub topics:** [`python`](https://github.com/topics/python) · [`pandas`](https://github.com/topics/pandas) · [`cli`](https://github.com/topics/cli) · [`csv`](https://github.com/topics/csv) · [`portfolio`](https://github.com/topics/portfolio) · [`sample-data`](https://github.com/topics/sample-data)

**Disclaimer: SAMPLE DATA ONLY.** All stores (`Store A` / `Store B` / `Store C`), SKUs, and HKD prices in this repository are **fictional**. This project does **not** scrape shops, call real retailer APIs, or use live price feeds. Do not treat outputs as purchasing advice.

## Problem

Shoppers often want a quick answer: *for each item on my list, which store is cheapest right now?* Building a real multi-retailer pipeline needs licensed data, scraping policies, and auth — none of which belong in a public portfolio demo.

## Approach

This repo is a **local, offline** comparison engine over a small CSV of invented prices:

1. Load a sample `prices.csv` (store, sku, product name, HKD price).
2. Optionally filter to a YAML watchlist of SKUs.
3. Report the cheapest store per SKU and optional price deltas vs that cheapest price.

Stack: Python 3.10+, pandas, PyYAML, pytest. No network, no auth, no deploy configs.

## How to run

```bash
cd hk-grocery-price-watch
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pip install -e .

# Run unit tests
pytest

# Compare all sample SKUs
python -m hk_grocery_price_watch --show-deltas

# Limit to watchlist SKUs
python -m hk_grocery_price_watch --watchlist data/sample/watchlist.yaml --show-deltas
```

### Example output

Captured from a local run of the watchlist command above against `data/sample/` (not live prices):

```text
=== SAMPLE DATA ONLY — fictional stores & prices ===

Cheapest store per SKU:
    sku     product_name cheapest_store  cheapest_price
SKU-001   Sample Milk 1L        Store B            17.5
SKU-003 Sample Eggs 12pc        Store B            29.8
SKU-004  Sample Rice 5kg        Store C            65.9

Price deltas vs cheapest (HKD):
    sku     product_name   store  price_hkd  cheapest_price  delta_hkd
SKU-001   Sample Milk 1L Store B       17.5            17.5        0.0
SKU-001   Sample Milk 1L Store A       18.9            17.5        1.4
SKU-001   Sample Milk 1L Store C       19.2            17.5        1.7
SKU-003 Sample Eggs 12pc Store B       29.8            29.8        0.0
SKU-003 Sample Eggs 12pc Store C       31.5            29.8        1.7
SKU-003 Sample Eggs 12pc Store A       32.0            29.8        2.2
SKU-004  Sample Rice 5kg Store C       65.9            65.9        0.0
SKU-004  Sample Rice 5kg Store A       68.0            65.9        2.1
SKU-004  Sample Rice 5kg Store B       72.5            65.9        6.6
```

### Sample data layout

| Path | Purpose |
|------|---------|
| `data/sample/prices.csv` | Fake stores & prices |
| `data/sample/watchlist.yaml` | Optional SKU focus list |

## What this is / is not

| Is | Is not |
|----|--------|
| Portfolio demo of CSV → compare → CLI | Real supermarket tracker |
| Fully offline sample data | Scraping or shop APIs |
| MIT-licensed template | Credentials, deploy, or live DBs |

## License

MIT © 2026 Ray Lam
