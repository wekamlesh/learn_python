"""Parallel workers experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try threads or processes")
    args = parser.parse_args()
    from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor

    pool_class = (
        ProcessPoolExecutor if args.value == "processes" else ThreadPoolExecutor
    )
    with pool_class(max_workers=2) as pool:
        print(list(pool.map(abs, [-3, -1, -2])))


if __name__ == "__main__":
    main()
