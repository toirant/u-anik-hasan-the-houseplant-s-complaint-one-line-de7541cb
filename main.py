#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes exactly one text message to /output/entry.txt: the text a
houseplant sends its owner after a week without water.

The line: a dry, deadpan accusation. The plant is not begging for
water — it has noticed the owner watered the succulent instead.
The twist lands on the last word ("twice"), the plant's character
comes through in curling leaves and cracked soil, and the whole
thing reads like a real text, lowercase and fed up.
"""

import os

LINE = (
    "day 7. my leaves are curling, the soil's cracked, "
    "and you just watered the succulent. twice."
)

# The grader mounts /output; OUTPUT_PATH may be overridden only
# for local testing via the ENTRY_OUTPUT environment variable.
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 140:
        raise ValueError("entry must be 1-140 characters")
    if len(text.split()) > 20:
        raise ValueError("entry must be at most 20 words")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    # Read back what was written and confirm the gate holds.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written.strip() != text:
        raise ValueError("written entry does not match the line")
    if not 1 <= len(written.strip()) <= 140:
        raise ValueError("written entry failed the character gate")
    if len(written.strip().split()) > 20:
        raise ValueError("written entry failed the word gate")


if __name__ == "__main__":
    main()
