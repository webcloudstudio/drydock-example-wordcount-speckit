# Soundings

Per-assertion acceptance board, one row per Blueprint Programmatic Acceptance check.
`drydock plan` projects every assertion as `— UNVERIFIED`; `drydock score ac` sets the
Status column from deterministic proof results. A rerun of `drydock plan` resets Status to
`— UNVERIFIED`; rescore to refresh.

| Status | Blueprint | AC Id | Text | Binding | Baseline | Previously Passed | Last Block | Evidence | Verified At |
|---|---|---|---|---|---|---|---|---|---|
| ✓ PASS | speckit/001-word-count-us1.md | b77a60f9-478a-5f94-acaa-b1cfd37651c1 | <Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exit code 0.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | aa293887-22f2-58d2-9ac3-1472b5c669b1 | <Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking space, tab, and line-break-only input counts as zero.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 98f38299-0963-53c2-b10b-1108c6b41fc9 | <Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multi-line input produces exactly five words and one LF.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 3e37ef84-aef0-5c14-b558-243aacc2826c | <Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking input without a final newline produces the same count and exact LF-terminated output.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | c7f3bc9e-8f63-53c9-bdee-743f0d02c0f7 | <Intent: Measures FR-001 by checking UTF-8 input containing non-ASCII word characters is decoded and counted.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | cc29b286-d301-5a22-b7ed-5fdfac2178ad | <Intent: Measures FR-002 by checking carriage return, vertical tab, and form feed separate words, while non-breaking space outside the specified whitespace set remains within a word.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ✓ PASS | speckit/001-word-count-us1.md | 85a4caf0-f464-55d0-83e5-f4d71ce73040 | <Intent: Measures FR-003 by checking invalid UTF-8 exits 3 and leaves standard output empty.> | yes | VALID baseline-red | yes | block-1 |  | 2026-12-03T17:05:22+00:00 |
| ~ PREPASSED | speckit/001-word-count-us1.md | 06c67afe-4bc6-50b7-8abd-a619005adaaa | <Intent: Measures FR-004 by checking any command-line argument exits 2, emits no standard output, and sends diagnostics to standard error.> | yes | PREBUILD_PASSES empty-tree |  |  | green at this block's baseline too, before its code existed — confirm the criterion exercises the story's work | 2026-12-03T17:05:22+00:00 |
