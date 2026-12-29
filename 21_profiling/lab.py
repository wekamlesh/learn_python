"""Performance investigation experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try 10 or 100000")
    args = parser.parse_args()
    from heapq import nlargest
    from tracemalloc import start, stop, get_traced_memory

    start()
    result = nlargest(3, range(int(args.value)))
    _, peak = get_traced_memory()
    stop()
    print(result)
    print("allocations observed", peak > 0)


if __name__ == "__main__":
    main()
