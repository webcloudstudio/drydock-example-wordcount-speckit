---
drydock_blueprint_id: 28fe4993-cc53-4c31-be1a-34302e37f6c2
drydock_core_id: 28fe4993-cc53-4c31-be1a-34302e37f6c2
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
Measures scenario s1: empty standard input gives exactly `0\n` with exit code 0 (FR-001).

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

r = subprocess.run([sys.executable, ENTRY], input=b"", capture_output=True)
assert r.returncode == 0, r.returncode
assert r.stdout == b"0\n", r.stdout
```

### 001-word-count-us1-s2
Measures scenario s2: input of only spaces, tabs and line breaks gives exactly `0\n` (FR-002).

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

r = subprocess.run([sys.executable, ENTRY], input=b" \t \n\t\n  \n", capture_output=True)
assert r.stdout == b"0\n", r.stdout
```

### 001-word-count-us1-s3
Measures scenario s3: multiple lines with repeated spaces and blank lines count as 5 words (FR-002).

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

data = b"one two\nthree  four\n\n\nfive\n"
r = subprocess.run([sys.executable, ENTRY], input=data, capture_output=True)
assert r.stdout == b"5\n", r.stdout
```

### 001-word-count-us1-s4
Measures scenario s4: a final word with no trailing newline is still counted, giving `2\n` (FR-002, SC-001).

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

r = subprocess.run([sys.executable, ENTRY], input=b"alpha beta", capture_output=True)
assert r.stdout == b"2\n", r.stdout
```

### 001-word-count-us1-fr001-utf8
Measures FR-001 and the Non-ASCII edge case: standard input is decoded as UTF-8, so multibyte letters and symbols count as word characters, and the output is a base-10 integer followed by LF with exit 0.

```python
import os, re, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

data = "café naïve ☕\n".encode("utf-8")
r = subprocess.run([sys.executable, ENTRY], input=data, capture_output=True)
assert r.returncode == 0, r.returncode
assert re.fullmatch(rb"[0-9]+\n", r.stdout), r.stdout
assert r.stdout == b"3\n", r.stdout
```

### 001-word-count-us1-fr002-members
Measures FR-002 closed-set acceptance: vertical tab, form feed, carriage return, tab, line feed and space each separate words, so the input yields 7 words.

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

data = b"a\x0bb\x0cc\rd\te\nf g"
r = subprocess.run([sys.executable, ENTRY], input=data, capture_output=True)
assert r.stdout == b"7\n", r.stdout
```

### 001-word-count-us1-fr002-nonmember
Measures FR-002 closed-set exclusion: a non-breaking space (U+00A0) is not in the whitespace set, so `a<NBSP>b` is one word, not two.

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

data = "a\u00a0b\n".encode("utf-8")
r = subprocess.run([sys.executable, ENTRY], input=data, capture_output=True)
assert r.stdout == b"1\n", r.stdout
```

### 001-word-count-us1-fr003-invalid-utf8
Measures FR-003 and the invalid-UTF-8 edge case: a byte that is not valid UTF-8 exits 3 with empty standard output.

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

r = subprocess.run([sys.executable, ENTRY], input=b"one \xff two\n", capture_output=True)
assert r.returncode == 3, r.returncode
assert r.stdout == b"", r.stdout
```

### 001-word-count-us1-fr004-argument
Measures FR-004: any command-line argument exits 2 with empty standard output, even when valid input is supplied.

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

r = subprocess.run([sys.executable, ENTRY, "extra"], input=b"one two\n", capture_output=True)
assert r.returncode == 2, r.returncode
assert r.stdout == b"", r.stdout
```

### 001-word-count-us1-sc001-final-newline
Measures SC-001: the count for the same words is identical with and without a final newline.

```python
import os, subprocess, sys

ENTRY = os.path.abspath("wordcount.py")
assert os.path.isfile(ENTRY), "wordcount.py missing at application root"

with_nl = subprocess.run([sys.executable, ENTRY], input=b"one two\nthree\n", capture_output=True)
no_nl = subprocess.run([sys.executable, ENTRY], input=b"one two\nthree", capture_output=True)
assert with_nl.stdout == b"3\n", with_nl.stdout
assert no_nl.stdout == with_nl.stdout, (with_nl.stdout, no_nl.stdout)
```
