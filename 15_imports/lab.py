"""CSV ingestion experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try '\"red,blue\",2' or 'plain,5'")
    args = parser.parse_args()
    import csv
    from pathlib import Path
    from tempfile import TemporaryDirectory

    with TemporaryDirectory() as directory:
        path = Path(directory) / "row.csv"
        path.write_text(args.value + "\n", encoding="utf-8")
        with path.open(encoding="utf-8", newline="") as source:
            print(next(csv.reader(source)))
    print("removed", not path.exists())


if __name__ == "__main__":
    main()
