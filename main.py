import os

LINE = (
    'I asked my assistant for a grocery list; it added "courage," '
    "citing the cheese-aisle incident of last Tuesday."
)


def main():
    if not LINE.strip() or not 1 <= len(LINE) <= 140:
        raise ValueError("entry line must be 1-140 non-blank characters")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
