# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-04
- resulting state: closed/verified
- story points (combined assembled cost): 4902
- execution id: 20261204.214208.079Z-4a0bbe47

## Stories built
- 001-word-count US1: Count the words on standard input (001-word-count-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 1490)
- implements: speckit/001-word-count-us1.md (SP 2437)
- context: specs/001-word-count/spec.md (SP 701)
- context: .specify/memory/constitution.md (SP 170)

## Build directory changes
- pyproject.toml
- tests/test_wordcount.py
- uv.lock
- wordcount.py

## Pre-build acceptance observation
- RED: f942d8e2-c563-52dc-8c65-374b24f1f62d (speckit/001-word-count-us1.md)
  intent: Measures scenario s1: empty standard input gives exactly `0\n` with exit code 0 (FR-001).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "f942d8e2-c563-52dc-8c65-374b24f1f62d.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: b2c87a5b-5926-53dd-8018-e0b1b9bad986 (speckit/001-word-count-us1.md)
  intent: Measures scenario s2: input of only spaces, tabs and line breaks gives exactly `0\n` (FR-002).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b2c87a5b-5926-53dd-8018-e0b1b9bad986.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: d45900a3-5b0a-5a49-a8c0-810f0b372327 (speckit/001-word-count-us1.md)
  intent: Measures scenario s3: multiple lines with repeated spaces and blank lines count as 5 words (FR-002).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d45900a3-5b0a-5a49-a8c0-810f0b372327.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: a712da59-7d57-5d67-b95f-a61780f3b6b3 (speckit/001-word-count-us1.md)
  intent: Measures scenario s4: a final word with no trailing newline is still counted, giving `2\n` (FR-002, SC-001).
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a712da59-7d57-5d67-b95f-a61780f3b6b3.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: b6a002a3-9423-5a70-b393-6c7edec98e58 (speckit/001-word-count-us1.md)
  intent: Measures FR-001 and the Non-ASCII edge case: standard input is decoded as UTF-8, so multibyte letters and symbols count as word characters, and the output is a base-10 integer followed by LF with exit 0.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b6a002a3-9423-5a70-b393-6c7edec98e58.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: c8198cd7-d94c-5078-81c5-788038de8a31 (speckit/001-word-count-us1.md)
  intent: Measures FR-002 closed-set acceptance: vertical tab, form feed, carriage return, tab, line feed and space each separate words, so the input yields 7 words.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c8198cd7-d94c-5078-81c5-788038de8a31.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: bfc91f02-29dd-5627-8510-a13a3786b0cb (speckit/001-word-count-us1.md)
  intent: Measures FR-002 closed-set exclusion: a non-breaking space (U+00A0) is not in the whitespace set, so `a<NBSP>b` is one word, not two.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "bfc91f02-29dd-5627-8510-a13a3786b0cb.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: a863faf9-2b55-5a51-861a-69456c8c9e09 (speckit/001-word-count-us1.md)
  intent: Measures FR-003 and the invalid-UTF-8 edge case: a byte that is not valid UTF-8 exits 3 with empty standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a863faf9-2b55-5a51-861a-69456c8c9e09.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: 949e5d78-a2e3-5bdf-8862-7846d2571979 (speckit/001-word-count-us1.md)
  intent: Measures FR-004: any command-line argument exits 2 with empty standard output, even when valid input is supplied.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "949e5d78-a2e3-5bdf-8862-7846d2571979.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root
- RED: 6758aa9a-d834-528b-a63c-40721e2a3108 (speckit/001-word-count-us1.md)
  intent: Measures SC-001: the count for the same words is identical with and without a final newline.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      ENTRY = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6758aa9a-d834-528b-a63c-40721e2a3108.py", line 4, in <module>
        assert os.path.isfile(ENTRY), "wordcount.py missing at application root"
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError: wordcount.py missing at application root

