# Daily Dev Lab

Short technical notes and runnable Python exercises for interview practice and revision.

## Networking · IPv4 subnet membership

Does `192.0.2.127` belong to `192.0.2.64/26`? Try predicting the result before running `python3 subnet.py`.

A /26 leaves six bits for addresses, so each block contains 64 addresses. This block runs from .64 through .127 inclusive. The broadcast address .127 belongs to the block even though it is reserved for broadcast. The next block starts at .128.

[Python solution](subnet.py) · [Boundary tests](test_subnet.py)

## Try it · Binary search

Which index should a search return when a value appears three times? This implementation finds the **first match** in a sorted list.

[Exercise](journal/2026-12-16.md) · [Solution](binary_search.py) · [Tests](test_binary_search.py)

Run from the repository root with Python 3.8 or later. No packages to install.

```sh
python3 binary_search.py
python3 -m unittest -v
```

```text
Search for 4 in [2, 4, 4, 4, 9] -> 1
Search for 7 in [2, 4, 4, 4, 9] -> None
```

## Study notes

| Topic | Reference | Question to practise |
| --- | --- | --- |
| Python | [Lists and tuples](notes/python/python-lists-and-tuples.md) | Which collection can you change in place? |
| Algorithms | [Two Sum](notes/python/two-sum.md) | Why check the dictionary before inserting a value? |
| Linux | [File permissions](notes/linux/linux-file-permissions.md) | Who can read a file with mode `600`? |
| Networking | [DNS resolution](notes/networking/dns-resolution.md) | How long can a resolver cache an answer? |
| Security | [Password hashing](notes/security/password-hashing.md) | Why give each password a unique salt? |
| Databases | [SQL indexes](notes/databases/sql-indexes.md) | What does faster lookup cost on writes? |
| Machine learning | [Precision and recall](notes/ai/precision-and-recall.md) | Which metric drops when false positives increase? |
| Git | [Branches](notes/git/git-branches.md) | What moves when you commit on a branch? |

Scheduled notes are prepared study material. The [publisher](scripts/publish_note.py) covers the seven topics scheduled for 17–23 December 2026.
