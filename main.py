"""Office One-Liner entry: one joke, written to /output/entry.txt."""
from pathlib import Path

# 129 chars, single sentence.
ENTRY = "Our standup is fifteen minutes of eight people discovering, live, that nobody read the doc and everybody is too polite to say so."



def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
