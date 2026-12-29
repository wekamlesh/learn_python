"""Service configuration experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try false or true")
    args = parser.parse_args()
    from os import environ
    from unittest.mock import patch

    with patch.dict(environ, {"DEMO_DEBUG": args.value}):
        raw = environ["DEMO_DEBUG"]
        print("truthiness", bool(raw))
        print("enabled", raw.lower() == "true")


if __name__ == "__main__":
    main()
