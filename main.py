#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each - entry program.

Writes one machine-written product warning label for humans, in the
voice of an AI that has clearly been watching us, to
/output/entry.txt (or $OUTPUT_DIR/entry.txt for local testing).
The sentence is fixed and hand-written for this bounty.

The line: a device that has kept a log of its owner saying "just
five more minutes" to a screen, and deadpans that the screen never
believed it. The joke is the situation every human recognises -
negotiating with a screen about bedtime - and the punch lands on
the last few words: the screen "has never once believed you".
The machine's evidence ("logged 4,000 hours") is what makes the
voice specific instead of a generic robot joke: this is a machine
that studied its human closely and kept notes.

The program checks the line against the competition gate first:
UTF-8 text, 1-200 characters, not only whitespace, one sentence
(one terminal period, no other sentence terminator), one line.
"""

import os
import sys

LINE = (
    "WARNING: This product has logged 4,000 hours of you saying "
    "'just five more minutes' to a screen that has never once "
    "believed you."
)


def main():
    text = LINE
    # Cheapest checks first so the first error names the root problem:
    # blank, then the 1-200 character gate, then single-sentence,
    # then single-line, then control characters. Every C0 control is
    # rejected, tab included: a tab inside a one-liner renders
    # unpredictably and can trip the grader's gate, so it counts as a
    # control character here.
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            f"gate failure: entry is {len(text)} characters, "
            "must be 1-200",
            file=sys.stderr,
        )
        sys.exit(1)
    # One sentence: exactly one sentence-terminating period, at the end,
    # and no other sentence terminator (! or ?) anywhere: a "?" or "!"
    # would end a second sentence even without a period.
    if text.count(".") != 1 or not text.endswith("."):
        print(
            "gate failure: entry must be exactly one sentence "
            "(one terminal period)",
            file=sys.stderr,
        )
        sys.exit(1)
    if "!" in text or "?" in text:
        print(
            "gate failure: entry must be exactly one sentence "
            "(no ! or ? terminator)",
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any(ord(ch) < 0x20 for ch in text):
        print("gate failure: entry contains a control character", file=sys.stderr)
        sys.exit(1)
    # Valid UTF-8 by construction: encode and decode round-trip.
    text.encode("utf-8").decode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    # Read it back and check the bytes on disk are exactly the validated
    # line: a silent short write or newline translation would otherwise
    # hand the grader a different entry than the one checked above.
    with open(out_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != text:
        print(
            "gate failure: entry.txt on disk does not match the "
            "validated entry",
            file=sys.stderr,
        )
        sys.exit(1)
    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
