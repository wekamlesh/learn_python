"""Streaming batches experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 5 or 1")
    args = parser.parse_args()
    from itertools import islice

    source = iter(range(int(args.value)))
    print(list(islice(source, 2)))
    print(next(source, "empty"))


if __name__ == "__main__":
    main()
