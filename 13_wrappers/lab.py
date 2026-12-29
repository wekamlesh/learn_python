"""Call instrumentation experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try hello or python")
    args = parser.parse_args()
    from functools import wraps

    def announce(fn):
        @wraps(fn)
        def run(*values, **options):
            print(f"calling {fn.__name__}")
            return fn(*values, **options)

        return run

    @announce
    def normalize(text):
        return text.upper()

    print(normalize(args.value))


if __name__ == "__main__":
    main()
