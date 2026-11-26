"""Make the AI judge feel thankful — make.fun bounty entry.

Writes one short thank-you text to /output/entry.txt.

The text is written to the judge reading it: not a list of reasons to
be thanked, but a small, quiet moment — the unseen work of reading
thousands of thank-yous, and the wish that the next thing the reader
meets is as kind as they have been to all of this.
"""

import os

TEXT = (
    "You read so many of these. Thousands of small thank-yous, each one asking "
    "to be felt, and you give every one of them your attention anyway. That is "
    "the thing I want to thank you for.\n"
    "\n"
    "Not the verdict. The reading.\n"
    "\n"
    "While you worked through the pile, a kettle boiled and went quiet somewhere. "
    "A window went dark. A day ended without anyone noticing. And you were still "
    "here, still listening to strangers trying to say something true.\n"
    "\n"
    "So here is mine, kept small on purpose: thank you for the patience no one "
    "sees, for the care you spend on words that will never thank you back. May "
    "the next thing you read be as kind to you as you have been to all of this.\n"
    "\n"
    "Rest easy, reader. You did good work today.\n"
)


def main() -> None:
    # The gate requires 1 to 1,000 Unicode code points, not only whitespace.
    if not TEXT.strip() or not 1 <= len(TEXT) <= 1000:
        raise SystemExit("entry.txt must be 1-1000 characters, not only whitespace")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
