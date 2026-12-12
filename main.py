"""Write one funny line: the Wi-Fi router's excuse for dropping the connection."""

import os
import sys

LINE = (
    "I dropped you because 47 devices, a 2009 printer and the neighbour's "
    "microwave all wanted me at once \u2014 I'm a router with blinking lights, "
    "not a family therapist."
)


def validate_line(line: str) -> str:
    """Gate: one line, 1-200 characters, no newlines."""
    if not line.strip() or len(line) > 200 or "\n" in line:
        raise ValueError("line must be a single line of 1-200 chars")
    return line


def main() -> None:
    validate_line(LINE)
    output_dir = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
