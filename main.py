"""The Printer's Defence: one line, spoken by the printer itself."""

import os

LINE = (
    "You fed me eighty pages with five minutes to the deadline. "
    "I'm not jammed \u2014 I'm chewing, and I only have the one mouth."
)


def main() -> None:
    # Gate: one line of 1-200 characters, family-friendly, no brands or links.
    assert 1 <= len(LINE) <= 200 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
