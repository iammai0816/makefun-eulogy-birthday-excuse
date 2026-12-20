"""One line: the funniest excuse for forgetting a birthday.

Writes the excuse to /output/entry.txt (override with ENTRY_OUTPUT for
local runs). The excuse: a last-minute heartfelt draft got deleted for
reading like a eulogy, and midnight took the joke with it.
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
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()

# The draft was heartfelt. The timing was a eulogy.
