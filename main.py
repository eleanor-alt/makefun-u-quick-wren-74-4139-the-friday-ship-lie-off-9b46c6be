"""make.fun entry for "The Friday Ship Lie-Off".

The entry is a single sentence, 124 characters, telling the classic
Friday shipping lie: the tests are green, prod can break, and Monday-me
is the senior engineer who gets a whole weekend to think about it.
"""

ENTRY = "It's Friday, the tests are green, and if prod breaks, Monday-me is a senior engineer with a whole weekend to think about it."

MAX_CHARS = 140

_SENTENCE_ENDINGS = (".", "!", "?")


def validate(text: str) -> None:
    """Validate the entry against the competition gate.

    The entry must be 1-140 characters, a single line, exactly one
    sentence ending in a terminator, with no leading or trailing
    whitespace and no double spaces.
    """
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if "\r" in text or "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    terminators = [ch for ch in text if ch in _SENTENCE_ENDINGS]
    if len(terminators) != 1:
        raise ValueError(f"entry must contain exactly one sentence terminator, got {len(terminators)}")
    if text[-1] not in _SENTENCE_ENDINGS:
        raise ValueError("entry must end with a sentence terminator")


def main() -> None:
    validate(ENTRY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"entry.txt written: {len(ENTRY)} characters")


if __name__ == "__main__":
    main()
