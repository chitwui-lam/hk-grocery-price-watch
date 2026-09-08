"""Price comparison engine for sample grocery CSV data."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd
import yaml


REQUIRED_COLUMNS = {"store", "sku", "product_name", "price_hkd"}


def load_prices(csv_path: str | Path) -> pd.DataFrame:
    """Load and validate a sample prices CSV."""
    path = Path(csv_path)
    if not path.exists():
        raise FileNotFoundError(f"Prices file not found: {path}")

    df = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    df = df.copy()
    df["price_hkd"] = pd.to_numeric(df["price_hkd"], errors="coerce")
    if df["price_hkd"].isna().any():
        raise ValueError("price_hkd contains non-numeric values")

    return df


def load_watchlist(yaml_path: str | Path | None) -> list[str]:
    """Load optional watchlist SKUs from a YAML file."""
    if yaml_path is None:
        return []

    path = Path(yaml_path)
    if not path.exists():
        raise FileNotFoundError(f"Watchlist file not found: {path}")

    with path.open(encoding="utf-8") as f:
        data: Any = yaml.safe_load(f) or {}

    items = data.get("watchlist", [])
    if not isinstance(items, list):
        raise ValueError("watchlist must be a list of SKU strings")
    return [str(x) for x in items]


def cheapest_per_sku(df: pd.DataFrame) -> pd.DataFrame:
    """Return one row per SKU with the cheapest store and price."""
    idx = df.groupby("sku")["price_hkd"].idxmin()
    result = df.loc[idx, ["sku", "product_name", "store", "price_hkd"]].copy()
    result = result.rename(
        columns={"store": "cheapest_store", "price_hkd": "cheapest_price"}
    )
    return result.sort_values("sku").reset_index(drop=True)


def price_deltas(df: pd.DataFrame) -> pd.DataFrame:
    """
    For each SKU, compute price delta of every store vs the cheapest price.

    delta_hkd = store_price - cheapest_price (0 for the cheapest row).
    """
    cheap = cheapest_per_sku(df)[["sku", "cheapest_price"]]
    merged = df.merge(cheap, on="sku", how="left")
    merged["delta_hkd"] = (merged["price_hkd"] - merged["cheapest_price"]).round(2)
    cols = [
        "sku",
        "product_name",
        "store",
        "price_hkd",
        "cheapest_price",
        "delta_hkd",
    ]
    return merged[cols].sort_values(["sku", "delta_hkd"]).reset_index(drop=True)


def filter_watchlist(df: pd.DataFrame, skus: list[str]) -> pd.DataFrame:
    """Filter a dataframe to watchlist SKUs (no-op if skus empty)."""
    if not skus:
        return df
    return df[df["sku"].isin(skus)].reset_index(drop=True)


def compare_prices(
    csv_path: str | Path,
    watchlist_path: str | Path | None = None,
) -> dict[str, pd.DataFrame]:
    """Load sample data and return cheapest + delta tables (optionally filtered)."""
    df = load_prices(csv_path)
    skus = load_watchlist(watchlist_path)
    if skus:
        df = filter_watchlist(df, skus)
        if df.empty:
            raise ValueError("No rows matched the watchlist SKUs")

    return {
        "cheapest": cheapest_per_sku(df),
        "deltas": price_deltas(df),
    }
