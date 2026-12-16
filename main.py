"""One excuse for missing the 9 AM call."""

import os

MAX_CHARS = 120
MIN_CHARS = 40
ENTRY = "Sorry — school rang first: my son had glued his sleeve to his desk, and at 9 I was still negotiating his release."


def entry_text() -> str:
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
