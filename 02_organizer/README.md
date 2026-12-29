# 2. File organizer

Preview a cleanup of your Downloads folder without moving files.

## Lesson

Predict the value and type before running the example.

`Path` joins components with `/`. Inspect the last suffix and normalize case before grouping.

Run from the repository root.

```sh
python3 02_organizer/example.py
```

Expected output from [example.py](example.py) is `.jpg`.

### Lab · Read paths without moving files

**Predict** — How many suffixes does a hidden file have?

```console
$ python3 02_organizer/lab.py Photo.JPG logs.tar.gz .env
Photo.JPG: stem='Photo', suffixes=['.JPG']
logs.tar.gz: stem='logs.tar', suffixes=['.tar', '.gz']
.env: stem='.env', suffixes=[]
```

[Inspect lab.py](lab.py) · [Open the local walkthrough](http://127.0.0.1:8080/organizer.html)

A path has several useful views. The name keeps its original case. The stem removes only the final suffix, so logs.tar survives. The suffixes list is empty for .env. The lab only inspects strings and works even for files that do not exist.

### Change one input

```sh
python3 02_organizer/lab.py "My Photo.PNG" README
```

The quotes keep the space inside one filename. README has no suffix.

[Supporting reference](https://docs.python.org/3/library/pathlib.html#pathlib.PurePath.suffixes)

## Project

Edit [work.py](work.py). For a single filename, return `extension/original_name`. Use the last extension in lowercase without the dot. Use `other` when there is no extension.

1. Classify one ordinary filename and keep its spelling intact.
2. Decide which part to normalize for a mixed-case extension. Compare a hidden file with an archive.
3. Return the planned relative path as text. No file should be created or moved.

## Test

The first [test](check.py) expects the following result.

```python
>>> destination("Photo.JPG")
"jpg/Photo.JPG"
```

Run the first case, then the full suite. The starter is unfinished. Look for `OK` after both runs.

```sh
python3 02_organizer/check.py -v Challenge.test_example
python3 02_organizer/check.py -v
```

<details>
<summary>Hint if you get stuck</summary>

A leading dot can indicate a hidden file. Compare `Path('.env').suffix` with splitting on a dot.

</details>

### Debug a failure

If the folder contains a leading dot, inspect the exact suffix value. If the filename changes case, check where you called lower().

**Explain** — What would happen if you used the first suffix for a compressed archive?

### Improve and explain

Preview a list of moves in a temporary directory. Raise and catch `FileExistsError` if the target already exists. Explain how you avoid overwrites.

[Official reference](https://docs.python.org/3/library/pathlib.html) · [Record progress](../PROGRESS.md)
