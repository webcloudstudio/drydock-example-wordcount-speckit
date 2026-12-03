# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-word-count-us1.md | a2435ca4-fb8b-57a2-a820-3afa1c90d6ed | <Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exits successfully.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 4e4d8e61-62a7-5c6d-957e-62fc294b4f63 | <Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking spaces, tabs, and line breaks count as no words.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | da7f6459-5112-5a49-8bd7-6edb72816ef8 | <Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multiline input produces exactly five words.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 3a9d50dc-1af5-5790-b6f9-ed02eb42da7e | <Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking an input without a final newline produces exactly two words.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 7ba4cb88-a716-56bb-9742-a8601836d04f | <Intent: Measures FR-002 by checking every listed whitespace character separates words and a non-breaking space outside the exhaustive set remains part of a word.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 9c9aa8a2-4fb3-587b-bc72-b65b9a368f36 | <Intent: Measures FR-003 by checking invalid UTF-8 exits with status 3 and emits no standard output.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
| ~ PREPASSED | speckit/001-word-count-us1.md | 44ccc879-367a-58c5-a4ad-32f64534a03e | <Intent: Measures FR-004 by checking any command-line argument exits with status 2, emits no standard output, and writes a diagnostic to standard error.> | yes | PREBUILD_PASSES empty-tree |  |  | green at this block's baseline too, before its code existed — confirm the criterion exercises the story's work | 2026-12-03T22:04:49+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 6871e08c-b59c-5669-ab4f-82cada84fe2e | <Intent: Measures FR-001 and the non-ASCII edge case by checking UTF-8 input containing non-ASCII letters and a symbol is counted as three words.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T22:04:49+00:00 |
