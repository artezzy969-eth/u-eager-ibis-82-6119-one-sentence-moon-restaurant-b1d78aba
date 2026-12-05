#!/usr/bin/env python3
"""One-sentence Moon restaurant review entry.

Writes a single-sentence restaurant review of the Moon, as if just eaten
there, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

Python 3.13, standard library only.
"""

import os
import sys

# The review: one sentence, written for this entry.
REVIEW = (
    "The pianist plays beautifully, I am told, since the room carries no "
    "sound, but the food is genuinely good and I would book again "
    "tomorrow, provided the recital stays silent."
)

MAX_CHARS = 240


def is_single_sentence(text):
    """True when text holds exactly one sentence: one terminal full stop,
    at the end, and no other sentence-ending punctuation."""
    stripped = text.strip()
    if not stripped.endswith("."):
        return False
    body = stripped[:-1]
    return not any(mark in body for mark in ".!?")


def validate(text):
    """Return an error string when text breaks the entry gate, else None."""
    if not (1 <= len(text) <= MAX_CHARS):
        return f"entry must be 1-{MAX_CHARS} chars, got {len(text)}"
    if text != text.strip():
        return "entry must not be only whitespace"
    if not is_single_sentence(text):
        return "entry must be exactly one sentence"
    return None


def main():
    error = validate(REVIEW)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    line = REVIEW

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = f"{target}.tmp-{os.getpid()}"
    data = line.encode("utf-8")
    with open(tmp, "wb") as handle:
        handle.write(data)
        handle.flush()
        os.fsync(handle.fileno())
    os.chmod(tmp, 0o644)
    os.replace(tmp, target)
    # Flush the directory entry too, so the rename itself is durable.
    dir_fd = os.open(out_dir, os.O_RDONLY)
    try:
        os.fsync(dir_fd)
    finally:
        os.close(dir_fd)
    print(f"wrote {target} ({len(line)} chars, {len(data)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
