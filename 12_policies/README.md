# 12. Shipping policies

**Classes, dataclasses, inheritance and protocols**

Can the caller use a new pricing rule without checking the class name?

## Lesson

Run from the repository root. Predict the value and type before running the example.

Activate the [course environment](../README.md#setup) first.

```sh
python3 12_policies/example.py
```

The expected output is `Parcel(grams=250)`.

### Trace the lab

```console
$ python3 12_policies/lab.py 4
12
```

A frozen dataclass gives a value object a generated initializer and blocks field reassignment. A Protocol describes required behavior without forcing a shared parent class. Composition lets each order receive its own policy.

### Change one input

Run `python3 12_policies/lab.py 0` and compare the result.

```text
0
```

## Project

Edit [work.py](work.py) and keep this interface.

```python
def shipping(units: int, policy: Policy) -> int: ...
```

Reject negative units with ValueError. Otherwise call the supplied policy.quote exactly once, even for zero units. Return its result.

1. Compare a per-unit policy with a flat fee at zero units.
2. Read [the checks](check.py) and implement the smallest passing case.

## Test

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 12_policies/check.py -v Challenge.test_example
python3 12_policies/check.py -v
```

Explain the first failing input before fixing it.

<details>
<summary>Debugging hint</summary>

The protocol is a type contract. The object passed at runtime could charge a flat fee.

</details>

### Production review

Add an express policy with a minimum fee. When would inheriting a rule cause accidental coupling?

[Walkthrough](../docs/policies.rst) · [Reference](https://docs.python.org/3/library/typing.html#typing.Protocol) · [Record progress](../PROGRESS.md)
