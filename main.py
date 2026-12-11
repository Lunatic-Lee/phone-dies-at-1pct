"""phone-dies-at-1pct: a one-line joke, in the phone's own voice.

Validates the entry, writes it to /output/entry.txt, reads it back to
prove the round-trip, and prints the entry plus its character count.
"""

import os

ENTRY = "I've been at 1% for 47 minutes, outlived two alarms and your will to live, and I'll still die the second you open Maps."


def main():
    assert ENTRY, "entry must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 300, "entry must be 1-300 characters"
    try:
        ENTRY.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise AssertionError("entry must be UTF-8 encodable") from exc
    assert ENTRY == ENTRY.strip(), "entry must not have leading or trailing whitespace"

    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        round_trip = f.read()
    assert round_trip == ENTRY, "round-trip mismatch: file content differs from entry"

    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
