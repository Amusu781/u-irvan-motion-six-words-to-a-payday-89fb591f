"""Write the six-word story to /output/entry.txt.

The entry must be exactly six words and at most 60 characters;
the program checks both before writing anything.
"""

from pathlib import Path

ENTRY = "First paycheck bought my Sundays back."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    words = ENTRY.split()
    assert len(words) == 6, f"entry must be six words, got {len(words)}"
    assert len(ENTRY) <= 60, f"entry must be at most 60 chars, got {len(ENTRY)}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    written = OUTPUT_PATH.read_text(encoding="utf-8").strip()
    assert written == ENTRY, f"written entry differs: {written!r}"
    print(f"Wrote {len(ENTRY)}-char, six-word entry to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
