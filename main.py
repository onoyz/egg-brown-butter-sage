"""Brown Butter, Six Sage Leaves.

One line about an egg fried in brown butter with six sage leaves until
the edges lace, written to the entry file.
"""

from pathlib import Path

MESSAGE = (
    "Fry the egg in brown butter with 6 sage leaves until the edges lace, "
    "then spoon the butter over the yolk for 30 seconds: a steakhouse egg, one pan."
)
LIMIT = 180
OUTBOX = Path("/output/entry.txt")


def guard(text: str) -> None:
    """Reject anything that is not one tidy line within the limit."""
    if not text.strip():
        raise ValueError("the line is empty")
    if len(text) > LIMIT:
        raise ValueError(f"line runs {len(text)} chars, limit {LIMIT}")
    if text != text.strip():
        raise ValueError("line has stray edge whitespace")
    if any(mark in text for mark in ("\n", "\r", "\t")):
        raise ValueError("line must stay on one line")
    if "  " in text:
        raise ValueError("line has a double space")


def send() -> None:
    """Write the line to the entry file and read it back to verify."""
    guard(MESSAGE)
    OUTBOX.parent.mkdir(parents=True, exist_ok=True)
    OUTBOX.write_text(MESSAGE, encoding="utf-8")
    stored = OUTBOX.read_text(encoding="utf-8")
    if stored != MESSAGE:
        raise OSError("stored line does not match the source")
    print(f"line stored: {len(MESSAGE)} of {LIMIT} chars, {len(MESSAGE.split())} words")


if __name__ == "__main__":
    send()  # one line, verified on read-back
