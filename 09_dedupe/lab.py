"""Event deduplication experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try b,a,b,c or a,a,a")
    args = parser.parse_args()
    items = args.value.split(",")
    print(f"received={len(items)} unique={len(set(items))}")


if __name__ == "__main__":
    main()
