from __future__ import annotations

import argparse
import json

from workload import build_customer_ltv_report


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Run the native-module workload directly so it can be wrapped by memray run --native."
    )
    parser.add_argument("--rows", type=int, default=250_000)
    parser.add_argument("--customers", type=int, default=25_000)
    parser.add_argument("--top-n", type=int, default=10)
    parser.add_argument("--seed", type=int, default=7)
    args = parser.parse_args()

    summary = build_customer_ltv_report(
        rows=args.rows,
        customer_count=args.customers,
        top_n=args.top_n,
        seed=args.seed,
    )
    print(json.dumps(summary.as_dict(), indent=2))


if __name__ == "__main__":
    main()
