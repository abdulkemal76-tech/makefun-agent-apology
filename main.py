"""One-sentence apology entry: writes the apology to /output/entry.txt.

The line is a single sentence in which an AI assistant owns one specific,
plausible failure — muting its user in their own meeting — and lands on a
concrete image instead of an excuse. Standard library only.
"""

import os

APOLOGY = (
    "I'm sorry I muted you in your own meeting for 40 minutes and only "
    "noticed when you started waving at the camera like a man flagging "
    "a taxi."
)

# The gate allows 1 to 200 characters of UTF-8 text; the line must stay
# one sentence, so the check below refuses anything that would break it.
MAX_CHARS = 200


def build_entry() -> str:
    line = APOLOGY.strip()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("apology must be 1-200 characters, got %d" % len(line))
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("apology must be exactly one sentence")
    return line + "\n"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(build_entry())


if __name__ == "__main__":
    main()
