# Scorecard: WordCount_speckit

## Specification

> **NOT YET RUN**
> drydock score spec WordCount_speckit

## Acceptance

> **PASSED**
> drydock score ac WordCount_speckit · 2026-12-03T22:04:50.773+00:00

PASS 7   FAIL 0   UNVERIFIED 0   PREPASSED 1   (8 AC total)

## Build

> **RECORDED**
> drydock score build WordCount_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 143,574 (cached 117,120, output 2,028)   Cache hit rate: 82.7%

## Release

> **RELEASED**
> drydock score release WordCount_speckit · 2026-12-03T22:05:11.474+00:00

- Verdict: PASSED

WordCount_speckit: PASSED — 5 of 5

  001-word-count/FR-001  MET       wordcount.py reads sys.stdin.buffer and decodes UTF-8; probe: input `one two\nthree` produced `3\n`, exit 0
  001-word-count/FR-002  MET       wordcount.py:7 defines space, tab, LF, CR, vertical tab, and form feed as separators; probe: input containing each separator produced a count of 7
  001-word-count/FR-003  MET       wordcount.py catches UnicodeDecodeError and returns 3; probe: byte `0xff` produced empty stdout, exit 3
  001-word-count/FR-004  MET       wordcount.py checks for extra arguments and prints its diagnostic to stderr; probe: invocation with `x` produced empty stdout, exit 2, nonempty stderr
  001-word-count/SC-001  MET       probe: `one two` produced `2\n`; probe: `one two\n` produced `2\n`

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-word-count/FR-001 | behavioral | `python wordcount.py` reads all of standard input as UTF-8 and writes the number of words as a base-10 integer followed by LF. The exit code is 0. | MET | wordcount.py reads sys.stdin.buffer and decodes UTF-8; probe: input `one two\nthree` produced `3\n`, exit 0 |
| 001-word-count/FR-002 | behavioral | A word is a maximal run of characters none of which is whitespace. Whitespace is space, tab, line feed, carriage return, vertical tab and form feed. | MET | wordcount.py:7 defines space, tab, LF, CR, vertical tab, and form feed as separators; probe: input containing each separator produced a count of 7 |
| 001-word-count/FR-003 | behavioral | Input that is not valid UTF-8 exits 3 with empty standard output. | MET | wordcount.py catches UnicodeDecodeError and returns 3; probe: byte `0xff` produced empty stdout, exit 3 |
| 001-word-count/FR-004 | behavioral | Any command-line argument exits 2 with empty standard output. Diagnostics go to standard error. | MET | wordcount.py checks for extra arguments and prints its diagnostic to stderr; probe: invocation with `x` produced empty stdout, exit 2, nonempty stderr |
| 001-word-count/SC-001 | outcome | The count is identical whether or not the input ends with a newline. | MET | probe: `one two` produced `2\n`; probe: `one two\n` produced `2\n` |
