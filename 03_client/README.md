# 3. API client

Turn a JSON response into a list of open tickets.

## Lesson

Predict the value and type before running the example.

`json.loads` converts JSON arrays to lists and objects to dictionaries. Keep parsing separate from network access so you can replay responses offline.

Run from the repository root.

```sh
python3 03_client/example.py
```

Expected output from [example.py](example.py) is `7`.

### Lab · Inspect the response before filtering

**Predict** — Will a missing status stop the entire batch?

```console
$ python3 03_client/lab.py '[{"id":7,"status":"open"},{"id":2}]'
Tickets: 2
7: open
2: unknown
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/client.html)

The single quotes keep the JSON intact in a shell. Inside the array, JSON uses double quotes. The lab converts text to a list once and displays a fallback for missing fields. Its command-line error messages belong at the boundary. Your parser should let JSONDecodeError reach the caller.

### Change one input

```sh
python3 03_client/lab.py '[]'
```

The response is valid JSON with zero tickets. Compare that with an incomplete array such as a lone opening bracket.

[Supporting reference](https://docs.python.org/3/library/stdtypes.html#dict.get)

## Project

Edit [work.py](work.py). Decode the JSON array. Return IDs with status `open` in response order. Ignore missing statuses. Let malformed JSON raise `JSONDecodeError`.

1. Decode a valid empty array and inspect the type of the result.
2. Keep only tickets whose status is exactly open. Use their IDs and preserve the input order.
3. Check a missing status, a closed ticket and malformed JSON separately.

## Test

The first [test](check.py) expects the following result.

```python
>>> open_ids('[{"id":7,"status":"open"},{"id":8,"status":"closed"}]')
[7]
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 03_client/check.py -v Challenge.test_example
python3 03_client/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

The response is text until you decode it. Use a dictionary lookup that tolerates missing status fields.

</details>

### Debug a failure

A KeyError for status means you assumed every ticket had that field. A JSONDecodeError happens earlier, while reading the text.

**Explain** — Why can returning an empty list for a failed parse hide an outage?

### Improve and explain

Save the sample JSON as `tickets.json` in this project. From that folder run `python3 -m http.server 8000 --bind 127.0.0.1`. In a second terminal use `urllib.request.urlopen` with a timeout to fetch `http://127.0.0.1:8000/tickets.json`. Decode the bytes and reuse your parser. Stop the server with Ctrl+C. Explain how a timeout differs from invalid JSON.

[Official reference](https://docs.python.org/3/library/json.html) · [Record progress](../PROGRESS.md)
