# Scorecard: WordCount_speckit

## Specification

> **NOT YET RUN**
> drydock score spec WordCount_speckit

## Acceptance

> **PASSED**
> drydock score ac WordCount_speckit · 2026-12-04T21:43:01.208+00:00

PASS 10   FAIL 0   UNVERIFIED 0   PREPASSED 0   (10 AC total)

## Build

> **RECORDED**
> drydock score build WordCount_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 191,033 (cached 181,998, output 9,017)   Cache hit rate: 100.0%

## Release

> **RELEASED**
> drydock score release WordCount_speckit · 2026-12-04T21:43:21.748+00:00

- Verdict: PASSED

WordCount_speckit: PASSED — 5 of 5

  001-word-count/FR-001  MET       wordcount.py:run reads sys.stdin.buffer and writes f"{count}\n" with EXIT_OK=0; probe: 'hello world\n' -> stdout bytes '2\n', rc=0; probe: 'hello world' (no LF) -> stdout '2\n', rc=0; probe: 'h\xc3\xa9llo w\xc3\xb6rld' (UTF-8) -> 2, rc=0; probe: 1,000,000-word-ish 500000-word input -> 500000, rc=0
  001-word-count/FR-002  MET       wordcount.py:_WORD_PATTERN = re.compile(r"[^ \t\n\r\v\f]+") with a comment that str.split() is deliberately avoided; probe: 'a b\tc\nd\re\vf\fg' (all six separators) -> 7, rc=0; probe: 'a\xc2\xa0b' (U+00A0) -> 1; probe: 'a\xe3\x80\x80b' (U+3000) -> 1; probe: ' \t\n\r\v\f ' -> 0, rc=0; probe: 'a\x00b c' (NUL not a separator) -> 2
  001-word-count/FR-003  MET       wordcount.py:main returns (EXIT_INVALID_UTF8, "") on UnicodeDecodeError; run() returns that code without writing stdout; probe: b'ab\xff cd' -> rc=3, stdout 0 bytes; probe: truncated sequence b'ab\xe2\x82' -> rc=3, stdout 0 bytes; probe: surrogate b'ab\xed\xa0\x80' -> rc=3, stdout 0 bytes; probe: stderr carried a diagnostic (40 bytes)
  001-word-count/FR-004  MET       wordcount.py:run checks sys.argv[1:] first and prints usage to sys.stderr with EXIT_ARGUMENT=2; probe: `wordcount.py foo` -> rc=2, stdout 0 bytes, stderr 47 bytes; probe: `wordcount.py ''` -> rc=2, stdout 0 bytes, stderr 47 bytes; probe: `wordcount.py -h` -> rc=2, stdout 0 bytes, stderr 47 bytes
  001-word-count/SC-001  MET       probe: 'hello world\n' -> 2 and 'hello world' -> 2; probe: 'a b' -> 2 and 'a b\n' -> 2 (od -c confirmed byte-identical '2\n' output); wordcount.py: trailing LF is whitespace and cannot create or remove a word under the regex

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-word-count/FR-001 | behavioral | `python wordcount.py` reads all of standard input as UTF-8 and writes the number of words as a base-10 integer followed by LF. The exit code is 0. | MET | wordcount.py:run reads sys.stdin.buffer and writes f"{count}\n" with EXIT_OK=0; probe: 'hello world\n' -> stdout bytes '2\n', rc=0; probe: 'hello world' (no LF) -> stdout '2\n', rc=0; probe: 'h\xc3\xa9llo w\xc3\xb6rld' (UTF-8) -> 2, rc=0; probe: 1,000,000-word-ish 500000-word input -> 500000, rc=0 |
| 001-word-count/FR-002 | behavioral | A word is a maximal run of characters none of which is whitespace. Whitespace is space, tab, line feed, carriage return, vertical tab and form feed. | MET | wordcount.py:_WORD_PATTERN = re.compile(r"[^ \t\n\r\v\f]+") with a comment that str.split() is deliberately avoided; probe: 'a b\tc\nd\re\vf\fg' (all six separators) -> 7, rc=0; probe: 'a\xc2\xa0b' (U+00A0) -> 1; probe: 'a\xe3\x80\x80b' (U+3000) -> 1; probe: ' \t\n\r\v\f ' -> 0, rc=0; probe: 'a\x00b c' (NUL not a separator) -> 2 |
| 001-word-count/FR-003 | behavioral | Input that is not valid UTF-8 exits 3 with empty standard output. | MET | wordcount.py:main returns (EXIT_INVALID_UTF8, "") on UnicodeDecodeError; run() returns that code without writing stdout; probe: b'ab\xff cd' -> rc=3, stdout 0 bytes; probe: truncated sequence b'ab\xe2\x82' -> rc=3, stdout 0 bytes; probe: surrogate b'ab\xed\xa0\x80' -> rc=3, stdout 0 bytes; probe: stderr carried a diagnostic (40 bytes) |
| 001-word-count/FR-004 | behavioral | Any command-line argument exits 2 with empty standard output. Diagnostics go to standard error. | MET | wordcount.py:run checks sys.argv[1:] first and prints usage to sys.stderr with EXIT_ARGUMENT=2; probe: `wordcount.py foo` -> rc=2, stdout 0 bytes, stderr 47 bytes; probe: `wordcount.py ''` -> rc=2, stdout 0 bytes, stderr 47 bytes; probe: `wordcount.py -h` -> rc=2, stdout 0 bytes, stderr 47 bytes |
| 001-word-count/SC-001 | outcome | The count is identical whether or not the input ends with a newline. | MET | probe: 'hello world\n' -> 2 and 'hello world' -> 2; probe: 'a b' -> 2 and 'a b\n' -> 2 (od -c confirmed byte-identical '2\n' output); wordcount.py: trailing LF is whitespace and cannot create or remove a word under the regex |

**Ranked improvements:**
1. The spec the criteria cite (specs/001-word-count/spec.md) is not present in the build tree, so the criteria can only be traced to the docstring; commit the spec alongside the code so the sea trials are traceable to a file.
2. Pin the FR-002 whitespace set and the NBSP/U+3000 non-separation in tests/test_wordcount.py so a future change to str.split() or the regex is caught by the governed gate rather than by review.
