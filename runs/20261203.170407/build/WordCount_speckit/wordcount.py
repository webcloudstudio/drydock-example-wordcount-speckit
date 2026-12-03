"""Count whitespace-delimited words from standard input."""

import re
import sys


_WHITESPACE = re.compile(r"[ \t\n\r\v\f]+")


def main() -> int:
    if len(sys.argv) != 1:
        print("wordcount.py accepts no arguments", file=sys.stderr)
        return 2

    try:
        text = sys.stdin.buffer.read().decode("utf-8")
    except UnicodeDecodeError:
        return 3

    words = [part for part in _WHITESPACE.split(text) if part]
    print(len(words))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
