"""One Word Monday — the entry is a single word: oof.

The program writes exactly one word to /output/entry.txt and nothing else:
no trailing newline, no whitespace, no extra text. It then validates the
file against the competition gate (UTF-8 text, 1 to 16 characters, not only
white space, exactly one word) and re-reads it to prove the bytes on disk
are the bytes it meant to write.

Stdlib only. Deterministic: the same word every run.
"""

import os
import sys
import unicodedata

WORD = "oof"
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = WORD

    # The gate: 1 to 16 characters, not only white space, exactly one word.
    if not 1 <= len(text) <= 16:
        print(f"invalid: word is {len(text)} characters, gate needs 1-16",
              file=sys.stderr)
        return 1
    if not text.strip():
        print("invalid: word is only white space", file=sys.stderr)
        return 1
    if any(ch.isspace() for ch in text):
        print("invalid: word contains white space", file=sys.stderr)
        return 1
    if len(text.split()) != 1:
        print("invalid: not exactly one word", file=sys.stderr)
        return 1
    if any(unicodedata.category(ch).startswith("C") for ch in text):
        print("invalid: word contains a control character", file=sys.stderr)
        return 1
    if not any(ch.isalpha() for ch in text):
        print("invalid: word has no letter in it", file=sys.stderr)
        return 1

    data = text.encode("utf-8")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "wb") as fh:
        fh.write(data)

    # Re-read the file and prove the bytes match what was written.
    with open(OUTPUT_PATH, "rb") as fh:
        on_disk = fh.read()
    if on_disk != data:
        print("invalid: bytes on disk do not match the word", file=sys.stderr)
        return 1
    if on_disk.decode("utf-8") != text:
        print("invalid: file is not the word as UTF-8", file=sys.stderr)
        return 1

    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
