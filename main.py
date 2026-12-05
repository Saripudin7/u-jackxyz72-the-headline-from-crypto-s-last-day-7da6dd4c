#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes a single original newspaper headline about crypto's last day
to /output/entry.txt. Python standard library only.
"""

import os
import sys

HEADLINE = "BITCOIN HITS ZERO; INVESTORS INSIST IT'S STILL EARLY"

OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Gate check, mirroring the competition gate: UTF-8 text of
    1 to 200 characters, not only white space, exactly one line."""
    if not isinstance(text, str):
        return "headline is not a string"
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        return "headline must be %d to %d characters, got %d" % (
            MIN_CHARS,
            MAX_CHARS,
            len(text),
        )
    if not text.strip():
        return "headline must not be only white space"
    if "\n" in text or "\r" in text:
        return "headline must be a single line"
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        return "headline is not valid UTF-8: %s" % exc
    return None


def main():
    error = validate(HEADLINE)
    if error is not None:
        print("invalid headline: %s" % error, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(HEADLINE + "\n")

    # Re-read and verify what landed on disk matches the headline
    # byte for byte, so a silent write failure can never pass.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != HEADLINE + "\n":
        print("verification failed: file content does not match headline",
              file=sys.stderr)
        return 1

    print("wrote %d characters to %s" % (len(HEADLINE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
