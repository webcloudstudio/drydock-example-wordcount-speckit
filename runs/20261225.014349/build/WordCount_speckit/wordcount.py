"""Count whitespace-delimited words from UTF-8 standard input."""

import sys


_WHITESPACE = " \t\n\r\v\f"


def main(argv: list[str] | None = None) -> int:
    """Run the word counter and return its process exit status."""
    arguments = sys.argv[1:] if argv is None else argv
    if arguments:
        print("wordcount.py: unexpected command-line argument", file=sys.stderr)
        return 2

    try:
        text = sys.stdin.buffer.read().decode("utf-8")
    except UnicodeDecodeError:
        print("wordcount.py: standard input is not valid UTF-8", file=sys.stderr)
        return 3

    count = _count(text)
    print(count)
    return 0


def _count(text: str) -> int:
    """Count runs separated by the specification's six whitespace characters."""
    return sum(bool(part) for part in text.translate(str.maketrans({c: " " for c in _WHITESPACE})).split(" "))


if __name__ == "__main__":
    raise SystemExit(main())
