"""Empty Mug, 3 PM: write one text message from an empty desk mug.

The program writes a single witty text (under 160 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt, defaulting to /output/entry.txt.
Standard library only.
"""

import os

TEXT = (
    "hi, your mug. it's 3pm, i'm empty, and the desk plant just "
    "offered me its water. please refill me before i accept "
    "charity from a fern."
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
