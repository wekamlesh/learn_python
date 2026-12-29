"""Inspect an offline ticket response before filtering it."""
import argparse
import json


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("body", help="JSON array of ticket objects")
    try:
        tickets = json.loads(parser.parse_args().body)
    except json.JSONDecodeError as error:
        parser.error(f"Invalid JSON at column {error.colno}")
    if not isinstance(tickets, list) or not all(isinstance(t, dict) for t in tickets):
        parser.error("Expected an array of objects")
    print(f"Tickets: {len(tickets)}")
    for ticket in tickets:
        print(f"{ticket.get('id', '?')}: {ticket.get('status', 'unknown')}")


if __name__ == "__main__":
    main()
