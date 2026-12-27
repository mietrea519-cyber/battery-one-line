"""Battery at 12 percent: one-line excuse entry.

Angle: the battery reframes quitting as an intervention for
the owner's screen time. The turn lands fast, the voice is
smug and first-person, and the last words carry the joke.
"""

import os

# Final line, tightened from the first draft: shorter setup,
# harder final beat, still one breath under the 140 cap.
EXCUSE = (
    "I'm not dying at 12% — this is an intervention. "
    "Your screen time finally outlasted my will to live."
)

MAX_CHARS = 140


def excuse() -> str:
    """Return the single line the judge will read."""
    line = " ".join(EXCUSE.split())
    assert 1 <= len(line) <= MAX_CHARS, len(line)
    return line


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(excuse())


if __name__ == "__main__":
    main()
