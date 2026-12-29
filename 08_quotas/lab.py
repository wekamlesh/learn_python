"""Quota calculator experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 23 or 0")
    args = parser.parse_args()
    pages, rest = divmod(int(args.value), 10)
    print(f"full={pages} remainder={rest}")


if __name__ == "__main__":
    main()
