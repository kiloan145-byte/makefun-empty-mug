"""Empty Mug, 3 PM: write one text message from an empty desk mug.

The program writes a single witty text (under 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.

Rebuild angle: the mug is not just begging, it is about to defect
to a rival owner.
A named rival (Dave from accounting) has already claimed it in
Sharpie, so the owner loses the mug permanently unless the refill
lands by 3:05. Empty since 11 makes the neglect counted, and the
threat lands in the final word.
"""

import os

TEXT = (
    "hi, your mug. it's 3pm, empty since 11, and Dave from "
    "accounting already wrote his name on my bottom in Sharpie. "
    "refill me by 3:05 or i'm his permanently."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160 and TEXT.strip()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
