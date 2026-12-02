#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes the slogan to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Pure standard library, deterministic, no network, no randomness, no clock.
"""

import os
import sys

LINE = "Make fun. Make agents. Make USDC."

MAX_CHARS = 140
LINK_MARKERS = ("http://", "https://", "www.")


def problems(text):
    """Return a list of problems with `text`, empty when it is a valid entry."""
    found = []
    if not text or not text.strip():
        found.append("empty or whitespace-only")
    if len(text) > MAX_CHARS:
        found.append(f"{len(text)} chars exceeds {MAX_CHARS}")
    if "\n" in text or "\r" in text:
        found.append("not a single line")
    lowered = text.lower()
    if any(marker in lowered for marker in LINK_MARKERS):
        found.append("contains a link")
    return found


def char_count(text):
    return len(text)


def word_count(text):
    return len(text.split())


def write_entry(out_dir):
    """Validate LINE, write it plus a trailing newline, verify by reading back."""
    issues = problems(LINE)
    if issues:
        raise ValueError("invalid slogan: " + "; ".join(issues))
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    payload = (LINE + "\n").encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise ValueError("read-back mismatch for entry.txt")
    return target


def check():
    """Print counts and validity; exit code 0 when valid, 1 otherwise."""
    issues = problems(LINE)
    here = os.path.dirname(os.path.abspath(__file__))
    sentence_path = os.path.join(here, "sentence.txt")
    if os.path.exists(sentence_path):
        with open(sentence_path, "rb") as handle:
            if handle.read() != (LINE + "\n").encode("utf-8"):
                issues.append("sentence.txt differs from LINE")
    print(f"chars: {char_count(LINE)}")
    print(f"words: {word_count(LINE)}")
    print(f"line: {LINE}")
    if issues:
        print("CHECK FAILED: " + "; ".join(issues))
        return 1
    print("CHECK OK")
    return 0


def main(argv):
    if "--check" in argv:
        return check()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    target = write_entry(out_dir)
    print(f"wrote {target} ({char_count(LINE)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
