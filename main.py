#!/usr/bin/env python3
"""The Headline From Crypto's Last Day — make.fun text bounty entry.

Writes one newspaper headline from crypto's last day to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, Python standard library only. Self-verifies the entry
against the same rules the sealed scorer applies: UTF-8 text,
1-200 characters, a single line, not whitespace-only. Every problem
found is reported at once; the program exits non-zero on any failure,
and re-reads the written file to confirm it matches the entry
exactly.

The headline is the champion of a 16-candidate internal tournament,
judged pairwise against the published judge brief in weight order
(on-subject, funniest, sharpest, real-headline voice, one line).
See TOURNAMENT.md for the full bracket. The entry is 67 characters:
verified by running this program, not counted by hand.
"""

import os
import sys

ENTRY = (
    "CRYPTO DEAD AT 17: 'IT WAS A PONZI ALL ALONG,' "
    "SAYS GRIEVING WALLET"
)

# Characters that would break the entry out of a single line. Besides
# the usual newline and carriage return this covers the other Unicode
# line/paragraph separators, so a stray exotic separator cannot slip
# through as a "single line" that a reader or scorer splits in two.
LINE_BREAKS = ("\n", "\r", "\x0b", "\x0c", "\x85", "\u2028", "\u2029")


def verify_entry(text):
    """Check one entry text against the gate rules.

    Returns a list of every problem found (empty list means valid).
    All checks run even after a failure, so one run reports the whole
    diagnosis instead of making the caller fix problems one at a time.
    The function is pure: no I/O, no globals, so it can validate the
    in-memory entry and, unchanged, the text read back from disk.
    """
    problems = []

    if not isinstance(text, str):
        return ["entry must be str, got " + type(text).__name__]

    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        # A lone surrogate (e.g. "\\ud800") counts in len() but cannot
        # be encoded; the gate requires real UTF-8 text, so it fails.
        problems.append("entry is not valid UTF-8: " + str(exc))

    if not 1 <= len(text) <= 200:
        problems.append(
            "entry is %d characters, must be 1-200" % len(text)
        )

    broken = [ch for ch in LINE_BREAKS if ch in text]
    if broken:
        problems.append(
            "entry must be a single line, but contains line break(s): "
            + ", ".join(repr(ch) for ch in broken)
        )

    if text.strip() == "":
        problems.append("entry must not be only white space")

    return problems


def main():
    """Write the entry and confirm the written bytes match it."""
    problems = verify_entry(ENTRY)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1

    out_arg = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    # MAKEFUN_OUTPUT_DIR names a directory in the harness; accept a
    # full file path too, so local runs behave the same either way.
    if out_arg.endswith(".txt"):
        target = out_arg
        directory = os.path.dirname(target) or "."
    else:
        directory = out_arg
        target = os.path.join(directory, "entry.txt")
    os.makedirs(directory, exist_ok=True)

    with open(target, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)

    with open(target, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY:
        print("error: written entry.txt differs from ENTRY", file=sys.stderr)
        return 1

    print("OK: wrote %d-char entry to %s" % (len(ENTRY), target))
    return 0


if __name__ == "__main__":
    sys.exit(main())
