"""Release gate experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try pass,pass,fail or pass,pass,pass")
    args = parser.parse_args()
    checks = args.value.split(",")
    for number, result in enumerate(checks, 1):
        print(number, result)
        if result != "pass":
            print("stop")
            break
    else:
        print("ready")


if __name__ == "__main__":
    main()
