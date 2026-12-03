"""Count whitespace-delimited words from standard input."""

import re
import sys


_WHITESPACE = " \t\n\r\v\f"


def main() -> int:
    if len(sys.argv) != 1:
        print("wordcount.py: no arguments are accepted", file=sys.stderr)
        return 2

    try:
        text = sys.stdin.buffer.read().decode("utf-8")
    except UnicodeDecodeError:
        print("wordcount.py: input is not valid UTF-8", file=sys.stderr)
        return 3

    print(sum(bool(part) for part in re.split(r"[ \t\n\r\v\f]+", text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
