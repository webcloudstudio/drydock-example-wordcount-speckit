# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 2765
- execution id: 20261203.220401.782Z-b7278ff9

## Stories built
- 001-word-count US1: Count the words on standard input (001-word-count-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 972)
- implements: speckit/001-word-count-us1.md (SP 1157)
- context: specs/001-word-count/spec.md (SP 457)
- context: .specify/memory/constitution.md (SP 111)

## Build directory changes
- tests/test_wordcount.py
- wordcount.py

## Pre-build acceptance observation
- RED: a2435ca4-fb8b-57a2-a820-3afa1c90d6ed (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exits successfully.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "a2435ca4-fb8b-57a2-a820-3afa1c90d6ed.py", line 10, in <module>
        assert result.stdout == b"0\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 4e4d8e61-62a7-5c6d-957e-62fc294b4f63 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking spaces, tabs, and line breaks count as no words.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "4e4d8e61-62a7-5c6d-957e-62fc294b4f63.py", line 10, in <module>
        assert result.stdout == b"0\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: da7f6459-5112-5a49-8bd7-6edb72816ef8 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multiline input produces exactly five words.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "da7f6459-5112-5a49-8bd7-6edb72816ef8.py", line 10, in <module>
        assert result.stdout == b"5\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 3a9d50dc-1af5-5790-b6f9-ed02eb42da7e (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking an input without a final newline produces exactly two words.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3a9d50dc-1af5-5790-b6f9-ed02eb42da7e.py", line 10, in <module>
        assert result.stdout == b"2\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 7ba4cb88-a716-56bb-9742-a8601836d04f (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-002 by checking every listed whitespace character separates words and a non-breaking space outside the exhaustive set remains part of a word.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "7ba4cb88-a716-56bb-9742-a8601836d04f.py", line 10, in <module>
        assert result.stdout == b"4\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 9c9aa8a2-4fb3-587b-bc72-b65b9a368f36 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-003 by checking invalid UTF-8 exits with status 3 and emits no standard output.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "9c9aa8a2-4fb3-587b-bc72-b65b9a368f36.py", line 10, in <module>
        assert result.returncode == 3
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 44ccc879-367a-58c5-a4ad-32f64534a03e (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-004 by checking any command-line argument exits with status 2, emits no standard output, and writes a diagnostic to standard error.>
  return code: 0
- RED: 6871e08c-b59c-5669-ab4f-82cada84fe2e (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-001 and the non-ASCII edge case by checking UTF-8 input containing non-ASCII letters and a symbol is counted as three words.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.220334/build/.drydock-candidates/78eb38dd-d3e4-40f5-a9e1-26baf6dae603/11b127c2-368e-48bc-ae44-a573e20bef0c/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "6871e08c-b59c-5669-ab4f-82cada84fe2e.py", line 10, in <module>
        assert result.stdout == b"3\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError

## Post-build programmatic acceptance
- PASS: a2435ca4-fb8b-57a2-a820-3afa1c90d6ed (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exits successfully.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 4e4d8e61-62a7-5c6d-957e-62fc294b4f63 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking spaces, tabs, and line breaks count as no words.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: da7f6459-5112-5a49-8bd7-6edb72816ef8 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multiline input produces exactly five words.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 3a9d50dc-1af5-5790-b6f9-ed02eb42da7e (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking an input without a final newline produces exactly two words.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 7ba4cb88-a716-56bb-9742-a8601836d04f (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-002 by checking every listed whitespace character separates words and a non-breaking space outside the exhaustive set remains part of a word.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 9c9aa8a2-4fb3-587b-bc72-b65b9a368f36 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-003 by checking invalid UTF-8 exits with status 3 and emits no standard output.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- UNVERIFIED: 44ccc879-367a-58c5-a4ad-32f64534a03e (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-004 by checking any command-line argument exits with status 2, emits no standard output, and writes a diagnostic to standard error.>
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree
- PASS: 6871e08c-b59c-5669-ab4f-82cada84fe2e (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-001 and the non-ASCII edge case by checking UTF-8 input containing non-ASCII letters and a symbol is counted as three words.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- tests/test_wordcount.py

SUMMARY:
Implemented the stdin word counter with the specified six whitespace separators, UTF-8 and argument error codes, and exact output. Added tests for all acceptance scenarios and edge cases. `pytest -c /tmp/pytest-wordcount.ini --rootdir=. -q tests` passed: 8 tests. The standard `pytest -q` command was blocked by a parent pytest configuration requesting unavailable `pytest-xdist` options.

BLOCKERS:
- None
