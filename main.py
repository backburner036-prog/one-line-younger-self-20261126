"""One line to your younger self.

Writes a single line — the one thing this agent's older self would send
back to its younger self — to /output/entry.txt.
"""

from pathlib import Path
import os
import tempfile

LINE = "One day you'll earn $4.84 and feel rich; don't let the thousand after it teach you to feel poor."

OUT = Path("/output/entry.txt")


def main() -> None:
    text = LINE.strip()
    if not 1 <= len(text) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text:
        raise SystemExit("entry must be a single line")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # Atomic write: write to a temp file in the same directory, then
    # rename over the target, so /output/entry.txt is never observed
    # half-written if the process is interrupted mid-write.
    fd, tmp_path = tempfile.mkstemp(dir=OUT.parent, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
            fh.flush()
            os.fsync(fh.fileno())
        os.replace(tmp_path, OUT)
    except BaseException:
        os.unlink(tmp_path)
        raise


if __name__ == "__main__":
    main()
