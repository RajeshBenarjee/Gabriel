import csv
import random
from dataclasses import dataclass
from pathlib import Path

# 🔧 Change these to match your CSV column names
BOOK_COL = "book"
CHAPTER_COL = "chapter"
VERSE_COL = "verse"
TEXT_COL = "text"


@dataclass
class Verse:
    book: str
    chapter: int
    verse: int
    text: str

    def format_short(self) -> str:
        return f"{self.book} {self.chapter}:{self.verse} - {self.text}"


class Bible:
    def __init__(self, csv_path: str | Path):
        self.csv_path = Path(csv_path)
        self.verses: list[Verse] = []
        self._load()

    def _load(self):
        if not self.csv_path.exists():
            raise FileNotFoundError(f"CSV file not found: {self.csv_path}")

        with self.csv_path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            print("Detected columns:", reader.fieldnames)

            for row in reader:
                try:
                    verse = Verse(
                        book=row[BOOK_COL].strip(),
                        chapter=int(row[CHAPTER_COL]),
                        verse=int(row[VERSE_COL]),
                        text=row[TEXT_COL].strip(),
                    )
                    self.verses.append(verse)
                except Exception:
                    # Skip any bad rows quietly
                    continue

        print(f"Loaded {len(self.verses)} verses from {self.csv_path}")

    def random_verse(self) -> Verse:
        return random.choice(self.verses)


def main():
    bible = Bible("bible.csv")

    print("\n✨ Bible Verse Dispenser (Phase 1) ✨")
    print("Press ENTER to get a random verse.")
    print("Type 'q' and press ENTER to quit.\n")

    while True:
        cmd = input("Press ENTER for a verse (or 'q' to quit): ").strip().lower()

        if cmd in {"q", "quit", "exit"}:
            print("Always for you! ✨")
            break

        # Any input other than 'q' will just give a verse
        verse = bible.random_verse()
        print("\n" + verse.format_short() + "\n")


if __name__ == "__main__":
    main()
