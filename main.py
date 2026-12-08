"""The Office One-Liner Open: writes one line to /output/entry.txt."""

import os

# 129 characters, one line.
TEXT = "Our standup is fifteen minutes of eight people discovering, live, that nobody read the doc and everybody is too polite to say so."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