## Post-build programmatic acceptance
- PASS: f942d8e2-c563-52dc-8c65-374b24f1f62d (speckit/001-word-count-us1.md)
  intent: Measures scenario s1: empty standard input gives exactly `0\n` with exit code 0 (FR-001).
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b2c87a5b-5926-53dd-8018-e0b1b9bad986 (speckit/001-word-count-us1.md)
  intent: Measures scenario s2: input of only spaces, tabs and line breaks gives exactly `0\n` (FR-002).
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: d45900a3-5b0a-5a49-a8c0-810f0b372327 (speckit/001-word-count-us1.md)
  intent: Measures scenario s3: multiple lines with repeated spaces and blank lines count as 5 words (FR-002).
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a712da59-7d57-5d67-b95f-a61780f3b6b3 (speckit/001-word-count-us1.md)
  intent: Measures scenario s4: a final word with no trailing newline is still counted, giving `2\n` (FR-002, SC-001).
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: b6a002a3-9423-5a70-b393-6c7edec98e58 (speckit/001-word-count-us1.md)
  intent: Measures FR-001 and the Non-ASCII edge case: standard input is decoded as UTF-8, so multibyte letters and symbols count as word characters, and the output is a base-10 integer followed by LF with exit 0.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: c8198cd7-d94c-5078-81c5-788038de8a31 (speckit/001-word-count-us1.md)
  intent: Measures FR-002 closed-set acceptance: vertical tab, form feed, carriage return, tab, line feed and space each separate words, so the input yields 7 words.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: bfc91f02-29dd-5627-8510-a13a3786b0cb (speckit/001-word-count-us1.md)
  intent: Measures FR-002 closed-set exclusion: a non-breaking space (U+00A0) is not in the whitespace set, so `a<NBSP>b` is one word, not two.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: a863faf9-2b55-5a51-861a-69456c8c9e09 (speckit/001-word-count-us1.md)
  intent: Measures FR-003 and the invalid-UTF-8 edge case: a byte that is not valid UTF-8 exits 3 with empty standard output.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 949e5d78-a2e3-5bdf-8862-7846d2571979 (speckit/001-word-count-us1.md)
  intent: Measures FR-004: any command-line argument exits 2 with empty standard output, even when valid input is supplied.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0
- PASS: 6758aa9a-d834-528b-a63c-40721e2a3108 (speckit/001-word-count-us1.md)
  intent: Measures SC-001: the count for the same words is identical with and without a final newline.
  target interpreter: /home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261204.214135/build/.drydock-candidates/dd4bcbb6-a015-4dd2-b930-5f322f6e03b4/a1a3d667-4fa6-424a-b541-6fd80cb64bab/application/.venv/bin/python
  provisioning: not required
  return code: 0

## Build summary
The build directory has only `pyproject.toml` and no application code. No COMPASS.md was supplied, so the step's own specification and the constitution are the constraints. I'll write `wordcount.py` at the root with standard-library code only, then a pytest suite that runs the entry point as a subprocess.The argument check is duplicated between `main` and `run`. I'll make `run` report the diagnostic from the result instead.Next, the test suite. Every test runs the real entry point and asserts on exit status and the exact stdout bytes, not on stderr wording.Now I'll set up the project environment per the stack (`uv venv`, pytest as a dev dependency) and run the suite.Pytest found the parent `drydock/pyproject.toml` and inherited its `addopts`. I'll give the application its own pytest config so rootdir anchors here.All 23 tests pass. Next I'll run the spec's declared acceptance assertions verbatim from a scratch directory outside the application, since they are the Definition of Done.RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- tests/test_wordcount.py
- pyproject.toml
- uv.lock

SUMMARY:
Implemented User Story 1 (count words on standard input) as a standard-library-only Python 3.11 CLI at the application root, per the constitution.

- `wordcount.py` reads stdin as bytes and decodes strictly as UTF-8. A word is a maximal run of characters outside the six-member set (space, tab, LF, CR, VT, FF). I used an explicit character class rather than `str.split()` so that U+00A0 is not treated as a separator. Output is the count plus LF.
- Any argument exits 2 with empty stdout and a usage line on stderr. Invalid UTF-8 exits 3 with empty stdout and a diagnostic on stderr.
- `tests/test_wordcount.py` has 23 tests. Each runs the real entry point in a subprocess and asserts on the exit status and exact stdout bytes. They cover the four user-story scenarios, the FR-001 through FR-004 requirements, the Non-ASCII and invalid-UTF-8 edge cases, every whitespace member, the NBSP exclusion, boundaries (empty, single word, leading/trailing whitespace, 10,000 words), and the SC-001 final-newline invariance.
- `pyproject.toml` gained a `dev` dependency group with `pytest>=9.2.0` (added via `uv add --dev`), plus a `[tool.pytest.ini_options]` block. Without that block, pytest picked up the parent `drydock/pyproject.toml` and failed on an unrecognized `--maxprocesses` option.
- `uv.lock` was generated by `uv`.

Checks run:
- `uv venv .venv` then `.venv/bin/python -m pytest -q` → **23 passed**.
- The 11 declared acceptance assertions (s1–s4, fr001, fr002 members and nonmember, fr003, fr004, sc001), run verbatim from a scratch directory outside the application → **all passed**.

Choices I made:
- No COMPASS.md was supplied, so I applied only the step's own write scope (application root and tests) and did not touch the `sources/` assets or anything else.
- The stack asks for a copy of `check_environment.py` and a `require_environment` call before third-party imports. I did not add it, because the program has no third-party imports and the stack's check file was not in the build directory. Say if you want it added anyway.
- `.venv/` is not listed in `git status`, which suggests `uv` wrote its own ignore file inside it.
