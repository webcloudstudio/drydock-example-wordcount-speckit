# Scorecard: WordCount_speckit

## Specification

> **NOT YET RUN**
> drydock score spec WordCount_speckit

## Acceptance

> **PASSED**
> drydock score ac WordCount_speckit · 2026-12-25T01:45:16.617+00:00

PASS 8   FAIL 0   UNVERIFIED 0   PREPASSED 0   (8 AC total)

## Build

> **RECORDED**
> drydock score build WordCount_speckit

Blocks: 1   Repaired: 0   Failed: 0
Tokens: 185,315 (cached 163,372, output 2,269)   Cache hit rate: 89.3%

## Release

> **RELEASED**
> drydock score release WordCount_speckit · 2026-12-25T01:45:49.227+00:00

- Verdict: PASSED

WordCount_speckit: PASSED — 5 of 5

  001-word-count/FR-001  MET       wordcount.py: main reads sys.stdin.buffer and decodes UTF-8; probe: input `one two\nthree` produced `3\n` with exit 0
  001-word-count/FR-002  MET       wordcount.py: _WHITESPACE is ` \t\n\r\v\f`; probe: six specified separators and a non-breaking space produced the expected count of 6
  001-word-count/FR-003  MET       wordcount.py: main catches UnicodeDecodeError and returns 3; probe: invalid byte input returned exit 3 and empty stdout
  001-word-count/FR-004  MET       wordcount.py: main checks arguments and writes the diagnostic to stderr; probe: `python3 wordcount.py extra` returned exit 2 and empty stdout
  001-word-count/SC-001  MET       probe: `alpha beta` and `alpha beta\n` both produced `2\n`

## Project acceptance

| ID | Type | Criterion | Verdict | Observed |
|---|---|---|---|---|
| 001-word-count/FR-001 | behavioral | `python wordcount.py` reads all of standard input as UTF-8 and writes the number of words as a base-10 integer followed by LF. The exit code is 0. | MET | wordcount.py: main reads sys.stdin.buffer and decodes UTF-8; probe: input `one two\nthree` produced `3\n` with exit 0 |
| 001-word-count/FR-002 | behavioral | A word is a maximal run of characters none of which is whitespace. Whitespace is space, tab, line feed, carriage return, vertical tab and form feed. | MET | wordcount.py: _WHITESPACE is ` \t\n\r\v\f`; probe: six specified separators and a non-breaking space produced the expected count of 6 |
| 001-word-count/FR-003 | behavioral | Input that is not valid UTF-8 exits 3 with empty standard output. | MET | wordcount.py: main catches UnicodeDecodeError and returns 3; probe: invalid byte input returned exit 3 and empty stdout |
| 001-word-count/FR-004 | behavioral | Any command-line argument exits 2 with empty standard output. Diagnostics go to standard error. | MET | wordcount.py: main checks arguments and writes the diagnostic to stderr; probe: `python3 wordcount.py extra` returned exit 2 and empty stdout |
| 001-word-count/SC-001 | outcome | The count is identical whether or not the input ends with a newline. | MET | probe: `alpha beta` and `alpha beta\n` both produced `2\n` |
