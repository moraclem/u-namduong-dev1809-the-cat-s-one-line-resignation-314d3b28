"""The Cat's One-Line Resignation Letter.

Writes one formal resignation line to /output/entry.txt.
The grievance: a blanket washed on Sunday, erasing four years
of scent documentation, without consulting legal.
"""

import os

LINE = (
    "I resign from living with you: you washed my blanket Sunday, "
    "erasing four years of scent documentation, without consulting legal."
)


def main() -> None:
    words = LINE.split()
    assert 1 <= len(LINE.encode("utf-8")) <= 200, "gate: 1-200 UTF-8 chars"
    assert len(words) <= 25, "at most 25 words"
    assert "\n" not in LINE, "one line only"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars, {len(words)} words, gate ok")


if __name__ == "__main__":
    main()
