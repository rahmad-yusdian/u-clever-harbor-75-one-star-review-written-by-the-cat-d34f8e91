#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

make.fun bounty: u-clever-harbor-75-one-star-review-written-by-the-cat-d34f8e91

The entry is one short one-star review, in the voice of a house cat, of its
owner's work-from-home setup. The program writes that review to
/output/entry.txt. The sealed gate requires UTF-8 text of 1 to 130
characters, not only white space; the review below is 122 characters.

The program is fully deterministic: no network, no randomness, no input
files, no environment secrets. It only writes the review text.
"""

import os

REVIEW = (
    "One star. He stole my sunny chair, feeds me late, "
    "and types with the hands I sleep on. "
    "I sat on his keyboard. He moved ME."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = REVIEW.strip()
    assert 1 <= len(text) <= 130, "review must be 1-130 characters"
    assert text.strip(), "review must not be only white space"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: leave the file world-readable.
    os.chmod(OUTPUT_PATH, 0o644)
    # Read back and verify exactly what the judge will see.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "entry.txt does not match the review"
    assert "\n" not in written, "review must be a single line"


if __name__ == "__main__":
    main()
