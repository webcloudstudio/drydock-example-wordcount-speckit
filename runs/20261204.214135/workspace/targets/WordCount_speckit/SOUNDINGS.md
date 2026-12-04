# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-word-count-us1.md | f942d8e2-c563-52dc-8c65-374b24f1f62d | Measures scenario s1: empty standard input gives exactly `0\n` with exit code 0 (FR-001). | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | b2c87a5b-5926-53dd-8018-e0b1b9bad986 | Measures scenario s2: input of only spaces, tabs and line breaks gives exactly `0\n` (FR-002). | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | d45900a3-5b0a-5a49-a8c0-810f0b372327 | Measures scenario s3: multiple lines with repeated spaces and blank lines count as 5 words (FR-002). | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | a712da59-7d57-5d67-b95f-a61780f3b6b3 | Measures scenario s4: a final word with no trailing newline is still counted, giving `2\n` (FR-002, SC-001). | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | b6a002a3-9423-5a70-b393-6c7edec98e58 | Measures FR-001 and the Non-ASCII edge case: standard input is decoded as UTF-8, so multibyte letters and symbols count as word characters, and the output is a base-10 integer followed by LF with exit 0. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | c8198cd7-d94c-5078-81c5-788038de8a31 | Measures FR-002 closed-set acceptance: vertical tab, form feed, carriage return, tab, line feed and space each separate words, so the input yields 7 words. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | bfc91f02-29dd-5627-8510-a13a3786b0cb | Measures FR-002 closed-set exclusion: a non-breaking space (U+00A0) is not in the whitespace set, so `a<NBSP>b` is one word, not two. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | a863faf9-2b55-5a51-861a-69456c8c9e09 | Measures FR-003 and the invalid-UTF-8 edge case: a byte that is not valid UTF-8 exits 3 with empty standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 949e5d78-a2e3-5bdf-8862-7846d2571979 | Measures FR-004: any command-line argument exits 2 with empty standard output, even when valid input is supplied. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 6758aa9a-d834-528b-a63c-40721e2a3108 | Measures SC-001: the count for the same words is identical with and without a final newline. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-04T21:42:59+00:00 |
