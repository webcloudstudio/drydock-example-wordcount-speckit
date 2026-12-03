"""WordCount_speckit cases: word count on stdin and the R01 lines mode. Hand-authored."""

from harness import NEUTRAL, PRESERVE

ENTRY = "wordcount.py"
MULTI = b"one two\nthree  four\n\nfive\n"


def baseline(o):
    def case(cid, stdin, code, stdout, args=()):
        o.expect(cid, list(args), cwd=o.scratch(cid), stdin=stdin, code=code, stdout=stdout)

    case("B01", b"", 0, b"0\n")
    case("B02", b" \t\n\n  \r\n\x0b\x0c", 0, b"0\n")
    case("B03", MULTI, 0, b"5\n")
    case("B04", b"alpha beta", 0, b"2\n")
    case("B05", "café naïve ☕\n".encode(), 0, b"3\n")
    case("B06", b"ok \xff\xfe", 3, b"")
    case("B07", b"x", 2, b"", args=["extra"])
    case("B08", "a b c d e\x1cf\x85g\n".encode(), 0, b"3\n")


def delta(o):
    def case(cid, stdin, code, stdout, args=("--lines",), **kind):
        o.expect(cid, list(args), cwd=o.scratch(cid), stdin=stdin, code=code, stdout=stdout,
                 **kind)

    case("D01", b"", 0, b"0\n")
    case("D02", b"a\nb\n", 0, b"2\n")
    case("D03", b"a\nb", 0, b"2\n")
    case("D04", b"\n", 0, b"1\n")
    case("D05", MULTI, 0, b"5\n", args=(), kind=PRESERVE)
    case("D06", b"a\r\nb\r\n", 0, b"2\n")
    case("D07", b"ok \xff", 3, b"")
    case("D08", b"a\n", 2, b"", args=("--lines", "extra"), kind=NEUTRAL)
