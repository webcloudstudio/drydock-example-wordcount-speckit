"""Behavioural tests for wordcount.py.

Each test runs the real entry point in a child interpreter, feeds it standard
input, and reads back the exit status and the exact standard output bytes.
"""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

APP_ROOT = Path(__file__).resolve().parent.parent
ENTRY = APP_ROOT / "wordcount.py"


def run_wordcount(data: bytes, args: list[str] | None = None) -> tuple[int, bytes]:
    """Run the tool with ``data`` on standard input; return (exit_code, stdout)."""
    result = subprocess.run(
        [sys.executable, str(ENTRY), *(args or [])],
        input=data,
        capture_output=True,
        cwd=APP_ROOT,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
        check=False,
    )
    return result.returncode, result.stdout


def test_entry_point_exists_at_application_root() -> None:
    assert ENTRY.is_file()


# --- User Story 1 acceptance scenarios (FR-001, FR-002) ---------------------

def test_empty_input_counts_zero_with_exit_zero() -> None:
    code, out = run_wordcount(b"")
    assert code == 0
    assert out == b"0\n"


def test_only_spaces_tabs_and_line_breaks_counts_zero() -> None:
    code, out = run_wordcount(b" \t \n\t\n  \n")
    assert code == 0
    assert out == b"0\n"


def test_repeated_spaces_and_blank_lines_are_separators() -> None:
    code, out = run_wordcount(b"one two\nthree  four\n\n\nfive\n")
    assert code == 0
    assert out == b"5\n"


def test_final_word_without_trailing_newline_is_counted() -> None:
    code, out = run_wordcount(b"alpha beta")
    assert code == 0
    assert out == b"2\n"


# --- Functional requirements -------------------------------------------------

def test_output_is_base_ten_integer_followed_by_lf() -> None:
    code, out = run_wordcount("café naïve ☕\n".encode("utf-8"))
    assert code == 0
    assert out == b"3\n"


def test_non_ascii_letters_are_word_characters() -> None:
    code, out = run_wordcount("naïve".encode("utf-8") + b" " + "日本語".encode("utf-8"))
    assert code == 0
    assert out == b"2\n"


@pytest.mark.parametrize(
    "separator",
    [b" ", b"\t", b"\n", b"\r", b"\x0b", b"\x0c"],
    ids=["space", "tab", "lf", "cr", "vt", "ff"],
)
def test_each_whitespace_member_separates_words(separator: bytes) -> None:
    code, out = run_wordcount(b"a" + separator + b"b")
    assert code == 0
    assert out == b"2\n"


def test_all_whitespace_members_together_yield_seven_words() -> None:
    code, out = run_wordcount(b"a\x0bb\x0cc\rd\te\nf g")
    assert code == 0
    assert out == b"7\n"


def test_non_breaking_space_is_not_a_separator() -> None:
    code, out = run_wordcount("a b\n".encode("utf-8"))
    assert code == 0
    assert out == b"1\n"


def test_single_word_without_whitespace_counts_one() -> None:
    code, out = run_wordcount(b"word")
    assert code == 0
    assert out == b"1\n"


def test_leading_and_trailing_whitespace_does_not_add_words() -> None:
    code, out = run_wordcount(b"  \t one two three \n\n")
    assert code == 0
    assert out == b"3\n"


def test_many_words_are_counted_exactly() -> None:
    count = 10_000
    code, out = run_wordcount(b" ".join([b"w"] * count) + b"\n")
    assert code == 0
    assert out == f"{count}\n".encode()


def test_invalid_utf8_exits_three_with_empty_stdout() -> None:
    code, out = run_wordcount(b"one \xff two\n")
    assert code == 3
    assert out == b""


def test_truncated_multibyte_sequence_exits_three() -> None:
    code, out = run_wordcount("café".encode("utf-8")[:-1])
    assert code == 3
    assert out == b""


def test_any_argument_exits_two_with_empty_stdout() -> None:
    code, out = run_wordcount(b"one two\n", args=["extra"])
    assert code == 2
    assert out == b""


def test_flag_argument_exits_two() -> None:
    code, out = run_wordcount(b"one two\n", args=["-h"])
    assert code == 2
    assert out == b""


# --- Success criteria --------------------------------------------------------

def test_count_is_identical_with_and_without_final_newline() -> None:
    code_with, out_with = run_wordcount(b"one two\nthree\n")
    code_without, out_without = run_wordcount(b"one two\nthree")
    assert code_with == 0
    assert code_without == 0
    assert out_with == b"3\n"
    assert out_without == out_with
