#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You entry.

Deadpan verdict from a battery at its last 3%: it endured the
tabs, the doomscrolling, and the fridge flashlight checks.
"""

import os

ENTRY = (
    "I survived your 47 open tabs, 2 a.m. doomscrolling and "
    "flashlight-in-fridge checks; at 3%, I'm not dying, I'm resigning."
)

# The sealed gate accepts at most 200 characters and 25 words.
LIMIT = 200
WORD_LIMIT = 25


def main() -> None:
    entry = ENTRY.strip()
    assert 1 <= len(entry) <= LIMIT, f"entry length {len(entry)} outside 1..{LIMIT}"
    assert "\n" not in entry, "the verdict must stay on one line"
    words = len(entry.split())
    assert words <= WORD_LIMIT, f"entry has {words} words, over the {WORD_LIMIT}-word cap"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(f"entry.txt written: {len(entry)} characters, {words} words")


if __name__ == "__main__":
    main()
