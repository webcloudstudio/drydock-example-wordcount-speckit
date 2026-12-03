---
drydock_blueprint_id: 759b0aa2-1a18-42ad-9aba-64a95905f030
drydock_core_id: 759b0aa2-1a18-42ad-9aba-64a95905f030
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
<Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exit code 0.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b"",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.stdout == b"0\n"
assert result.returncode == 0
```

### 001-word-count-us1-s2
<Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking space, tab, and line-break-only input counts as zero.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b" \t\n\r\n",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.stdout == b"0\n"
```

### 001-word-count-us1-s3
<Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multi-line input produces exactly five words and one LF.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b"one two\nthree  four\n\nfive\n",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.stdout == b"5\n"
```

### 001-word-count-us1-s4
<Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking input without a final newline produces the same count and exact LF-terminated output.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b"alpha beta",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.stdout == b"2\n"
```

### 001-word-count-us1-fr001-utf8
<Intent: Measures FR-001 by checking UTF-8 input containing non-ASCII word characters is decoded and counted.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input="café naïve ☕".encode("utf-8"),
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.stdout == b"3\n"
assert result.returncode == 0
```

### 001-word-count-us1-fr002-whitespace-set
<Intent: Measures FR-002 by checking carriage return, vertical tab, and form feed separate words, while non-breaking space outside the specified whitespace set remains within a word.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input="a\rb\vc\fd\u00a0e".encode("utf-8"),
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.stdout == b"4\n"
```

### 001-word-count-us1-fr003-invalid-utf8
<Intent: Measures FR-003 by checking invalid UTF-8 exits 3 and leaves standard output empty.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py"],
    input=b"\xff",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.returncode == 3
assert result.stdout == b""
```

### 001-word-count-us1-fr004-arguments
<Intent: Measures FR-004 by checking any command-line argument exits 2, emits no standard output, and sends diagnostics to standard error.>

```python
import subprocess
import sys

result = subprocess.run(
    [sys.executable, "wordcount.py", "unexpected"],
    input=b"word",
    stdout=subprocess.PIPE,
    stderr=subprocess.PIPE,
    check=False,
)
assert result.returncode == 2
assert result.stdout == b""
assert result.stderr != b""
```
