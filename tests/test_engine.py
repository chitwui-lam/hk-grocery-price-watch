"""Unit tests for the sample price comparison engine."""

from pathlib import Path

import pandas as pd
import pytest

from hk_grocery_price_watch.engine import (
    cheapest_per_sku,
    compare_prices,
    load_prices,
    load_watchlist,
    price_deltas,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
SAMPLE_CSV = REPO_ROOT / "data" / "sample" / "prices.csv"
SAMPLE_WATCHLIST = REPO_ROOT / "data" / "sample" / "watchlist.yaml"


def test_load_prices_has_required_columns():
    df = load_prices(SAMPLE_CSV)
    assert {"store", "sku", "product_name", "price_hkd"} <= set(df.columns)
    assert len(df) > 0


def test_cheapest_per_sku_picks_lowest_price():
    df = load_prices(SAMPLE_CSV)
    cheap = cheapest_per_sku(df)
    milk = cheap[cheap["sku"] == "SKU-001"].iloc[0]
    assert milk["cheapest_store"] == "Store B"
    assert milk["cheapest_price"] == pytest.approx(17.50)


def test_price_deltas_zero_for_cheapest():
    df = load_prices(SAMPLE_CSV)
    deltas = price_deltas(df)
    milk_b = deltas[(deltas["sku"] == "SKU-001") & (deltas["store"] == "Store B")]
    assert milk_b.iloc[0]["delta_hkd"] == pytest.approx(0.0)
    milk_a = deltas[(deltas["sku"] == "SKU-001") & (deltas["store"] == "Store A")]
    assert milk_a.iloc[0]["delta_hkd"] == pytest.approx(1.40)


def test_compare_with_watchlist_filters_skus():
    results = compare_prices(SAMPLE_CSV, SAMPLE_WATCHLIST)
    skus = set(results["cheapest"]["sku"])
    assert skus == {"SKU-001", "SKU-003", "SKU-004"}


def test_load_watchlist():
    items = load_watchlist(SAMPLE_WATCHLIST)
    assert "SKU-001" in items
    assert len(items) == 3
