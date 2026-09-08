"""CLI for the sample-data grocery price comparison demo."""

from __future__ import annotations

import argparse
from pathlib import Path

from hk_grocery_price_watch.engine import compare_prices


def _default_csv() -> Path:
    # repo root / data / sample / prices.csv relative to this package
    return (
        Path(__file__).resolve().parents[2]
        / "data"
        / "sample"
        / "prices.csv"
    )


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="hk-grocery-price-watch",
        description=(
            "Compare fictional supermarket prices from SAMPLE DATA only. "
            "Not real shops, not live prices."
        ),
    )
    parser.add_argument(
        "--csv",
        type=Path,
        default=_default_csv(),
        help="Path to sample prices CSV (default: data/sample/prices.csv)",
    )
    parser.add_argument(
        "--watchlist",
        type=Path,
        default=None,
        help="Optional YAML watchlist of SKUs to highlight",
    )
    parser.add_argument(
        "--show-deltas",
        action="store_true",
        help="Also print per-store price deltas vs cheapest",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    results = compare_prices(args.csv, args.watchlist)

    print("=== SAMPLE DATA ONLY — fictional stores & prices ===")
    print()
    print("Cheapest store per SKU:")
    print(results["cheapest"].to_string(index=False))

    if args.show_deltas:
        print()
        print("Price deltas vs cheapest (HKD):")
        print(results["deltas"].to_string(index=False))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
