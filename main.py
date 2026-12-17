"""Your Pillow Texts You at Midnight — make.fun bounty entry.

Writes one line (<=140 chars, ending with a period) to /output/entry.txt:
the midnight text from the thing you sleep on.
"""

import os

LINE = (
    "u up? you've cried, drooled, and confessed into me for years. "
    "i'm not a pillow anymore, i'm evidence."
)


def main() -> None:
    # Gate: UTF-8 text, 1-140 characters, punchline lands before the period.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.endswith(".") and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
