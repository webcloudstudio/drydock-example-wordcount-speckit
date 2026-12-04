"""Count the words on standard input.

Usage: python wordcount.py < input

Reads all of standard input as UTF-8 and writes the number of words as a
base-10 integer followed by a line feed. A word is a maximal run of characters
none of which is whitespace, where whitespace is limited to space, tab, line
feed, carriage return, vertical tab and form feed.

Exit codes:
    0  success
    2  a command-line argument was supplied
    3  standard input is not valid UTF-8
"""

from __future__ import annotations

import re
import sys

EXIT_OK = 0
EXIT_ARGUMENT = 2
EXIT_INVALID_UTF8 = 3

# Only these six characters separate words. str.split() is deliberately not
# used because it also treats Unicode spaces such as U+00A0 as separators.
_WORD_PATTERN = re.compile(r"[^ \t\n\r\v\f]+")


def count_words(text: str) -> int:
    """Return the number of words in ``text``."""
    return len(_WORD_PATTERN.findall(text))


def main(argv: list[str], stdin_bytes: bytes) -> tuple[int, str]:
    """Run the tool logic and return ``(exit_code, stdout_text)``.

    Diagnostics are written to standard error by the caller ``run``; this
    function only decides the result.
    """
    if argv:
        return EXIT_ARGUMENT, ""
    try:
        text = stdin_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return EXIT_INVALID_UTF8, ""
    return EXIT_OK, f"{count_words(text)}\n"


def run() -> int:
    """Entry point: read the process arguments and standard input."""
    argv = sys.argv[1:]
    if argv:
        print("usage: python wordcount.py (takes no arguments)", file=sys.stderr)
        return EXIT_ARGUMENT

    stdin_bytes = sys.stdin.buffer.read()
    code, output = main(argv, stdin_bytes)
    if code == EXIT_INVALID_UTF8:
        print("error: standard input is not valid UTF-8", file=sys.stderr)
        return code
    sys.stdout.write(output)
    sys.stdout.flush()
    return code


if __name__ == "__main__":
    sys.exit(run())
