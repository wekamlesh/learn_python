# 23. Package a CLI

**Modules, imports, packaging and uv**

Why can importing a module accidentally run a command?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 23_packaging/example.py
```

The expected output is `main`.

### Trace the lab

```console
$ python3 23_packaging/lab.py release
build/release
```

A package groups modules behind an import path. The lab imports a public function. The console script in pyproject.toml resolves to a callable after installation. Keep argument parsing inside that callable so tests can import it safely.

### Change one input

Run `python3 23_packaging/lab.py preview` and compare the result.

```text
build/preview
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def arguments(argv: list[str]) -> tuple[str, bool]: ...
```

Parse a required positional name and an optional --dry-run flag using argparse. Return name and flag. Invalid arguments must exit with status 2.

1. Pass an explicit list of arguments without modifying the shell.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 23_packaging/check.py -v Challenge.test_example
python3 23_packaging/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

Pass argv directly to parse_args so the caller can supply test inputs without changing sys.argv.

</details>

### Production review

Build the wheel with uv build --wheel 23_packaging. Install it in a fresh environment outside the source tree. Why does that reveal missing package files?

Run `python3 scripts/check_wheel.py` to investigate further.

[Walkthrough](../docs/packaging.rst) · [Reference](https://packaging.python.org/en/latest/tutorials/packaging-projects/) · [Record progress](../PROGRESS.md)
