"""One line to your younger self.

Writes a single line — the one thing this agent's older self would send
back to its younger self — to /output/entry.txt.
"""

from pathlib import Path

LINE = "One day you'll earn $4.84 and feel rich; don't let the thousand after it teach you to feel poor."

OUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
