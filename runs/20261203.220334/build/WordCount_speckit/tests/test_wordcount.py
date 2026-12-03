"""Behavior tests for the wordcount command-line program."""

import subprocess
import sys

import pytest


@pytest.mark.parametrize(
    ("input_bytes", "expected"),
    [
        (b"", b"0\n"),
        (b" \t\n \t\n", b"0\n"),
        (b"one two\nthree  four\n\nfive\n", b"5\n"),
        (b"alpha beta", b"2\n"),
        ("café naïve ☕".encode("utf-8"), b"3\n"),
        ("a\rb\vc\fd\u00a0e".encode("utf-8"), b"4\n"),
    ],
)
def test_counts_words_from_stdin(input_bytes: bytes, expected: bytes) -> None:
    result = subprocess.run(
        [sys.executable, "wordcount.py"], input=input_bytes, capture_output=True
    )
    assert result.stdout == expected
    assert result.returncode == 0


def test_rejects_invalid_utf8_without_stdout() -> None:
    result = subprocess.run(
        [sys.executable, "wordcount.py"], input=b"\xff", capture_output=True
    )
    assert result.stdout == b""
    assert result.returncode == 3


def test_rejects_arguments_without_stdout() -> None:
    result = subprocess.run(
        [sys.executable, "wordcount.py", "unexpected"],
        input=b"one",
        capture_output=True,
    )
    assert result.stdout == b""
    assert result.returncode == 2
    assert result.stderr != b""
