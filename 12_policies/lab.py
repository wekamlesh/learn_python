"""Shipping policies experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 4 or 0")
    args = parser.parse_args()
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class Rate:
        per_unit: int

        def quote(self, units: int) -> int:
            return units * self.per_unit

    print(Rate(3).quote(int(args.value)))


if __name__ == "__main__":
    main()
