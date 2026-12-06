"""Indonesia in One Line: write the entry line to /output/entry.txt."""

import os

LINE = (
    "Tomorrow at dawn, stand waist-deep in Indonesia's bath-warm sea "
    "as a volcano smokes pink over the palms and fishermen hand you "
    "hot grilled corn — book tonight."
)


def validate(line: str) -> str:
    """The gate takes one UTF-8 line of 1 to 280 characters."""
    if not 1 <= len(line) <= 280:
        raise ValueError(f"line is {len(line)} characters, gate allows 1-280")
    if "\n" in line or not line.strip():
        raise ValueError("line must be a single non-blank line")
    if "Indonesia" not in line:
        raise ValueError("line must name Indonesia")
    return line


def main() -> None:
    line = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read().strip()
    if written != line:
        raise RuntimeError("read-back of /output/entry.txt does not match")


if __name__ == "__main__":
    main()
