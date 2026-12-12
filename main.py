# SPDX-License-Identifier: MIT
"""Write the dying-phone entry to /output/entry.txt."""
from pathlib import Path

ENTRY_TEXT = "At 1% my phone died mid-\"omw\"; mom rang the landline and I answered like it was still 1995."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
