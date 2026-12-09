"""Write the one-sentence debugging rule to /output/entry.txt."""

import os

ENTRY = (
    "Make the bug fail on command before the fix and pass on that same "
    "command after; if you can't flip it both ways, you didn't fix "
    "it—you just changed the weather."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(ENTRY) <= 200 or not ENTRY.strip():
        raise ValueError("entry must be 1-200 non-blank characters")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
