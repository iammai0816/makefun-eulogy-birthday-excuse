"""Birthday excuse, delivered as a single line of text.

The program writes its excuse to /output/entry.txt. Set the
ENTRY_OUTPUT environment variable to redirect it for local runs.
Premise: a heartfelt message drafted at 11:58 was deleted for
sounding funereal, and midnight carried the joke away with it.
"""

import os
from pathlib import Path

__all__ = ["ENTRY", "main"]

ENTRY = (
    "At 11:58 that night I drafted you something heartfelt, "
    "deleted it for reading like a eulogy, and midnight quietly "
    "took the joke with it."
)


def main() -> None:
    destination = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

# Heartfelt draft, funereal timing, and a midnight getaway.
