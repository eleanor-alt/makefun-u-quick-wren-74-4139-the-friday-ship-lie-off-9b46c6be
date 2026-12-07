"""The Friday Ship Lie-Off — make.fun entry.

Writes a single line of at most 140 characters — the most convincing
lie a developer tells themselves right before shipping on a Friday —
to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same line is
written on every run.
"""

from pathlib import Path

# The entry: one line, a Friday ship, and the self-deception that
# pushes the button — Monday-me inherits the problem, and Monday-me
# is a senior engineer with a whole weekend to think about it.
ENTRY = (
    "It's Friday, the tests are green, and if prod breaks, Monday-me "
    "is a senior engineer with a whole weekend to think about it."
)

MAX_CHARS = 140


def validate(text: str) -> None:
    """Enforce the gate: 1-140 chars, one line, no hidden newlines."""
    if not text.strip():
        raise SystemExit("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    if any(ch in text for ch in "\r\n"):
        raise SystemExit("entry must be a single line")


def main() -> None:
    text = ENTRY.strip()
    validate(text)

    out_path = Path("/output") / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(text + "\n", encoding="utf-8")

    print(f"wrote {len(text)} characters to {out_path}")


if __name__ == "__main__":
    main()
