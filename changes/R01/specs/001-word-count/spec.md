# Feature Specification: Word Count

**Feature Branch**: `001-word-count`
**Created**: 2026-12-02
**Status**: Draft

## User Scenarios & Testing

### User Story 1 - Count the words on standard input (Priority: P1)

A user pipes text into the tool and reads the number of words.

**Acceptance Scenarios**:

1. **Given** empty standard input, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `0` followed by a newline and the exit code is 0.
2. **Given** standard input holding only spaces, tabs and line breaks, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `0` followed by a newline.
3. **Given** the input `one two`, a newline, `three  four`, two newlines, `five` and a newline, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `5` followed by a newline.
4. **Given** the input `alpha beta` with no final newline, **When** the user runs `python wordcount.py`, **Then** standard output is exactly `2` followed by a newline.

### User Story 2 - Count lines instead of words (Priority: P2)

A user passes `--lines` to count lines. A final line without a terminating newline still counts.

**Acceptance Scenarios**:

1. **Given** empty standard input, **When** the user runs `python wordcount.py --lines`, **Then** standard output is exactly `0` followed by a newline.
2. **Given** the input `a`, newline, `b`, newline, **When** the user runs `python wordcount.py --lines`, **Then** standard output is exactly `2` followed by a newline.
3. **Given** the input `a`, newline, `b` with no final newline, **When** the user runs `python wordcount.py --lines`, **Then** standard output is exactly `2` followed by a newline.
4. **Given** the input of a single newline, **When** the user runs `python wordcount.py --lines`, **Then** standard output is exactly `1` followed by a newline.
5. **Given** any input, **When** the user runs `python wordcount.py` without `--lines`, **Then** the word count is unchanged from User Story 1.

### Edge Cases

- Non-ASCII letters are part of words: `café naïve ☕` is three words.
- Input that is not valid UTF-8 is rejected.

## Requirements

### Functional Requirements

- **FR-001**: `python wordcount.py` reads all of standard input as UTF-8 and writes the number of words as a base-10 integer followed by LF. The exit code is 0.
- **FR-002**: A word is a maximal run of characters none of which is whitespace. Whitespace is space, tab, line feed, carriage return, vertical tab and form feed.
- **FR-003**: Input that is not valid UTF-8 exits 3 with empty standard output.
- **FR-004**: Any command-line argument other than a single `--lines` exits 2 with empty standard output. Diagnostics go to standard error.
- **FR-005**: `python wordcount.py --lines` writes the number of lines followed by LF: the number of LF characters in the input, plus one when the input is nonempty and does not end with LF. Carriage returns are ordinary characters. FR-003 applies unchanged.

## Success Criteria

- **SC-001**: The count is identical whether or not the input ends with a newline.
