#!/usr/bin/env python3
"""Funniest Error Message for Real Life.

Writes one single-sentence error message for an everyday human problem,
complete with a realistic error code, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt) and prints it. The gate needs UTF-8 text
of 1-180 characters, one sentence, at most 25 words.
"""

import os

MESSAGE = (
    "Error 408: Wake-up request timed out after 9 snoozes, "
    "so your alarm has filed for emancipation."
)


def main():
    text = MESSAGE.strip()
    assert 1 <= len(text) <= 180, f"message is {len(text)} chars, must be 1-180"
    words = text.split()
    assert text.count(".") == 1, "message must be a single sentence"
    assert len(words) <= 25, "message must be at most 25 words"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
