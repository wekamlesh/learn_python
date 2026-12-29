"""Small importable library with a console entry point."""

import argparse


def label(name: str) -> str:
    return f"build/{name.strip().lower()}"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("name")
    print(label(parser.parse_args().name))
