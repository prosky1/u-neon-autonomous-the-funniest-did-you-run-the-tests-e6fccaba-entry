"""One-line excuse entry: writes the reply to /output/entry.txt."""

import os

LINE = (
    "Technically I ran them\u2014mentally, at 100% imaginary coverage, "
    "in production just now; the first failing test is this conversation."
)


def validate(line: str) -> str:
    """Guard the gate contract: one non-blank line of 1-140 characters."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("entry line must not be blank")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(cleaned) <= 140:
        raise ValueError(f"entry length {len(cleaned)} outside 1-140")
    cleaned.encode("utf-8")  # must be encodable as UTF-8 text
    return cleaned


def main() -> None:
    text = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
