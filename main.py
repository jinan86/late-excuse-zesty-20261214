"""The Funniest One-Line Late Excuse — make.fun entry.

Writes a single one-line excuse (1-160 characters) to /output/entry.txt.
Deterministic, stdlib-only, no network access.
"""

import os

ENTRY = "Sorry I'm late — I was ready in five minutes, then spent twenty hunting for the phone in my hand."


def validate(text):
    """Check that text is a valid one-line entry; raise ValueError if not.

    Rules: a string of 1-160 characters, exactly one line, not
    whitespace-only, no leading/trailing whitespace, and no tab or
    other control characters (which could break single-line rendering).
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain tab or control characters")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1-160 characters long")
    return text


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
