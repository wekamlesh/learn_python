"""Send requests to a FastAPI app without opening a network port."""
import argparse

from fastapi import FastAPI
from fastapi.testclient import TestClient

app = FastAPI()


@app.get("/pages/{number}")
def page(number: int):
    return {"next": number + 1}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paths", nargs="+")
    with TestClient(app) as client:
        for path in parser.parse_args().paths:
            response = client.get(path)
            print(path, response.status_code, response.json() if response.is_success else response.reason_phrase)


if __name__ == "__main__":
    main()
