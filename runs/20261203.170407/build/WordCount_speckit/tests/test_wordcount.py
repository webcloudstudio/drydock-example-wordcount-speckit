"""Command-line behavior for wordcount."""

import subprocess
import sys


def run_wordcount(input_bytes: bytes, *arguments: str) -> subprocess.CompletedProcess[bytes]:
    return subprocess.run(
        [sys.executable, "wordcount.py", *arguments],
        input=input_bytes,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )


def test_empty_input_counts_zero() -> None:
    result = run_wordcount(b"")
    assert result.stdout == b"0\n"
    assert result.returncode == 0


def test_whitespace_only_input_counts_zero() -> None:
    result = run_wordcount(b" \t\n\r\n")
    assert result.stdout == b"0\n"


def test_multiline_input_counts_words() -> None:
    result = run_wordcount(b"one two\nthree  four\n\nfive\n")
    assert result.stdout == b"5\n"


def test_missing_final_newline_does_not_change_count() -> None:
    result = run_wordcount(b"alpha beta")
    assert result.stdout == b"2\n"


def test_utf8_non_ascii_word_characters_are_counted() -> None:
    result = run_wordcount("café naïve ☕".encode("utf-8"))
    assert result.stdout == b"3\n"
    assert result.returncode == 0


def test_only_declared_whitespace_separates_words() -> None:
    result = run_wordcount("a\rb\vc\fd\u00a0e".encode("utf-8"))
    assert result.stdout == b"4\n"


def test_invalid_utf8_is_rejected_without_output() -> None:
    result = run_wordcount(b"\xff")
    assert result.returncode == 3
    assert result.stdout == b""


def test_arguments_are_rejected_without_output() -> None:
    result = run_wordcount(b"word", "unexpected")
    assert result.returncode == 2
    assert result.stdout == b""
    assert result.stderr != b""
