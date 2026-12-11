"""Funniest one-line excuse for being late.

The joke: a calendar block labelled 'focus time' worked too well —
the narrator focused so hard they time-travelled past the meeting.
Specific, dry, and human rather than a generic traffic excuse.
"""

from pathlib import Path

LINE = "Sorry I'm late — my calendar said 'focus time,' so I focused so hard I time-travelled straight past this meeting."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    # Gate: exactly one line, 1-120 characters, not only whitespace.
    assert "\n" not in LINE and 1 <= len(LINE) <= 120 and LINE.strip()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
