---
drydock_blueprint_id: 0ef9e9f7-618c-4f50-9565-bd1d6dca0674
drydock_core_id: 0ef9e9f7-618c-4f50-9565-bd1d6dca0674
---
<!-- Spec Kit work source: e13abca939201b57c00584417fd1d6ce677799eee688f5a034cb53f89a689699 -->
# ACCEPTANCE: 001-word-count US1: Count the words on standard input

<!-- Drydock-managed acceptance companion. Edit the original Spec Kit source. -->

| Field | Value |
|---|---|
| Node | `001-word-count-us1` |
| Kind | story |
| Feature | `001-word-count` |

## Sources

- `specs/001-word-count/spec.md` sha256 `94e3da8b34918f9d`
- `.specify/memory/constitution.md` sha256 `e59040e288dc8986`

## Source Scenarios

- `001-word-count-us1-s1` — **Given** empty standard input, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `0` followed by a newline and the exit code is 0.
- `001-word-count-us1-s2` — **Given** standard input holding only spaces, tabs and line breaks, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `0` followed by a newline.
- `001-word-count-us1-s3` — **Given** the input `one two`, a newline, `three  four`, two newlines, `five` and a newline, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `5` followed by a newline.
- `001-word-count-us1-s4` — **Given** the input `alpha beta` with no final newline, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `2` followed by a newline.

## Programmatic Acceptance

### 001-word-count-us1-s1
Intent: Measures scenario `001-word-count-us1-s1` and FR-001: empty standard input prints exactly `0` and LF, then exits successfully.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input=b"",
    capture_output=True,
)
assert result.stdout == b"0\n"
assert result.returncode == 0
```

### 001-word-count-us1-s2
Intent: Measures scenario `001-word-count-us1-s2` and FR-002: input containing only the listed whitespace characters counts as zero words.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input=b" \t\n\r\v\f",
    capture_output=True,
)
assert result.stdout == b"0\n"
```

### 001-word-count-us1-s3
Intent: Measures scenario `001-word-count-us1-s3` and FR-002: maximal runs separated by whitespace are counted as five words.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input=b"one two\nthree  four\n\nfive\n",
    capture_output=True,
)
assert result.stdout == b"5\n"
```

### 001-word-count-us1-s4
Intent: Measures scenario `001-word-count-us1-s4` and SC-001: input without a final newline counts the same two words and prints LF.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input=b"alpha beta",
    capture_output=True,
)
assert result.stdout == b"2\n"
```

### 001-word-count-us1-utf8
Intent: Measures FR-001 and the specification edge case that non-ASCII letters are part of words, while input is decoded as UTF-8.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input="café naïve ☕".encode("utf-8"),
    capture_output=True,
)
assert result.stdout == b"3\n"
assert result.returncode == 0
```

### 001-word-count-us1-non-whitespace
Intent: Measures FR-002's closed whitespace set: a non-breaking space is not one of the listed separators and remains part of the same word.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input="one\u00a0two".encode("utf-8"),
    capture_output=True,
)
assert result.stdout == b"1\n"
```

### 001-word-count-us1-invalid-utf8
Intent: Measures FR-003: invalid UTF-8 exits with status 3 and emits no standard output.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry],
    input=b"\xff",
    capture_output=True,
)
assert result.returncode == 3
assert result.stdout == b""
```

### 001-word-count-us1-argument
Intent: Measures FR-004: a command-line argument exits with status 2, leaves standard output empty, and sends any diagnostic to standard error.

```python
import os
import subprocess
import sys

entry = os.path.abspath("wordcount.py")
assert os.path.isfile(entry)
result = subprocess.run(
    [sys.executable, entry, "unexpected"],
    input=b"",
    capture_output=True,
)
assert result.returncode == 2
assert result.stdout == b""
```
