# HK Grocery Price Watch (Sample Data Demo)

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
