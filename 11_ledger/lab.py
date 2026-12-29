"""Invoice ledger experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 2.345 or 2.355")
    args = parser.parse_args()
    from decimal import Decimal, ROUND_HALF_EVEN

    print(Decimal(args.value).quantize(Decimal("0.01"), rounding=ROUND_HALF_EVEN))


if __name__ == "__main__":
    main()
