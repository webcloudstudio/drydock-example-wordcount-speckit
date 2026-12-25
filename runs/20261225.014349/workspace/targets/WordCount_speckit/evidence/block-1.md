# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-24
- resulting state: closed/verified
- story points (combined assembled cost): 2864
- execution id: 20261225.014419.493Z-7f6b3c92

## Stories built
- 001-word-count US1: Count the words on standard input (001-word-count-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 972)
- implements: speckit/001-word-count-us1.md (SP 1256)
- context: specs/001-word-count/spec.md (SP 457)
- context: .specify/memory/constitution.md (SP 111)

## Build directory changes
- tests/test_wordcount.py
- wordcount.py

## Pre-build acceptance observation
- RED: ec4d4488-c60e-58a3-8eef-1ae965b2c95b (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s1` and FR-001: empty standard input prints exactly `0` and LF, then exits successfully.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "ec4d4488-c60e-58a3-8eef-1ae965b2c95b.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: a7ce47b3-a322-53d3-ab44-67b46e21c1a7 (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s2` and FR-002: input containing only the listed whitespace characters counts as zero words.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a7ce47b3-a322-53d3-ab44-67b46e21c1a7.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: edd8689b-a22d-5db0-a546-1194a7eb732f (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s3` and FR-002: maximal runs separated by whitespace are counted as five words.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "edd8689b-a22d-5db0-a546-1194a7eb732f.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: b8c20eec-1d84-5465-b7a0-481a5021f40c (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s4` and SC-001: input without a final newline counts the same two words and prints LF.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b8c20eec-1d84-5465-b7a0-481a5021f40c.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 85cff7a2-ff53-588e-88d3-69c3a7a70aae (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-001 and the specification edge case that non-ASCII letters are part of words, while input is decoded as UTF-8.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "85cff7a2-ff53-588e-88d3-69c3a7a70aae.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: cb979a40-7e2d-52e1-9afd-a550769de0a1 (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-002's closed whitespace set: a non-breaking space is not one of the listed separators and remains part of the same word.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cb979a40-7e2d-52e1-9afd-a550769de0a1.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 47ceed4e-d4e2-5f78-918a-9a6cbcc14c53 (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-003: invalid UTF-8 exits with status 3 and emits no standard output.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "47ceed4e-d4e2-5f78-918a-9a6cbcc14c53.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: d05c9b1f-32a6-56b0-918a-0ada9a2c1851 (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-004: a command-line argument exits with status 2, leaves standard output empty, and sends any diagnostic to standard error.
  return code: 1
  stderr:
    --- drydock: values at failure ---
      entry = '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261225.014349/build/.drydock-candidates/f9db5b67-e745-4bbd-ae1c-d969c51ec933/b821099a-2516-4c9d-b743-6e2cbdf059a7/application/wordcount.py'
    --- drydock: end values ---
    Traceback (most recent call last):
      File "d05c9b1f-32a6-56b0-918a-0ada9a2c1851.py", line 6, in <module>
        assert os.path.isfile(entry)
               ^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: ec4d4488-c60e-58a3-8eef-1ae965b2c95b (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s1` and FR-001: empty standard input prints exactly `0` and LF, then exits successfully.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: a7ce47b3-a322-53d3-ab44-67b46e21c1a7 (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s2` and FR-002: input containing only the listed whitespace characters counts as zero words.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: edd8689b-a22d-5db0-a546-1194a7eb732f (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s3` and FR-002: maximal runs separated by whitespace are counted as five words.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: b8c20eec-1d84-5465-b7a0-481a5021f40c (speckit/001-word-count-us1.md)
  intent: Intent: Measures scenario `001-word-count-us1-s4` and SC-001: input without a final newline counts the same two words and prints LF.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 85cff7a2-ff53-588e-88d3-69c3a7a70aae (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-001 and the specification edge case that non-ASCII letters are part of words, while input is decoded as UTF-8.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: cb979a40-7e2d-52e1-9afd-a550769de0a1 (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-002's closed whitespace set: a non-breaking space is not one of the listed separators and remains part of the same word.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: 47ceed4e-d4e2-5f78-918a-9a6cbcc14c53 (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-003: invalid UTF-8 exits with status 3 and emits no standard output.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0
- PASS: d05c9b1f-32a6-56b0-918a-0ada9a2c1851 (speckit/001-word-count-us1.md)
  intent: Intent: Measures FR-004: a command-line argument exits with status 2, leaves standard output empty, and sends any diagnostic to standard error.
  target interpreter: /home/barlo/projects/drydock/.venv/bin/python3
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- `wordcount.py`
- `tests/test_wordcount.py`

SUMMARY:
Implemented UTF-8 input counting with the specified six whitespace separators, exit codes, and output format. All 8 project tests passed with `pytest -o addopts= -q`. The direct `pytest -q` command could not run because the parent pytest configuration supplies unsupported `--maxprocesses=8`.

BLOCKERS:
- `COMPASS.md` and `MANIFEST.md` were absent from the build directory.
