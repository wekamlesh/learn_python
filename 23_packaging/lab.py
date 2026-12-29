"""Package a CLI experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try release or preview")
    args = parser.parse_args()
    from course_tool import label

    print(label(args.value))


if __name__ == "__main__":
    main()
