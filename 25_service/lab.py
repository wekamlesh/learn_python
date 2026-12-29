"""Task service capstone experiment."""

import argparse


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="Try Read or Build")
    args = parser.parse_args()
    from fastapi.testclient import TestClient
    from service import create_app

    with TestClient(create_app(":memory:")) as client:
        for title in (args.value, args.value, args.value + "!"):
            response = client.post("/tasks", json={"key": "abc", "title": title})
            print(response.status_code, response.json().get("id", "conflict"))


if __name__ == "__main__":
    main()
