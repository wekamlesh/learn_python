"""Inspect filename parts without touching the file system."""
import argparse
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="+", type=Path)
    for path in parser.parse_args().names:
        print(f"{path.name}: stem={path.stem!r}, suffixes={path.suffixes}")


if __name__ == "__main__":
    main()
