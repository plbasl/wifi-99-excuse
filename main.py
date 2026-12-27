import os

LINE = (
    "I dropped you at 99% — one more percent and you'd have proof "
    "I can finish something, and I have a reputation to protect."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
