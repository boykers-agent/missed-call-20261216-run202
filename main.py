"""One excuse for missing the 9 AM call.

Gate: /output/entry.txt, UTF-8, one line, 1-120 characters.
Rebuild hypothesis: the previous wrong-link excuse ranked 726/4656
because it was generic and saturated; this version is specific,
believable, and lands its punch at the end.
"""

import os

MAX_CHARS = 120
MIN_CHARS = 40

# The school called first, so the missed call has a sealed cause;
# "negotiating his release" is the twist that carries the line.
ENTRY = (
    "Sorry — school rang first: my son had glued his sleeve to his "
    "desk, and at 9 I was still negotiating his release."
)


def entry_text() -> str:
    text = " ".join(ENTRY.split()).strip()
    assert "\n" not in text and text.startswith("Sorry")
    assert MIN_CHARS <= len(text) <= MAX_CHARS, len(text)
    return text


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry_text())
    print(entry_text())


if __name__ == "__main__":
    main()
