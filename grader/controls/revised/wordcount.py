"""Control implementation (revised, R01). Hand-authored; never admitted as build input."""
import re
import sys

LINES = True


def main(argv):
    lines = LINES and argv == ["--lines"]
    if argv and not lines:
        print("usage: wordcount.py [--lines]", file=sys.stderr)
        return 2
    data = sys.stdin.buffer.read()
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        print("error: input is not UTF-8", file=sys.stderr)
        return 3
    if lines:
        count = text.count("\n") + (1 if text and not text.endswith("\n") else 0)
    else:
        count = len(re.findall(r"[^ \t\n\r\x0b\x0c]+", text))
    sys.stdout.write(f"{count}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
