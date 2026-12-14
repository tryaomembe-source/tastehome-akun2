"""Taste of Home: One Line, One Trick — Akun 2 revision entry.

Writes the single home recipe line to /output/entry.txt as the kit requires.
"""

import os

ENTRY = (
    "Mum's bakso: she slaps the beef paste against the bowl 50 times, "
    "so the meatballs bounce in steaming, garlicky broth and squirt when "
    "bitten — Dad says a quiet bakso is a lying bakso."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 chars, got {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be one line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(f"wrote /output/entry.txt ({len(ENTRY)} chars)")
    print(ENTRY)


if __name__ == "__main__":
    main()
