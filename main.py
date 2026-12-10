ENTRY = "I've been at 1% for 47 minutes, outlived two alarms and your will to live, and I'll still die the second you open Maps."


def main():
    import os

    assert ENTRY, "ENTRY must not be empty"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "ENTRY must be a single line"
    assert 1 <= len(ENTRY) <= 300, "ENTRY must be 1-300 characters"
    ENTRY.encode("utf-8")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        roundtrip = f.read()

    assert roundtrip == ENTRY, "round-trip mismatch"
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
