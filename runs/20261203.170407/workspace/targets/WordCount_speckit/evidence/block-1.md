# Evidence: Block 1 · Service (block-1)

- block type: block
- date: 2026-12-03
- resulting state: closed/verified
- story points (combined assembled cost): 2844
- execution id: 20261203.170437.698Z-bca07991

## Stories built
- 001-word-count US1: Count the words on standard input (001-word-count-us1) [story]

## Missing context
- compass: COMPASS.md

## Stacked context
- stack: python_compact.md (SP 972)
- implements: speckit/001-word-count-us1.md (SP 1236)
- context: specs/001-word-count/spec.md (SP 457)
- context: .specify/memory/constitution.md (SP 111)

## Build directory changes
- tests/test_wordcount.py
- wordcount.py

## Pre-build acceptance observation
- RED: b77a60f9-478a-5f94-acaa-b1cfd37651c1 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exit code 0.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "b77a60f9-478a-5f94-acaa-b1cfd37651c1.py", line 11, in <module>
        assert result.stdout == b"0\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: aa293887-22f2-58d2-9ac3-1472b5c669b1 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking space, tab, and line-break-only input counts as zero.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "aa293887-22f2-58d2-9ac3-1472b5c669b1.py", line 11, in <module>
        assert result.stdout == b"0\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 98f38299-0963-53c2-b10b-1108c6b41fc9 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multi-line input produces exactly five words and one LF.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "98f38299-0963-53c2-b10b-1108c6b41fc9.py", line 11, in <module>
        assert result.stdout == b"5\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 3e37ef84-aef0-5c14-b558-243aacc2826c (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking input without a final newline produces the same count and exact LF-terminated output.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "3e37ef84-aef0-5c14-b558-243aacc2826c.py", line 11, in <module>
        assert result.stdout == b"2\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: c7f3bc9e-8f63-53c9-bdee-743f0d02c0f7 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-001 by checking UTF-8 input containing non-ASCII word characters is decoded and counted.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "c7f3bc9e-8f63-53c9-bdee-743f0d02c0f7.py", line 11, in <module>
        assert result.stdout == b"3\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: cc29b286-d301-5a22-b7ed-5fdfac2178ad (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-002 by checking carriage return, vertical tab, and form feed separate words, while non-breaking space outside the specified whitespace set remains within a word.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "cc29b286-d301-5a22-b7ed-5fdfac2178ad.py", line 11, in <module>
        assert result.stdout == b"4\n"
               ^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- RED: 85a4caf0-f464-55d0-83e5-f4d71ce73040 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-003 by checking invalid UTF-8 exits 3 and leaves standard output empty.>
  return code: 1
  stderr:
    --- drydock: values at failure ---
      result = CompletedProcess(args=['/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3', 'wordcount.py'], returncode=2, stdout=b'', stderr=b"/home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3: can't open file '/home/barlo/projects/drydock/uat/WordCount_speckit/runs/20261203.170407/build/.drydock-candidates/156218c3-580f-4374-9b32-3ceafd0f1f6d/142c2d04-d9a1-405f-ba46-e3b7db797746/application/word… (+50 chars)
    --- drydock: end values ---
    Traceback (most recent call last):
      File "85a4caf0-f464-55d0-83e5-f4d71ce73040.py", line 11, in <module>
        assert result.returncode == 3
               ^^^^^^^^^^^^^^^^^^^^^^
    AssertionError
- GREEN (prepassed): 06c67afe-4bc6-50b7-8abd-a619005adaaa (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-004 by checking any command-line argument exits 2, emits no standard output, and sends diagnostics to standard error.>
  return code: 0

## Post-build programmatic acceptance
- PASS: b77a60f9-478a-5f94-acaa-b1cfd37651c1 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s1 and FR-001 by checking empty input produces exactly `0\n` and exit code 0.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: aa293887-22f2-58d2-9ac3-1472b5c669b1 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s2 and FR-002 by checking space, tab, and line-break-only input counts as zero.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 98f38299-0963-53c2-b10b-1108c6b41fc9 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s3 by checking the specified multi-line input produces exactly five words and one LF.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 3e37ef84-aef0-5c14-b558-243aacc2826c (speckit/001-word-count-us1.md)
  intent: <Intent: Measures scenario 001-word-count-us1-s4 and SC-001 by checking input without a final newline produces the same count and exact LF-terminated output.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: c7f3bc9e-8f63-53c9-bdee-743f0d02c0f7 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-001 by checking UTF-8 input containing non-ASCII word characters is decoded and counted.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: cc29b286-d301-5a22-b7ed-5fdfac2178ad (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-002 by checking carriage return, vertical tab, and form feed separate words, while non-breaking space outside the specified whitespace set remains within a word.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- PASS: 85a4caf0-f464-55d0-83e5-f4d71ce73040 (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-003 by checking invalid UTF-8 exits 3 and leaves standard output empty.>
  target interpreter: /home/barlo/.local/share/uv/tools/drydock-sdd/bin/python3
  provisioning: not required
  return code: 0
- UNVERIFIED: 06c67afe-4bc6-50b7-8abd-a619005adaaa (speckit/001-word-count-us1.md)
  intent: <Intent: Measures FR-004 by checking any command-line argument exits 2, emits no standard output, and sends diagnostics to standard error.>
  provisioning: not required
  error: excluded check: PREBUILD_PASSES empty-tree

## Build summary
RESULT: SUCCESS

FILES CHANGED:
- wordcount.py
- tests/test_wordcount.py

SUMMARY:
Implemented the UTF-8 stdin word counter, including the specified whitespace set and error exit codes. Added eight CLI behavior tests; `pytest -q -c /dev/null tests/test_wordcount.py` passed (8 passed).

BLOCKERS:
- COMPASS.md and MANIFEST.md were absent from the build directory, so their path guardrails could not be inspected.
- `pytest -q` could not run because parent pytest configuration passed the unsupported `--maxprocesses=8` option.
