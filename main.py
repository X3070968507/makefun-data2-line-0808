import os

ENTRY = "Because data was taken, everything is now data2 — the sequel to a variable nobody understood the first time."


def main():
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError("ENTRY must be between 1 and 200 characters")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("ENTRY must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
