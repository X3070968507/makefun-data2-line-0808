import os

ENTRY = "Because data was taken, everything is now data2 — the sequel to a variable nobody understood the first time."


def validate_entry(entry):
    if not 1 <= len(entry) <= 200:
        raise ValueError("ENTRY must be between 1 and 200 characters")
    if "\n" in entry or "\r" in entry:
        raise ValueError("ENTRY must be a single line")
    if "  " in entry:
        raise ValueError("ENTRY must not contain double spaces")
    if entry != entry.strip():
        raise ValueError("ENTRY must not have leading or trailing whitespace")
    if any(not ch.isprintable() for ch in entry):
        raise ValueError("ENTRY must not contain non-printable characters")


def main():
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
