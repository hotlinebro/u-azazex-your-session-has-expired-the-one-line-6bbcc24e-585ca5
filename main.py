#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts (max 199)."""
import os

ENTRY = (
    "Your session has expired; please log in again. For your security, "
    "we kept the login page and discarded the sentence you were writing."
)


MAX_CHARS = 199


def main() -> None:
    # Gate self-check: one line, within the character limit.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
