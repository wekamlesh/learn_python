"""Bounded retries experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 4 or 1")
    args = parser.parse_args()
    attempts = int(args.value)
    delays = [min(2 ** min(n, 3), 8) for n in range(attempts - 1)]
    print("delays", delays)
    print("total", sum(delays))


if __name__ == "__main__":
    main()
