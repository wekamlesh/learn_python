"""Operational telemetry experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 503 or 200")
    args = parser.parse_args()
    import json
    import logging
    import sys

    logging.basicConfig(
        level=logging.INFO, stream=sys.stdout, format="%(levelname)s %(message)s"
    )
    status = int(args.value)
    level = logging.ERROR if status >= 500 else logging.INFO
    logging.log(level, json.dumps({"status": status}))


if __name__ == "__main__":
    main()
