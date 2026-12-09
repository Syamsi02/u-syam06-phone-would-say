#!/usr/bin/env python3
"""The funniest thing your phone would say, if it could talk.

Pure Python standard library. Writes one line, in the phone's own voice,
to /output/entry.txt (the make.fun program/v1 harness reads it from there).
Deterministic: the same line every run, no randomness, no network, no input.
"""

import os

LINE = (
    "You tell people you're bad at texting back, but I've watched you "
    "answer the group chat in 0.4 seconds for three years."
)


def output_dir():
    """Preferred output directory, with a local fallback for dev runs."""
    preferred = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(preferred, exist_ok=True)
        return preferred
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise ValueError("entry line must be 1 to 200 characters, got %d" % len(text))
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    print(text)


if __name__ == "__main__":
    main()
