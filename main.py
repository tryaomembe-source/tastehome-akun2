"""Taste of Home — one line, one trick (final revision).

Writes the single-line entry to /output/entry.txt and prints it
with its character count.
"""

import os

ENTRY = (
    "Mum's bakso: she slaps beef paste against the bowl 50 times, "
    "so the meatballs bounce in steamy, garlicky broth under fried "
    "shallots and squirt when bitten — Dad says a quiet bakso is a "
    "lying bakso."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry length out of range: {len(ENTRY)}"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    print(f"{len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
