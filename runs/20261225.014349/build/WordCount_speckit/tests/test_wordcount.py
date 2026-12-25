import subprocess
import sys
from pathlib import Path


ENTRY = Path(__file__).resolve().parents[1] / "wordcount.py"


def run_cli(data: bytes, *arguments: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, str(ENTRY), *arguments],
        input=data,
        capture_output=True,
        check=False,
    )


def test_empty_input_prints_zero_and_lf():
    result = run_cli(b"")
    assert (result.stdout, result.returncode) == (b"0\n", 0)


def test_specified_whitespace_only_input_prints_zero():
    result = run_cli(b" \t\n\r\v\f")
    assert (result.stdout, result.returncode) == (b"0\n", 0)


def test_multiple_words_across_lines_are_counted():
    result = run_cli(b"one two\nthree  four\n\nfive\n")
    assert (result.stdout, result.returncode) == (b"5\n", 0)


def test_missing_final_newline_does_not_change_count():
    result = run_cli(b"alpha beta")
    assert (result.stdout, result.returncode) == (b"2\n", 0)


def test_utf8_non_ascii_characters_are_word_content():
    result = run_cli("café naïve ☕".encode("utf-8"))
    assert (result.stdout, result.returncode) == (b"3\n", 0)


def test_nonbreaking_space_is_not_a_separator():
    result = run_cli("one\u00a0two".encode("utf-8"))
    assert (result.stdout, result.returncode) == (b"1\n", 0)


def test_invalid_utf8_returns_three_without_stdout():
    result = run_cli(b"\xff")
    assert (result.stdout, result.returncode) == (b"", 3)
    assert result.stderr


def test_argument_returns_two_without_stdout():
    result = run_cli(b"", "unexpected")
    assert (result.stdout, result.returncode) == (b"", 2)
    assert result.stderr
