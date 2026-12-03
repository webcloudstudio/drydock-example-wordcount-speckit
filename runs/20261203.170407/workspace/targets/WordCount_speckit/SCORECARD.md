# Scorecard: WordCount_speckit

## Specification

> **NOT YET RUN**
> drydock score spec WordCount_speckit

## Acceptance

> **PASSED**
> drydock score ac WordCount_speckit · 2026-12-03T17:05:23.732+00:00

PASS 7   FAIL 0   UNVERIFIED 0   PREPASSED 1   (8 AC total)

## Build

> **RECORDED**
> drydock score build WordCount_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 134,536 (cached 111,488, output 1,698)   Cache hit rate: 83.9%

## Release

> **RELEASED**
> drydock score release WordCount_speckit · 2026-12-03T17:05:44.727+00:00

- Verdict: PASSED

WordCount_speckit: PASSED — 5 of 5

  001-word-count/FR-001  MET       wordcount.py:17–20 reads all stdin bytes, decodes UTF-8, and prints the count; probe: empty input returned 0 with stdout b'0\n'; probe: mixed-whitespace input returned 0 with stdout b'7\n'
  001-word-count/FR-002  MET       wordcount.py:7 defines separators as space, tab, LF, CR, VT, and FF; probe: mixed-whitespace input counted 7 words; probe: café and 雪 counted as 2 words
  001-word-count/FR-003  MET       wordcount.py:17–19 catches UnicodeDecodeError and returns 3; probe: invalid UTF-8 returned code 3 and stdout b''
  001-word-count/FR-004  MET       wordcount.py:10–12 rejects arguments and writes the diagnostic to stderr; probe: argument case returned code 2, stdout b'', and a nonempty diagnostic on stderr
  001-word-count/SC-001  MET       probe: input b'one two' returned stdout b'2\n'; probe: input b'one two\n' returned stdout b'2\n'

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-word-count/FR-001 | behavioral | `python wordcount.py` reads all of standard input as UTF-8 and writes the number of words as a base-10 integer followed by LF. The exit code is 0. | MET | wordcount.py:17–20 reads all stdin bytes, decodes UTF-8, and prints the count; probe: empty input returned 0 with stdout b'0\n'; probe: mixed-whitespace input returned 0 with stdout b'7\n' |
| 001-word-count/FR-002 | behavioral | A word is a maximal run of characters none of which is whitespace. Whitespace is space, tab, line feed, carriage return, vertical tab and form feed. | MET | wordcount.py:7 defines separators as space, tab, LF, CR, VT, and FF; probe: mixed-whitespace input counted 7 words; probe: café and 雪 counted as 2 words |
| 001-word-count/FR-003 | behavioral | Input that is not valid UTF-8 exits 3 with empty standard output. | MET | wordcount.py:17–19 catches UnicodeDecodeError and returns 3; probe: invalid UTF-8 returned code 3 and stdout b'' |
| 001-word-count/FR-004 | behavioral | Any command-line argument exits 2 with empty standard output. Diagnostics go to standard error. | MET | wordcount.py:10–12 rejects arguments and writes the diagnostic to stderr; probe: argument case returned code 2, stdout b'', and a nonempty diagnostic on stderr |
| 001-word-count/SC-001 | outcome | The count is identical whether or not the input ends with a newline. | MET | probe: input b'one two' returned stdout b'2\n'; probe: input b'one two\n' returned stdout b'2\n' |
