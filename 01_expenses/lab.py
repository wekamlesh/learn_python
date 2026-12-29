"""Trace the balance after each receipt, in whole rupees."""
import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("amounts", type=int, nargs="+", help="Use negatives for refunds")
    balance = 0
    for number, amount in enumerate(parser.parse_args().amounts, start=1):
        balance += amount
        print(f"Receipt {number}: {amount:+d} | spent {balance}")


if __name__ == "__main__":
    main()
