"""Compare row counts and sums for two categories."""
import argparse

import pandas as pd


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bus", type=int, nargs="+", help="Whole units per bus ride")
    fares = parser.parse_args().bus
    if min(fares) < 0:
        parser.error("Use nonnegative fares")
    data = pd.DataFrame({"category": ["bus"] * len(fares) + ["tea"], "amount": fares + [3]})
    summary = data.groupby("category")["amount"].agg(["size", "sum"])
    for category, count, total in summary.itertuples(name=None):
        print(f"{category}: {count} rows, {total} units")


if __name__ == "__main__":
    main()
