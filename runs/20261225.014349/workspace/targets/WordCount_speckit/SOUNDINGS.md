# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-word-count-us1.md | ec4d4488-c60e-58a3-8eef-1ae965b2c95b | Intent: Measures scenario `001-word-count-us1-s1` and FR-001: empty standard input prints exactly `0` and LF, then exits successfully. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | a7ce47b3-a322-53d3-ab44-67b46e21c1a7 | Intent: Measures scenario `001-word-count-us1-s2` and FR-002: input containing only the listed whitespace characters counts as zero words. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | edd8689b-a22d-5db0-a546-1194a7eb732f | Intent: Measures scenario `001-word-count-us1-s3` and FR-002: maximal runs separated by whitespace are counted as five words. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | b8c20eec-1d84-5465-b7a0-481a5021f40c | Intent: Measures scenario `001-word-count-us1-s4` and SC-001: input without a final newline counts the same two words and prints LF. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 85cff7a2-ff53-588e-88d3-69c3a7a70aae | Intent: Measures FR-001 and the specification edge case that non-ASCII letters are part of words, while input is decoded as UTF-8. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | cb979a40-7e2d-52e1-9afd-a550769de0a1 | Intent: Measures FR-002's closed whitespace set: a non-breaking space is not one of the listed separators and remains part of the same word. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 47ceed4e-d4e2-5f78-918a-9a6cbcc14c53 | Intent: Measures FR-003: invalid UTF-8 exits with status 3 and emits no standard output. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | d05c9b1f-32a6-56b0-918a-0ada9a2c1851 | Intent: Measures FR-004: a command-line argument exits with status 2, leaves standard output empty, and sends any diagnostic to standard error. | yes | VALID baseline-red | yes | block-1 |  | 2026-12-25T01:45:15+00:00 |
