"""Request log parser experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help='Try "GET 204" or "GET 204 extra"')
    args = parser.parse_args()
    import re

    match = re.fullmatch(r"([A-Z]+) ([0-9]{3})", args.value)
    print(match.groups() if match else "invalid")


if __name__ == "__main__":
    main()
