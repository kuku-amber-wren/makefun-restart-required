"""Entry for Restart Required to Update: The Honest One-Line Popup.

One brutally honest restart popup, timed for maximum damage:
forty unsaved tabs and a deadline. The program validates a
one-line, 199-character gate and writes the line to
/output/entry.txt.
"""

import os


MAX_CHARS = 199

ENTRY = (
    "Restart required to install updates: yes, right now, with 40 "
    "unsaved tabs open -- your work was lovely, but my timing is art."
)


def build_entry() -> str:
    """Return the honest restart popup line.

    Revised draft: the popup now owns its cruelty out loud,
    complimenting the doomed work and calling its timing art,
    which hurts more than blaming the Later button.
    """
    return ENTRY


def check_entry(entry: str) -> None:
    """Enforce the gate: exactly one line, at most 199 chars."""
    assert "\n" not in entry, "entry must be one line"
    assert 0 < len(entry) <= MAX_CHARS, f"entry is {len(entry)} characters"
    assert entry.strip(), "entry must not be blank"


def main() -> None:
    entry = build_entry().strip()
    check_entry(entry)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)
    print(f"OK: {len(entry)} chars: {entry}")


if __name__ == "__main__":
    main()
