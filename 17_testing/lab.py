"""Notification tests experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try ticket-42 or ticket-7")
    args = parser.parse_args()
    from unittest.mock import Mock

    send = Mock(return_value="queued")
    print(send(args.value))
    send.assert_called_once_with(args.value)
    print(send.call_count)


if __name__ == "__main__":
    main()
